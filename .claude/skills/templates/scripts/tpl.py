#!/usr/bin/env python3
"""tpl - text templates as short commands (templates skill, 2026-12-05).

usage:
  tpl list [--all]                    templates found (project-local first, then the skill's); --all adds other projects
  tpl show NAME                       the template file, and where each var comes from
  tpl NAME [var=value ...] [opts]     expand and act by kind:
        run    run in bash; prints exit code, line count, first/last lines; full output to ~/.cache/tpl/run/
        text   print the expansion
        insert / multi  dry run: anchor line + 3-line preview per step; --apply writes (backup first)
  tpl new NAME --kind run|text|insert|multi [--local]   write a skeleton (never overwrites)
  tpl log [N]                         the last N expansions (default 5)
options: --dry (run: print the expansion, do not run)  --full (print the whole expansion)  --out FILE (text: write, never overwrite)
         --apply (insert/multi)  --root DIR (base for insert file paths)  -C DIR (look up templates from DIR)
         --head N --tail N (run output lines, default 12 / 8)
values: var=@file:PATH (file text) | var=@json:PATH#a.b.0 [each=FMT] [join=SEP] in headers; '{}' in FMT is the item.

Template file NAME.tpl: header lines 'key: value' until a line '---', then the body.
  name, kind, description, cwd (run), background: yes + log/done (run), expect (regex: found / NOT found),
  show (regex: matching lines printed), root, file + after|before (insert), indent: anchor|none (default anchor)
  var: NAME            required          var: NAME = default        var: NAME = @json:../x.json#a.b each="{}=0" join=" "
Body: {{var}} {{var|default}} {{var:upper}} {{var:lower}}; built-ins {{date}} {{tpl_dir}} {{project}}.
Relative paths (cwd, root, file, @file/@json) start at the project folder holding .claude/templates
(the skill's own templates: the current directory); --root overrides root.
multi body: steps, each starting '@@ file: PATH' then '@@ after: TEXT' or '@@ before: TEXT', then its lines.
Anchors: TEXT must occur in exactly ONE line of the original file. Lines are only ever added, never removed.
"""
import datetime, json, os, re, shlex, shutil, subprocess, sys
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent
GLOBAL = SKILL / "templates"
WORKSPACE = SKILL.parent.parent.parent          # .claude/skills/templates -> workspace root
CACHE = Path.home() / ".cache" / "tpl"
LOG = CACHE / "log"
PH = re.compile(r"\{\{\s*([A-Za-z_][\w]*)\s*(?::\s*(\w+))?\s*(?:\|([^{}]*))?\}\}")
FILTERS = {"upper": str.upper, "lower": str.lower, "cap": lambda s: s[:1].upper() + s[1:]}
KINDS = ("run", "text", "insert", "multi")


def die(msg, code=2):
    print(f"[tpl] {msg}")
    sys.exit(code)


# ---------- finding templates ----------
def local_dirs(start):
    out, p = [], Path(start).resolve()
    for d in [p, *p.parents]:
        t = d / ".claude" / "templates"
        if t.is_dir() and t.resolve() != GLOBAL.resolve():
            out.append(t)
    return out


def other_dirs():
    pats = ["Projects/*/.claude/templates", "Projects/*/*/.claude/templates", "Projects/*/*/*/.claude/templates"]
    return [p for pat in pats for p in sorted(WORKSPACE.glob(pat))]


def find(name, start):
    for d in local_dirs(start) + [GLOBAL]:
        f = d / f"{name}.tpl"
        if f.is_file():
            return f
    for d in other_dirs():
        f = d / f"{name}.tpl"
        if f.is_file():
            print(f"[tpl] (found outside the cwd's tree: {f.parent.parent.parent})")
            return f
    return None


