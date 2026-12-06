"""contradict.py - find contradictions between plans and docs (read-only; doc-standards skill).

The user 2026-12-05: "set up a document finder to find contradictions in plans."

Usage:
  python3 -I contradict.py PATH [PATH ...] [--cap N] [--kinds items,status,answers,values,stands]
PATH: files or folders (*.md read recursively; folders named worktrees, .git, Archive, archive are skipped).

What it reports (each finding names both places, file:line; it never picks a winner and never edits):
  items    one checklist item ID ("- [x] 3." / "- [ ] RG.") listed twice with different boxes in ONE section of one file (each plan numbers
           its own items, so files are not compared with each other; a REVIEW copy is checked with cmp, not here)
  status   one toggle (TAC_*), flag or item ID called built/committed/merged on one line and not built/documented only/OPEN
           on another (same file or across files), unless the older line is marked superseded
  answers  one question label (DR-1, LS-10, ...) struck through/answered in one place and listed OPEN or unanswered elsewhere
  values   one key with different values: "<key> = <number>" settings, "<Army/unit> ... hHour HH:MM" or "<Army> ... step(s) off at HH:MM"
  stands   "Where it stands" / "Status" blocks that give different HEAD commits or "N of M checks FAIL" for the same date
A hit is a lead, not a verdict: read both lines. Lines containing "superseded", "as it was" or "~~" (struck) count as old.
The deeper, meaning-level check is the doc-checker agent (.claude/agents/doc-checker.md, item 5).
No args: print this help.
"""
import os
import re
import sys
from collections import defaultdict

SKIP_DIRS = {"worktrees", ".git", "Archive", "archive", "node_modules", "bin", "obj", "results"}   # results: run output, not plan text
OLD = re.compile(r"superseded|as it was|~~", re.I)
ITEM = re.compile(r"^\s*- \[( |x|~)\]\s+([A-Z]{0,4}-?\d+[a-z]?(?: \+ [A-Z]\d)?|[A-Z]{1,4})\.\s")
BUILT = re.compile(r"\b(built|committed|merged|done)\b", re.I)
NOTBUILT = re.compile(r"\b(not built|documented only|NOT BUILT|OPEN:)", re.I)
TOGGLE = re.compile(r"\bTAC_[A-Z0-9]+\b")
LABEL = re.compile(r"\b([A-Z]{2,4}-\d{1,2}[ab]?)\b")
SETTING = re.compile(r"\b([A-Z][a-z]+(?:[A-Z][a-z0-9]*)+)\s*=\s*(-?\d+(?:\.\d+)?)\b")   # CamelCase names only (SuppressAccuracy, HaltS)
HHOUR = re.compile(r"(9th Army|4th Panzer Army|Army Detachment Kempf|Kempf|XLVIII|II SS|III Pz)[^.\n]{0,60}?(?:hHour\"?:?\s*\"?|step(?:s|ped)? off (?:at )?)(\d{1,2}:\d{2})")
HEAD = re.compile(r"HEAD\s+\**([0-9a-f]{7,12})\**")
FAILS = re.compile(r"(\d+) of (\d+)(?: checks)? FAIL")
DATE = re.compile(r"20\d\d-\d\d-\d\d")


def files(paths):
    for p in paths:
        if os.path.isfile(p):
            yield p
            continue
        for root, dirs, fs in os.walk(p):
            dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
            for f in fs:
                if f.endswith(".md"):
                    yield os.path.join(root, f)


