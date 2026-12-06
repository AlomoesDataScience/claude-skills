#!/usr/bin/env python3
"""checklist.py - build checklists: count rows by state, find rows a change touches, tick rows with evidence.

A build checklist is a markdown file with a table whose rows are
    | # | Part | State | Evidence | Touches |
State is one of: built, partly, missing, documented-only, n/a. Touches lists files, toggles and feature names
(comma-separated); a token "after:REL.md#N" says the row waits on row N of another checklist in the same folder.
Box lines ("- [ ]", "- [~]", "- [x]") are read too (missing, partly, built), so plan files can be scanned.

Usage (python3 -I checklist.py ...):
  scan [--dir FOLDER] [--state S] [--matrix] [--rows]
        rows by state per file, per subfolder (side) and overall; --state lists those rows; --matrix prints
        files x row numbers as letters (B built, P partly, M missing, D documented-only, - n/a)
  touch TOKEN... [--dir FOLDER] [--all]
        rows whose Evidence or Touches mention a token (a changed file's name, a toggle, a feature or worker
        slug): candidates to re-check after a task or merge. Built rows are left out unless --all.
  tick FILE ROW --evidence "..." [--state built] [--date YYYY-MM-DD] [--dir FOLDER] [--dry]
        sets the row's state (default built): the old state stays, struck through (~~partly~~ built (date)),
        the evidence is appended after the old evidence, and a dated line goes under "## Changes". ROW is the
        row number or the start of the part name. Then lists rows that copy this one ("As FILE row N") and
        rows newly unblocked (all their after: rows now built). Never deletes a line.
FOLDER defaults to ./plans/checklists if it exists, else the current folder.
"""
import os, re, sys, datetime

STATES = ["built", "partly", "missing", "documented-only", "n/a"]
LETTER = {"built": "B", "partly": "P", "missing": "M", "documented-only": "D", "n/a": "-"}
BOX = {" ": "missing", "~": "partly", "x": "built", "X": "built"}


def die(msg):
    print(msg); sys.exit(2)


def opt(args, name, default=None, flag=False):
    if name in args:
        i = args.index(name)
        if flag:
            args.pop(i); return True
        if i + 1 >= len(args): die(f"{name} needs a value")
        v = args[i + 1]; del args[i:i + 2]; return v
    return False if flag else default


def folder(args):
    d = opt(args, "--dir")
    if d: return os.path.abspath(d)
    return os.path.abspath("plans/checklists") if os.path.isdir("plans/checklists") else os.getcwd()


def files_in(d):
    out = []
    for root, _, fs in os.walk(d):
        for f in sorted(fs):
            if f.endswith(".md") and f.lower() != "readme.md":
                out.append(os.path.join(root, f))
    return sorted(out)


def state_of(cell):
    live = re.sub(r"~~.*?~~", "", cell).strip().lower()
    for s in sorted(STATES, key=len, reverse=True):
        if live.startswith(s): return s
    return None


def rows_of(path):
    """Yield dicts: n, part, state, evidence, touches, line index, kind ('table' or 'box')."""
    out = []
    with open(path, encoding="utf-8") as f:
        lines = f.read().split("\n")
    for i, ln in enumerate(lines):
        if ln.startswith("|"):
            cells = [c.strip() for c in ln.strip().strip("|").split("|")]
            if len(cells) >= 5 and cells[0].isdigit():
                st = state_of(cells[2])
                if st:
                    out.append(dict(n=int(cells[0]), part=cells[1], state=st, evidence=cells[3],
                                    touches=" | ".join(cells[4:]), line=i, kind="table"))
            continue
        m = re.match(r"\s*- \[([ ~xX])\] (.*)", ln)
        if m:
            out.append(dict(n=len([r for r in out if r["kind"] == "box"]) + 1, part=m.group(2)[:60],
                            state=BOX[m.group(1)], evidence=m.group(2), touches="", line=i, kind="box"))
    return out, lines


def rel(d, p):
    return os.path.relpath(p, d)


def cmd_scan(args):
    want = opt(args, "--state"); matrix = opt(args, "--matrix", flag=True); show = opt(args, "--rows", flag=True)
    d = folder(args)
    tot = {s: 0 for s in STATES}; groups = {}
    print(f"{'file':52} " + ("rows 1.. as letters: B built, P partly, M missing, D documented-only, - n/a" if matrix
                              else " ".join(f"{s[:8]:>8}" for s in STATES)))
    for p in files_in(d):
        rs, _ = rows_of(p)
        if not rs: continue
        c = {s: 0 for s in STATES}
        for r in rs: c[r["state"]] += 1
        g = os.path.dirname(rel(d, p)) or "."
        groups.setdefault(g, {s: 0 for s in STATES})
        for s in STATES: tot[s] += c[s]; groups[g][s] += c[s]
        if matrix:
            print(f"{rel(d, p)[:52]:52} " + "".join(LETTER[r["state"]] for r in rs))
        else:
            print(f"{rel(d, p)[:52]:52} " + " ".join(f"{c[s]:>8}" for s in STATES))
        if want or show:
            for r in rs:
                if (not want or r["state"] == want):
                    print(f"    {r['n']:>2} {r['part'][:34]:34} {r['state']:15} {r['evidence'][:90]}")
    for g, c in sorted(groups.items()):
        print(f"{'[' + g + ']':52} " + " ".join(f"{c[s]:>8}" for s in STATES))
    print(f"{'TOTAL':52} " + " ".join(f"{tot[s]:>8}" for s in STATES) + f"   rows {sum(tot.values())}")