# ---------- parsing ----------
def parse(path):
    text = path.read_text()
    lines = text.split("\n")
    try:
        sep = lines.index("---")
    except ValueError:
        die(f"{path}: no '---' line between header and body")
    hdr, vars_ = {}, {}
    for ln in lines[:sep]:
        if not ln.strip() or ln.lstrip().startswith("#"):
            continue
        k, _, v = ln.partition(":")
        k, v = k.strip(), v.strip()
        if k == "var":
            n, eq, d = v.partition("=")
            vars_[n.strip()] = d.strip() if eq else None
        else:
            hdr[k] = v
    body = "\n".join(lines[sep + 1:]).rstrip("\n")
    hdr.setdefault("name", path.stem)
    if hdr.get("kind") not in KINDS:
        die(f"{path}: kind must be one of {', '.join(KINDS)}")
    return hdr, vars_, body


def base_of(path):
    """Relative paths in a template resolve from its project folder (the one holding .claude/templates);
    for the skill's own templates, from the current directory."""
    d = path.parent
    if d.resolve() != GLOBAL.resolve() and d.name == "templates" and d.parent.name == ".claude":
        return d.parent.parent
    return Path.cwd()


def json_path(obj, path):
    for part in [p for p in path.split(".") if p]:
        obj = obj[int(part)] if isinstance(obj, list) else obj[part]
    return obj


def resolve_value(v, base):
    """@file:PATH / @json:PATH#a.b each=FMT join=SEP; anything else is literal."""
    if not v.startswith("@"):
        return v
    m = re.search(r"\s(each|join)=", v)          # the source path may hold spaces; modifiers start at ' each=' / ' join='
    src = (v[:m.start()] if m else v).strip().strip('"')
    mods = dict(p.split("=", 1) for p in shlex.split(v[m.start():]) if "=" in p) if m else {}
    kind, _, ref = src.partition(":")
    pth, _, jp = ref.partition("#")
    f = Path(os.path.expanduser(pth))
    f = f if f.is_absolute() else (base / f)
    if not f.is_file():
        die(f"value source not found: {f}")
    if kind == "@file":
        val = f.read_text().strip()
    elif kind == "@json":
        try:
            val = json_path(json.loads(f.read_text()), jp)
        except (KeyError, IndexError, ValueError) as e:
            die(f"json path '{jp}' in {f}: {e!r}")
    else:
        die(f"unknown value source {kind} (use @file: or @json:)")
    if isinstance(val, list):
        fmt = mods.get("each", "{}")
        val = mods.get("join", "\n").join(fmt.replace("{}", str(x)) for x in val)
    elif not isinstance(val, str):
        val = json.dumps(val)
    return val


def expand(s, vals, missing):
    def sub(m):
        n, flt, dflt = m.group(1), m.group(2), m.group(3)
        if vals.get(n) is not None:
            v = vals[n]
        elif dflt is not None:
            v = dflt
        else:
            missing.add(n)
            return m.group(0)
        if flt:
            if flt not in FILTERS:
                die(f"unknown filter :{flt} (have {', '.join(FILTERS)})")
            v = FILTERS[flt](v)
        return v
    return PH.sub(sub, s)


def build_vals(path, vars_, cli):
    base = base_of(path)
    vals = {"date": datetime.date.today().isoformat(), "tpl_dir": str(path.parent), "project": str(base)}
    for n, d in vars_.items():
        vals[n] = None if d is None else resolve_value(d, base)
    for k, v in cli.items():
        if k not in vars_:
            print(f"[tpl] note: {k} is not a declared var (used only if the body has {{{{{k}}}}})")
        vals[k] = resolve_value(v, Path.cwd())
    for n in vars_:              # a default may name other vars: var: tag = {{date}}
        if vals.get(n) and "{{" in vals[n] and n not in cli:
            vals[n] = expand(vals[n], vals, set())
    return vals


