"""redundancy.py - find every copy of a question, answer or decision and show whether the copies agree (redundant-docs skill).

Usage: python3 -I redundancy.py TERM [TERM ...] [--root DIR] [--window 8]
  TERM     a question id (KZ-2, POL-1, VSM-1) or a phrase; each is searched case-insensitively in .md files
  --root   folder to search (default: the workspace); .claude/processes, .claude/skills, Projects, memory are included,
           archives, worktrees, release and node folders are skipped
  --window lines after each hit searched for an answer (a quoted string or a line with "answer"/"the user")
Prints per term: each file:line hit, ANSWERED or NO ANSWER NEARBY, and groups the quoted answers by their first 60 characters
(normalised) so a copy that differs from the others stands out (DIFFERS).
Fails when: an answer is paraphrased rather than quoted (it then looks like a different answer: read those by hand); a term is
too common (use the id, not a word).
"""
import os, re, sys

SKIP = {"archive", "Archive", "worktrees", "release", "node_modules", ".git", "bin", "obj", "sources"}

def files(root):
    for d, ds, fs in os.walk(root):
        ds[:] = [x for x in ds if x not in SKIP]
        for f in fs:
            if f.endswith(".md"): yield os.path.join(d, f)
    # the auto-memory folder: ~/.claude/projects/<workspace path with / as ->/memory (derived, so no user name is written here)
    mem = os.path.join(os.path.expanduser("~/.claude/projects"), re.sub(r"[^A-Za-z0-9]", "-", root), "memory")
    if os.path.isdir(mem) and not root.startswith(mem):
        for f in os.listdir(mem):
            if f.endswith(".md"): yield os.path.join(mem, f)

def norm(s): return re.sub(r"[^a-z0-9 ]", "", s.lower())[:60]

def main(a):
    if not a or a[0].startswith("-"): print(__doc__); return
    root = a[a.index("--root") + 1] if "--root" in a else os.path.abspath(os.path.join(os.path.dirname(__file__), *[".."] * 4))
    win = int(a[a.index("--window") + 1]) if "--window" in a else 8
    terms = [t for i, t in enumerate(a) if not t.startswith("--") and (i == 0 or a[i - 1] not in ("--root", "--window"))]
    fl = list(files(root))
    for t in terms:
        rx = re.compile(re.escape(t), re.I); hits = []; groups = {}
        for p in fl:
            try: L = open(p, errors="replace").read().split("\n")
            except OSError: continue
            for i, l in enumerate(L):
                if not rx.search(l): continue
                # as it was: near = "\n".join(L[i:i + win]) (missed an answer block that starts just above the id; docrev1 #6, 2026-12-07)
                near = "\n".join(L[max(0, i - 3):i + win]); q = re.findall(r'"([^"]{12,})"', near)
                ans = bool(q) or bool(re.search(r"answer|the user", near, re.I))
                hits.append((p, i + 1, ans, q[0] if q else ""))
                if q: groups.setdefault(norm(q[0]), []).append(f"{os.path.relpath(p, root)}:{i + 1}")
        print(f"== {t}: {len(hits)} hit(s) in {len({h[0] for h in hits})} file(s)")
        for p, n, ans, q in hits[:40]:
            print(f"  {'ANSWERED      ' if ans else 'NO ANSWER NEARBY'} {os.path.relpath(p, root)}:{n}")
        if len(groups) > 1:
            print("  quoted answers differ by opening text (check these agree):")
            for k, v in groups.items(): print(f"   DIFFERS? '{k}' at {', '.join(v[:4])}")

if __name__ == "__main__":
    main(sys.argv[1:])