def main(argv):
    if not argv:
        print(__doc__)
        return 0
    cap, kinds, paths = 40, {"items", "status", "answers", "values", "stands"}, []
    i = 0
    while i < len(argv):
        if argv[i] == "--cap":
            cap = int(argv[i + 1]); i += 2; continue
        if argv[i] == "--kinds":
            kinds = set(argv[i + 1].split(",")); i += 2; continue
        paths.append(argv[i]); i += 1

    items = defaultdict(list)      # id -> [(box, file, line, old)]
    status = defaultdict(list)     # key -> [(built?, file, line, text)]
    answers = defaultdict(list)    # label -> [(answered?, file, line)]
    values = defaultdict(list)     # key -> [(value, file, line)]
    stands = []                    # (file, line, date, head, fails)
    for f in files(paths):
        try:
            lines = open(f, encoding="utf-8", errors="replace").read().split("\n")
        except OSError:
            continue
        short = os.path.relpath(f)
        date = ""; sect = ""
        for n, l in enumerate(lines, 1):
            if l.startswith("#"):
                sect = l.strip()[:60]
            old = bool(OLD.search(l))
            m = ITEM.match(l)
            if m:
                items[(short + (" / " + sect if sect else ""), m.group(2))].append((m.group(1), short, n, old or "duplicate" in l))
            if not old:
                b, nb = bool(BUILT.search(l)), bool(NOTBUILT.search(l))
                if b != nb:
                    for t in set(TOGGLE.findall(l)):
                        status[t].append((b, short, n, l.strip()[:90]))
            for lab in set(LABEL.findall(l)):
                if lab.startswith("TAC") or lab.startswith("UTC"):
                    continue
                own = re.search(r"\*\*" + re.escape(lab) + r"\*\*", l)   # the label's own entry, not a mention ("see WC-10")
                if "~~**" + lab in l or (own and "answered" in l.lower()):
                    answers[lab].append((True, short, n))
                elif not old and "answered" not in l.lower() and (re.search(r"- \*\*" + re.escape(lab) + r"\*\*", l) or "OPEN" in l):
                    answers[lab].append((False, short, n))
            if not old:
                seen = {}
                for k, v in SETTING.findall(l):
                    seen.setdefault(k, v)   # one line naming a key twice = a before/after statement: keep the first only
                for k, v in seen.items():
                    values["setting " + k].append((v, short, n))
                for who, hh in HHOUR.findall(l):
                    values["hHour " + who].append((hh, short, n))
            d = DATE.search(l)
            if l.startswith("#") and d:
                date = d.group(0)
            if re.match(r"\s*##? .*(Where it stands|Status)", l) and not old:
                blk = "\n".join(lines[n - 1:n + 8])
                h, fl = HEAD.search(blk), FAILS.search(blk)
                stands.append((short, n, (DATE.search(l) or DATE.search(blk) or re.match("", "")).group(0) or date,
                               h.group(1) if h else None, fl.group(0) if fl else None))

    out = []
    if "items" in kinds:
        for k, v in items.items():
            live = [x for x in v if not x[3]]
            if len({x[0] for x in live}) > 1:
                out.append(f"items  '{k[1]}' in {k[0]}: " + "; ".join(f"[{b}] line {ln}" for b, fl, ln, _ in live))
    if "status" in kinds:
        for k, v in status.items():
            if len({x[0] for x in v}) > 1:
                yes = next(x for x in v if x[0]); no = next(x for x in v if not x[0])
                out.append(f"status {k}: built at {yes[1]}:{yes[2]} vs NOT built at {no[1]}:{no[2]} ({no[3]})")
    if "answers" in kinds:
        for k, v in answers.items():
            if len({x[0] for x in v}) > 1:
                a = next(x for x in v if x[0]); o = next(x for x in v if not x[0])
                out.append(f"answer {k}: answered at {a[1]}:{a[2]} vs open at {o[1]}:{o[2]}")
    if "values" in kinds:
        for k, v in values.items():
            if len({x[0] for x in v}) > 1:
                out.append(f"value  {k}: " + "; ".join(f"{val} at {fl}:{ln}" for val, fl, ln in v[:4]) + (" ..." if len(v) > 4 else ""))
    if "stands" in kinds:
        byd = defaultdict(list)
        for s in stands:
            byd[s[2]].append(s)
        for d, v in byd.items():
            heads = {s[3] for s in v if s[3]}; fails = {s[4] for s in v if s[4]}
            if len(heads) > 1 or len(fails) > 1:
                out.append(f"stands {d or '(no date)'}: " + "; ".join(f"{s[0]}:{s[1]} HEAD {s[3]} {s[4]}" for s in v))
    for line in out[:cap]:
        print(line)
    print(f"{len(out)} possible contradictions" + (f" (first {cap} shown; --cap N)" if len(out) > cap else ""))
    return 1 if out else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