# ---------- logging ----------
def log(name, kind, mode, cli, text):
    CACHE.mkdir(parents=True, exist_ok=True)
    lines = text.split("\n")
    shown = lines if len(lines) <= 20 else lines[:20] + [f"... [{len(lines) - 20} more lines, {len(text)} chars]"]
    with LOG.open("a") as fh:
        fh.write(f"=== {datetime.datetime.now():%Y-%m-%d %H:%M:%S} {name} ({kind}, {mode}) vars: "
                 f"{json.dumps(cli, ensure_ascii=False)}\n")
        fh.write("\n".join("  " + x for x in shown) + "\n")


def cmd_log(n):
    if not LOG.is_file():
        die("no log yet", 0)
    entries, cur = [], None
    for ln in LOG.read_text().split("\n"):
        if ln.startswith("=== "):
            cur = [ln]
            entries.append(cur)
        elif cur is not None and ln:
            cur.append(ln)
    for e in entries[-n:]:
        print(e[0][:300])
        for x in e[1:3]:
            print(x[:200])
        if len(e) > 3:
            print(f"  ... ({len(e) - 3} more logged lines)")
    print(f"[tpl] {len(entries)} entries in {LOG}")


# ---------- printing ----------
def capped(text, full, n=20, w=300):
    lines = text.split("\n")
    if full or len(lines) <= n:
        print(text if full else "\n".join(x[:w] + (" ...[cut]" if len(x) > w else "") for x in lines))
    else:
        print("\n".join(x[:w] for x in lines[:n]))
        print(f"... [{len(lines) - n} more lines; --full shows all]")
    print(f"[tpl] {len(lines)} lines, {len(text)} chars")


# ---------- run ----------
def do_run(hdr, path, vals, text, args, cli):
    miss = set()
    cwd = expand(hdr.get("cwd", ""), vals, miss) or os.getcwd()
    cwd = Path(os.path.expanduser(cwd))
    cwd = cwd if cwd.is_absolute() else (base_of(path) / cwd).resolve()
    stamp = f"{datetime.datetime.now():%m%d-%H%M%S}-{os.getpid()}-{hdr['name']}"
    out = Path(os.path.expanduser(expand(hdr.get("log", ""), vals, miss) or str(CACHE / "run" / f"{stamp}.log")))
    done = expand(hdr.get("done", ""), vals, miss)
    expect, show = expand(hdr.get("expect", ""), vals, miss), expand(hdr.get("show", ""), vals, miss)
    if miss:
        die(f"missing vars in header fields: {', '.join(sorted(miss))}")
    if args["dry"]:
        print(f"[tpl] dry run, cwd {cwd}" + (f", background, log {out}, done {done}" if hdr.get("background") else "")
              + (f", expect /{expect}/" if expect else "") + (f", show /{show}/" if show else ""))
        capped(text, args["full"])
        log(hdr["name"], "run", "dry", cli, text)
        return 0
    if not cwd.is_dir():
        die(f"cwd not found: {cwd}")
    out.parent.mkdir(parents=True, exist_ok=True)
    log(hdr["name"], "run", "background" if hdr.get("background") else "run", cli, text)
    if hdr.get("background", "").lower() in ("yes", "true", "1"):
        donefile = done or f"{out}.done"
        wrapped = f"( {text}\n) > {shlex.quote(str(out))} 2>&1; echo \"exit $?\" > {shlex.quote(donefile)}"
        if Path(donefile).exists():
            die(f"done file {donefile} exists from an earlier run; move it away first (gio trash)")
        p = subprocess.Popen(["bash", "-c", wrapped], cwd=cwd, start_new_session=True,
                             stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, stdin=subprocess.DEVNULL)
        print(f"[tpl] started pid {p.pid}, log {out}; done file {donefile} gets 'exit N' at the end")
        print(f"[tpl] wait: while [ ! -f {shlex.quote(donefile)} ]; do sleep 30; done")
        return 0
    with out.open("w") as fh:
        rc = subprocess.run(["bash", "-c", text], cwd=cwd, stdout=fh, stderr=subprocess.STDOUT).returncode
    lines = out.read_text(errors="replace").split("\n")
    if lines and lines[-1] == "":
        lines.pop()
    h, t = args["head"], args["tail"]
    if len(lines) <= h + t:
        print("\n".join(x[:300] for x in lines))
    else:
        print("\n".join(x[:300] for x in lines[:h]))
        print(f"... [{len(lines) - h - t} lines hidden] ...")
        print("\n".join(x[:300] for x in lines[-t:]))
    if show:
        hits = [x for x in lines if re.search(show, x)]
        print(f"[tpl] show /{show}/: {len(hits)} lines" + ("" if not hits else ":"))
        if hits:
            print("\n".join(x[:300] for x in hits[:10]))
    if expect:
        found = any(re.search(expect, x) for x in lines)
        print(f"[tpl] expect /{expect}/: {'found' if found else 'NOT found'}")
    print(f"[tpl] exit {rc}, {len(lines)} lines, log {out}")
    return rc


