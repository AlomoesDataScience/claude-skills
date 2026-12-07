"""skillsanity.py - sanity-check one skill folder before it is installed or after it is changed (skill-sanity skill).

Usage: python3 -I skillsanity.py SKILL_DIR [SKILL_DIR ...]   (a folder holding SKILL.md; drafts outside .claude/skills work too)
Checks, each PASS / WARN / FAIL:
  format      frontmatter is exactly name/description/keywords; name = folder; description <= 40 words with a "Use when/for/..."
  body        has an Origin line, a method (numbered steps or ## sections), "Fails when", "Related skills"; under 500 lines
  related     every skill named under Related skills exists (INDEX of the workspace)
  paths       every backticked path that looks like a file (has / and an extension) exists (relative to workspace or skill)
  scripts     each scripts/*.py compiles and has a module docstring; no script acts with zero args is NOT checked (read them)
  portable    no /home/<user>, -home-<user>-, the author's workspace path, no email address (skill-portability)
  overlap     the 3 installed skills whose description+keywords share the most words; > 0.45 overlap = WARN (merge or extend?)
  route       routing its own description through skills.py route puts it in the top 5 (installed skills only)
Fails when: a path is written without backticks or built at run time (not seen); overlap by shared words misses same-meaning
skills with different words (read the top 3 anyway); quotes in the Origin are not checked against the transcript (do that by hand:
compaction-review/scripts/userwords.py).
"""
import os, re, sys, glob, subprocess, py_compile

HERE = os.path.dirname(os.path.abspath(__file__))
SK = os.path.dirname(os.path.dirname(HERE))            # .claude/skills
WS = os.path.dirname(os.path.dirname(SK))              # workspace root
STOP = set("a an and the of to in for on with or is it by as at be use when this that from any skill skills".split())

def fm(text):
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not m: return None, text
    d = {}
    for line in m.group(1).splitlines():
        k, _, v = line.partition(":"); d[k.strip()] = v.strip().strip('"')
    return d, text[m.end():]

def words(s): return {w for w in re.findall(r"[a-z][a-z0-9-]+", s.lower()) if w not in STOP and len(w) > 2}

def installed():
    out = {}
    for p in glob.glob(os.path.join(WS, "**", ".claude", "skills", "*", "SKILL.md"), recursive=True):
        if "/worktrees/" in p or "/skill-drafts/" in p: continue
        try: d, _ = fm(open(p, errors="replace").read())
        except OSError: continue
        if d and d.get("name"): out[d["name"]] = (p, words(d.get("description", "") + " " + d.get("keywords", "")))
    return out