def cmd_touch(args):
    show_all = opt(args, "--all", flag=True); d = folder(args)
    toks = [os.path.basename(t.rstrip("/")) for t in args if t.strip()]
    if not toks: die("touch needs at least one file, toggle or feature name")
    hits = 0
    for p in files_in(d):
        rs, _ = rows_of(p)
        for r in rs:
            if r["state"] == "built" and not show_all: continue
            text = r["evidence"] + " " + r["touches"]
            found = [t for t in toks if re.search(r"(?<![\w.])" + re.escape(t) + r"(?![\w])", text)]
            if found:
                hits += 1
                print(f"{rel(d, p)}#{r['n']} {r['part'][:30]:30} {r['state']:15} via {', '.join(found)}")
    print(f"{hits} rows to re-check" + ("" if show_all else " (built rows left out; --all to include)"))


def find_row(rs, key):
    if key.isdigit():
        m = [r for r in rs if r["n"] == int(key) and r["kind"] == "table"] or [r for r in rs if r["n"] == int(key)]
    else:
        m = [r for r in rs if r["part"].lower().startswith(key.lower())]
    if len(m) != 1: die(f"row '{key}': {len(m)} matches")
    return m[0]


def cmd_tick(args):
    ev = opt(args, "--evidence"); new = opt(args, "--state", "built"); date = opt(args, "--date") or datetime.date.today().isoformat()
    dry = opt(args, "--dry", flag=True); d = folder(args)
    if len(args) != 2 or not ev: die("tick FILE ROW --evidence \"...\"")
    if new not in STATES: die(f"state must be one of {STATES}")
    if "|" in ev: die("evidence may not hold '|' (it would break the table)")
    path = args[0] if os.path.isabs(args[0]) or os.path.exists(args[0]) else os.path.join(d, args[0])
    if not os.path.exists(path): die(f"no file {path}")
    rs, lines = rows_of(path)
    r = find_row(rs, args[1]); old = lines[r["line"]]
    if r["kind"] == "table":
        cells = [c.strip() for c in old.strip().strip("|").split("|")]
        struck = " ".join(re.findall(r"~~.*?~~", cells[2])); live = re.sub(r"~~.*?~~", "", cells[2]).strip()
        cells[2] = (struck + " " if struck else "") + f"~~{live}~~ {new} ({date})"   # old states stay, struck
        cells[3] = f"{cells[3]} / {date}: {ev}"
        lines[r["line"]] = "| " + " | ".join(cells) + " |"
    else:
        mark = {"built": "x", "partly": "~"}.get(new, " ")
        lines[r["line"]] = re.sub(r"- \[[ ~xX]\] ", f"- [{mark}] ~~[{old.split('[')[1][0]}]~~ ", old, count=1) + f" ({date}: {ev})"
    log = f"- {date} row {r['n']} ({r['part'][:40]}): {r['state']} -> {new}. {ev}"
    if "## Changes" in lines:
        k = lines.index("## Changes") + 1
        while k < len(lines) and lines[k].startswith("- "): k += 1
        lines.insert(k, log)
    else:
        lines += ["", "## Changes", log]
    if dry:
        print("DRY:", lines[r["line"]][:300]); print("DRY:", log)
    else:
        text = "\n".join(lines)
        with open(path, "w", encoding="utf-8") as f: f.write(text if text.endswith("\n") else text + "\n")
        print(f"ticked {rel(d, path)}#{r['n']}: {r['state']} -> {new}")
    me = rel(d, path)
    for p in files_in(d):
        prs, _ = rows_of(p)
        for q in prs:
            if f"As {me} row {r['n']}" in q["evidence"]:
                print(f"  copies it, re-check: {rel(d, p)}#{q['n']} ({q['state']})")
            deps = re.findall(r"after:([\w./-]+\.md)#(\d+)", q["touches"])
            if deps and any(f == me and int(n) == r["n"] for f, n in deps):
                ok = True
                for f, n in deps:
                    fr, _ = rows_of(os.path.join(d, f)) if os.path.exists(os.path.join(d, f)) else ([], [])
                    st = new if (f == me and int(n) == r["n"]) else next((x["state"] for x in fr if x["n"] == int(n)), None)
                    ok = ok and st == "built"
                print(f"  {'UNBLOCKED' if ok else 'still waits'}: {rel(d, p)}#{q['n']} {q['part'][:40]}")


def main():
    a = sys.argv[1:]
    if not a or a[0] in ("-h", "--help", "help"):
        print(__doc__); return
    c = a.pop(0)
    if c == "scan": cmd_scan(a)
    elif c == "touch": cmd_touch(a)
    elif c == "tick": cmd_tick(a)
    else: die(f"unknown command {c}\n" + __doc__)


if __name__ == "__main__":
    main()