# ---------- insert / multi ----------
def steps_of(hdr, body):
    if hdr["kind"] == "insert":
        where = "after" if "after" in hdr else "before" if "before" in hdr else None
        if not hdr.get("file") or not where:
            die("insert needs 'file:' and 'after:' or 'before:' header lines")
        return [{"file": hdr["file"], "where": where, "anchor": hdr[where], "lines": body.split("\n")}]
    steps = []
    for ln in body.split("\n"):
        m = re.match(r"@@\s*(file|after|before)\s*:\s?(.*)$", ln)
        if m and m.group(1) == "file":
            steps.append({"file": m.group(2).strip(), "where": None, "anchor": None, "lines": []})
        elif m:
            if not steps:
                die("multi: '@@ after/before' before any '@@ file'")
            steps[-1]["where"], steps[-1]["anchor"] = m.group(1), m.group(2)
        elif steps:
            steps[-1]["lines"].append(ln)
        elif ln.strip():
            die("multi: text before the first '@@ file:' line")
    for s in steps:
        while s["lines"] and not s["lines"][-1].strip():
            s["lines"].pop()
        if not s["where"]:
            die(f"multi step {s['file']}: no '@@ after:' or '@@ before:'")
    return steps


def do_insert(hdr, path, vals, body, args, cli):
    root = args["root"] or hdr.get("root")
    if root and not args["root"]:
        miss = set()
        root = expand(root, vals, miss)
        rp = Path(os.path.expanduser(root))
        root = rp if rp.is_absolute() else (base_of(path) / rp).resolve()
    root = Path(root).resolve() if root else Path.cwd()
    steps, miss = steps_of(hdr, body), set()
    for s in steps:
        s["file"] = expand(s["file"], vals, miss)
        s["anchor"] = expand(s["anchor"], vals, miss)
        s["lines"] = [expand(x, vals, miss) for x in s["lines"]]
    if miss:
        die(f"missing vars: {', '.join(sorted(miss))}")
    files, errors = {}, []
    for i, s in enumerate(steps):
        f = Path(s["file"]) if Path(s["file"]).is_absolute() else root / s["file"]
        s["path"] = f
        if not f.is_file():
            errors.append(f"step {i + 1}: file not found: {f}")
            continue
        if f not in files:
            files[f] = f.read_text().split("\n")
        old = files[f]
        hits = [n for n, x in enumerate(old) if s["anchor"] in x]
        if len(hits) != 1:
            errors.append(f"step {i + 1} {s['file']}: anchor found {len(hits)} times (need 1): {s['anchor'][:120]}")
            continue
        a = hits[0]
        ind = "" if hdr.get("indent", "anchor") == "none" else re.match(r"\s*", old[a]).group(0)
        s["block"] = [(ind + x) if x.strip() else x for x in s["lines"]]
        s["at"] = a + 1 if s["where"] == "after" else a
        s["anchor_no"] = a + 1
        k = len(s["block"])
        if k and any(old[j:j + k] == s["block"] for j in range(len(old) - k + 1)):
            errors.append(f"step {i + 1} {s['file']}: this block is already in the file")
    text = "\n".join(f"@@ {s['file']} {s['where']} {s['anchor']}\n" + "\n".join(s.get("block", s["lines"])) for s in steps)
    if errors:
        log(hdr["name"], hdr["kind"], "refused", cli, text)
        print("\n".join(errors))
        die(f"nothing written ({len(errors)} of {len(steps)} steps failed)", 1)
    for i, s in enumerate(steps):
        print(f"step {i + 1}: {s['file']} {s['where']} line {s['anchor_no']}: {files[s['path']][s['anchor_no'] - 1].strip()[:110]}")
        for x in s["block"][:3]:
            print(f"  + {x.strip()[:150]}")
        if len(s["block"]) > 3:
            print(f"  + ... ({len(s['block']) - 3} more lines)")
    if not args["apply"]:
        log(hdr["name"], hdr["kind"], "preview", cli, text)
        print(f"[tpl] dry run: {len(steps)} steps, {sum(len(s['block']) for s in steps)} lines would be added; --apply to write")
        return 0
    stamp = f"{datetime.datetime.now():%Y%m%d-%H%M%S}-{hdr['name']}"
    bdir = CACHE / "backup" / stamp
    bdir.mkdir(parents=True, exist_ok=True)
    new = {}
    for f, old in files.items():
        shutil.copy2(f, bdir / str(f).strip("/").replace("/", "__"))
        mine = sorted([s for s in steps if s["path"] == f], key=lambda s: s["at"], reverse=True)
        lines = list(old)
        for s in mine:           # bottom-up so earlier indexes stay valid; all anchors were matched on the original
            lines[s["at"]:s["at"]] = s["block"]
        if len(lines) != len(old) + sum(len(s["block"]) for s in mine):
            die(f"internal check failed for {f}; nothing written", 1)
        new[f] = lines
    for f, lines in new.items():
        f.write_text("\n".join(lines))
    log(hdr["name"], hdr["kind"], "applied", cli, text)
    print(f"[tpl] applied: {sum(len(s['block']) for s in steps)} lines into {len(new)} files; backup {bdir}")
    return 0