def check(sd):
    res = []; R = lambda c, v, m: res.append((c, v, m))
    p = os.path.join(sd, "SKILL.md")
    if not os.path.isfile(p): print(f"{sd}: no SKILL.md"); return 1
    t = open(p, errors="replace").read(); d, body = fm(t); name = os.path.basename(os.path.normpath(sd))
    if d is None: R("format", "FAIL", "no frontmatter")
    else:
        bad = []
        if set(d) != {"name", "description", "keywords"}: bad.append(f"keys {sorted(d)}")
        if d.get("name") != name: bad.append(f"name {d.get('name')!r} != folder {name!r}")
        n = len(d.get("description", "").split())
        if n > 40: bad.append(f"description {n} words")
        if not re.search(r"\bUse (when|whenever|at|for|before|after)\b", d.get("description", "")): bad.append("no 'Use when'")
        R("format", "FAIL" if bad else "PASS", "; ".join(bad) or "ok")
    miss = [k for k, rx in (("Origin", r"\*\*Origin|^Origin"), ("method", r"^\d+\.|^## "), ("Fails when", r"Fails when"),
                            ("Related skills", r"## Related skills")) if not re.search(rx, body, re.M)]
    nl = t.count("\n")
    R("body", "FAIL" if miss else ("WARN" if nl > 500 else "PASS"), (f"missing {miss}" if miss else "ok") + f", {nl} lines")
    inst = installed()
    rel = body.split("## Related skills", 1)[1] if "## Related skills" in body else ""
    # cand = set(re.findall(r"\b([a-z][a-z0-9]+(?:-[a-z0-9]+)+|[a-z]{4,})\b", rel))   # as it was: counted words inside descriptions
    flat = re.sub(r"\([^)]*\)", "", rel)                       # drop the "(what it does)" parts
    cand = {c.strip().strip(".`*") for c in re.split(r"[,\n]", flat) if re.fullmatch(r"[a-z][a-z0-9-]+", c.strip().strip(".`*"))}
    named = [c for c in cand if c in inst or "-" in c]
    unknown = sorted(c for c in named if c not in inst and c != name)
    R("related", "WARN" if unknown else "PASS", f"not installed: {unknown}" if unknown else f"{len([c for c in named if c in inst])} found")
    gone = []
    for m in re.findall(r"`([^`\s]+/[^`\s]+\.[a-z]{1,5})`", body):
        q = m.replace("~", os.path.expanduser("~"))
        if not any(os.path.exists(os.path.join(b, q)) for b in (WS, sd, os.path.dirname(sd), "/")) and "<" not in q and "*" not in q:
            gone.append(m)
    R("paths", "WARN" if gone else "PASS", f"missing: {gone[:6]}" if gone else "ok")
    sc = []
    for s in glob.glob(os.path.join(sd, "scripts", "*.py")):
        try: py_compile.compile(s, doraise=True, cfile=os.path.join(os.environ.get("TMPDIR", "/tmp"), "skillsanity.pyc"))   # as it was: cfile=os.devnull (py_compile refuses it)
        except py_compile.PyCompileError as e: sc.append(f"{os.path.basename(s)}: {str(e)[:80]}"); continue
        if not re.match(r'\s*(#.*\n)*\s*("""|\'\'\')', open(s).read()): sc.append(f"{os.path.basename(s)}: no docstring")
    R("scripts", "FAIL" if sc else "PASS", "; ".join(sc) or f"{len(glob.glob(os.path.join(sd, 'scripts', '*.py')))} ok")
    port = []
    for f in [p] + [g for g in glob.glob(os.path.join(sd, "**", "*.*"), recursive=True) if "__pycache__" not in g and not g.endswith(".pyc")]:
        try: tx = open(f, errors="replace").read()
        except (OSError, IsADirectoryError): continue
        for rx in (r"/home/(?!<)[a-z]+\b", r"-home-[a-z]+-", "~/Desktop/" + "AI Development", r"[\w.+-]+@(gmail|outlook|hotmail|yahoo|proton|icloud)\."):
            if re.search(rx, tx): port.append(f"{os.path.relpath(f, sd)}: {rx}")
    R("portable", "WARN" if port else "PASS", "; ".join(sorted(set(port)))[:200] or "ok")
    mine = words((d or {}).get("description", "") + " " + (d or {}).get("keywords", ""))
    ov = sorted(((len(mine & w) / max(1, min(len(mine), len(w))), n) for n, (pp, w) in inst.items() if n != name), reverse=True)[:3]
    R("overlap", "WARN" if ov and ov[0][0] > 0.45 else "PASS", ", ".join(f"{n} {v:.2f}" for v, n in ov))
    if name in inst and d:
        r = subprocess.run([sys.executable, "-I", os.path.join(SK, "skills-manager", "scripts", "skills.py"), "route", d.get("description", "")],
                           capture_output=True, text=True, timeout=60)
        top = [l.split()[1] for l in r.stdout.splitlines()[:5] if len(l.split()) > 1]
        R("route", "PASS" if name in top else "WARN", f"top5: {top}")
    else: R("route", "SKIP", "not installed yet")
    print(f"== {name}")
    for c, v, m in res: print(f"  {v:4} {c:9} {m}")
    return sum(v == "FAIL" for _, v, _ in res)

if __name__ == "__main__":
    if len(sys.argv) < 2: print(__doc__); sys.exit(0)
    sys.exit(1 if sum(check(a) for a in sys.argv[1:]) else 0)