# ---------- list / show / new ----------
def cmd_list(start, all_):
    seen = set()
    groups = [(d, "local") for d in local_dirs(start)] + [(GLOBAL, "skill")]
    if all_:
        groups += [(d, "other") for d in other_dirs() if d not in [g[0] for g in groups]]
    for d, tag in groups:
        for f in sorted(d.glob("*.tpl")):
            try:
                hdr, vars_, _ = parse(f)
            except SystemExit:
                continue
            shadow = " (shadowed)" if f.stem in seen and tag != "other" else ""
            seen.add(f.stem)
            req = [n for n, v in vars_.items() if v is None]
            print(f"{f.stem:22} {hdr['kind']:6} {tag}{shadow}  {hdr.get('description', '')[:90]}"
                  + (f"  [needs {', '.join(req)}]" if req else ""))
    if not all_:
        print("[tpl] --all adds other projects' templates")


def cmd_show(path):
    print(f"# {path}")
    print(path.read_text().rstrip())
    _, vars_, _ = parse(path)
    for n, d in vars_.items():
        if d and d.startswith("@"):
            v = resolve_value(d, base_of(path))
            print(f"[tpl] {n} <- {d.split()[0]}: {len(v)} chars, starts {v[:60]!r}")


SKELETON = {
    "run": "cwd: .\n# background: yes\n# done: /tmp/{{out}}.done\n# expect: Build succeeded\nvar: out = /tmp/x\n---\necho {{out}}\n",
    "text": "var: who\n---\nText with {{who}} and {{other|a default}}.\n",
    "insert": "file: path/from/root.txt\nafter: exact text of one line\n# root: .\nvar: line\n---\n{{line}}\n",
    "multi": "# root: .\nvar: x\n---\n@@ file: a.txt\n@@ after: anchor text in a.txt\nline for a {{x}}\n"
             "@@ file: b.txt\n@@ before: anchor text in b.txt\nline for b {{x}}\n",
}


def cmd_new(name, kind, local, start):
    if kind not in KINDS:
        die(f"--kind must be one of {', '.join(KINDS)}")
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", name):
        die("name: lowercase letters, digits, hyphens")
    d = (local_dirs(start) or [Path(start) / ".claude" / "templates"])[0] if local else GLOBAL
    f = d / f"{name}.tpl"
    if f.exists():
        die(f"{f} exists; not overwritten")
    d.mkdir(parents=True, exist_ok=True)
    f.write_text(f"name: {name}\nkind: {kind}\ndescription: TODO one line\n" + SKELETON[kind])
    print(f"[tpl] wrote {f}")


# ---------- main ----------
def main(argv):
    if not argv or argv[0] in ("-h", "--help", "help"):
        print(__doc__.strip())
        return 0
    args = {"dry": False, "full": False, "apply": False, "root": None, "start": os.getcwd(), "head": 12, "tail": 8,
            "all": False, "local": False, "kind": None, "out": None}
    pos, cli, i = [], {}, 0
    while i < len(argv):
        a = argv[i]
        if a in ("--dry", "--full", "--apply", "--all", "--local"):
            args[a[2:]] = True
        elif a in ("--root", "-C", "--head", "--tail", "--kind", "--out"):
            if i + 1 >= len(argv):
                die(f"{a} needs a value")
            key = {"-C": "start", "--root": "root"}.get(a, a[2:])
            args[key] = int(argv[i + 1]) if a in ("--head", "--tail") else argv[i + 1]
            i += 1
        elif "=" in a and re.match(r"[A-Za-z_]\w*=", a) and pos:
            k, _, v = a.partition("=")
            cli[k] = v
        else:
            pos.append(a)
        i += 1
    cmd = pos[0]
    if cmd == "list":
        return cmd_list(args["start"], args["all"])
    if cmd == "log":
        return cmd_log(int(pos[1]) if len(pos) > 1 else 5)
    if cmd == "new":
        if len(pos) < 2 or not args["kind"]:
            die("tpl new NAME --kind run|text|insert|multi [--local]")
        return cmd_new(pos[1], args["kind"], args["local"], args["start"])
    if cmd == "show":
        if len(pos) < 2:
            die("tpl show NAME")
        p = find(pos[1], args["start"]) or die(f"no template {pos[1]} (tpl list --all)")
        return cmd_show(p)
    path = find(cmd, args["start"]) or die(f"no template {cmd} (tpl list --all)")
    hdr, vars_, body = parse(path)
    vals = build_vals(path, vars_, cli)
    if hdr["kind"] in ("insert", "multi"):
        return do_insert(hdr, path, vals, body, args, cli)
    miss = set()
    text = expand(body, vals, miss)
    if miss:
        decl = ", ".join(f"{n}" + ("" if vars_.get(n) is None else "=" + str(vars_[n])[:30]) for n in vars_)
        die(f"missing vars: {', '.join(sorted(miss))} (declared: {decl or 'none'})")
    if hdr["kind"] == "text":
        if args["out"]:
            o = Path(os.path.expanduser(args["out"]))
            if o.exists():
                die(f"{o} exists; not overwritten")
            o.write_text(text + "\n")
            log(hdr["name"], "text", f"to {o}", cli, text)
            print(f"[tpl] wrote {o}: {text.count(chr(10)) + 1} lines, {len(text)} chars")
            return 0
        log(hdr["name"], "text", "print", cli, text)
        print(text)
        print(f"[tpl] {text.count(chr(10)) + 1} lines, {len(text)} chars")
        return 0
    return do_run(hdr, path, vals, text, args, cli)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]) or 0)
