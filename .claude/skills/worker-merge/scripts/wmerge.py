"""wmerge.py - merge a worker's work into the main tree by a real three-way merge, file by file.

Usage:
  python3 -I wmerge.py WORKTREE MAIN [--apply] [--union FILE ...] [--backup DIR]
  python3 -I wmerge.py --base BASEDIR --work WORKDIR MAIN [--apply] ...   (worker copies without git)

WORKTREE: a git worktree made by mkwt.sh: the base snapshot is STAGED (the index), the worker's own edits are unstaged,
          its new files are untracked. Base of file f = `git show :f`; worker's version = WORKTREE/f.
MAIN:     the main checkout to merge into (may hold its own uncommitted edits, e.g. TEMP probes or earlier merges).
Per file: main == base -> take the worker's file; else `git merge-file` (main, base, worker). Files in the UNION set (shared
registries where workers only ever ADD lines: toggle files, SelfTest call lines, loc tables) merge with --union, so two
features adding lines at the same spot keep both. Others report real conflicts (markers left only with --apply).
New untracked files: copied if MAIN lacks them; reported if MAIN already has a different file.
A file whose added lines are ALL already in MAIN is skipped as 'already in' (guards against merging a worker twice,
which union merge would otherwise duplicate).
--resolve: conflict hunks where one side only ADDED lines to the base (diff3 view) are settled as the other side's lines plus
          those added lines (before or after, as the adder placed them); interleaved changes stay conflicts. Reported per hunk.
Default is a dry run (prints the plan). --apply writes, after copying every touched MAIN file to --backup (required).
No args: print this help.
"""
import os, subprocess, sys, shutil, filecmp, tempfile

UNION_DEFAULT = ["App/UiOptions.cs", "App/OptionsMenu.cs", "App/TacView.cs", "Bench/Program.cs",
                 "Sim/Tactical/SelfTest.cs", "Data/tactical/events.loc.json"]

def added_lines(base, theirs):
    import difflib
    b = base.decode("utf-8", "replace").split("\n"); t = theirs.decode("utf-8", "replace").split("\n")
    return set(l.strip() for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, b, t, autojunk=False).get_opcodes()
               if tag in ("replace", "insert") for l in t[j1:j2] if l.strip())

def run(args, cwd=None):
    return subprocess.run(args, cwd=cwd, capture_output=True, text=True)

def resolve_hunks(text):
    """Settle diff3 conflict hunks where one side only added lines. Returns (text, settled, left)."""
    L = text.split("\n"); out = []; i = 0; settled = left = 0
    def extra(x, base):
        xs = [l.strip() for l in x]; bs = [l.strip() for l in base]
        k = 0; pos = []
        for j, l in enumerate(xs):
            if k < len(bs) and l == bs[k]: pos.append(j); k += 1
        if k < len(bs): return None
        if not pos: return (list(x), [])
        a, b = pos[0], pos[-1]
        if pos != list(range(a, b + 1)): return None   # additions between base lines: interleaved
        return (list(x[:a]), list(x[b + 1:]))
    while i < len(L):
        if not L[i].startswith("<<<<<<< "):
            out.append(L[i]); i += 1; continue
        try:
            m = next(j for j in range(i, len(L)) if L[j].startswith("||||||| "))
            e = next(j for j in range(m, len(L)) if L[j] == "=======")
            z = next(j for j in range(e, len(L)) if L[j].startswith(">>>>>>> "))
        except StopIteration:
            out.extend(L[i:]); break
        mine, base, work = L[i + 1:m], L[m + 1:e], L[e + 1:z]
        w, mn = extra(work, base), extra(mine, base)
        if w is not None:
            out.extend(w[0] + mine + w[1]); settled += 1
        elif mn is not None:
            out.extend(mn[0] + work + mn[1]); settled += 1
        else:
            out.extend(["<<<<<<< main"] + mine + ["======="] + work + [">>>>>>> worker"]); left += 1
        i = z + 1
    return "\n".join(out), settled, left

def main(a):
    if not a or a[0] in ("-h", "--help"):
        print(__doc__); return 0
    apply = "--apply" in a; a = [x for x in a if x != "--apply"]
    def opt(name, many=False):
        if name not in a: return [] if many else None
        i = a.index(name); vals = []
        j = i + 1
        while j < len(a) and not a[j].startswith("--") and (many or not vals):
            vals.append(a[j]); j += 1
        del a[i:j]
        return vals if many else (vals[0] if vals else None)
    union = set(UNION_DEFAULT) | set(opt("--union", True))
    resolve = "--resolve" in a
    if resolve: a.remove("--resolve")
    backup = opt("--backup"); base_dir = opt("--base"); work_dir = opt("--work")
    if base_dir:
        main_dir = a[0]; work = work_dir
        changed, new = [], []
        for root, _, files in os.walk(work):
            if any(p in root for p in ("/bin", "/obj", "/.git")): continue
            for fn in files:
                rel = os.path.relpath(os.path.join(root, fn), work)
                b = os.path.join(base_dir, rel)
                if not os.path.exists(b): new.append(rel)
                elif not filecmp.cmp(b, os.path.join(work, rel), shallow=False): changed.append(rel)
        base_of = lambda f: open(os.path.join(base_dir, f), "rb").read()
    else:
        work, main_dir = a[0], a[1]
        changed = [l for l in run(["git", "diff", "--name-only"], work).stdout.split("\n") if l]
        new = [l for l in run(["git", "ls-files", "-o", "--exclude-standard"], work).stdout.split("\n")
               if l and not l.startswith(".claude/")]
        base_of = lambda f: subprocess.run(["git", "show", ":" + f], cwd=work, capture_output=True).stdout
    if apply and not backup:
        print("--apply needs --backup DIR"); return 2
    conflicts = 0
    for f in sorted(changed):
        m = os.path.join(main_dir, f); w = os.path.join(work, f)
        base = base_of(f); mine = open(m, "rb").read() if os.path.exists(m) else None
        if mine is None:
            print(f"MISSING in main: {f}"); conflicts += 1; continue
        theirs = open(w, "rb").read()
        added = added_lines(base, theirs)
        if mine == base:
            verdict, out = "take worker", theirs
        elif added and added <= set(l.strip() for l in mine.decode("utf-8", "replace").split("\n")):
            print(f"{'already in':14s} {f} (every line the worker added is already in main: skipped)"); continue
        else:
            with tempfile.TemporaryDirectory() as t:
                pb, pm, pw = (os.path.join(t, n) for n in ("base", "main", "work"))
                open(pb, "wb").write(base); open(pm, "wb").write(mine); shutil.copy(w, pw)
                args = ["git", "merge-file", "-p"] + (["--union"] if f in union else (["--diff3"] if resolve else [])) + [pm, pb, pw]
                r = subprocess.run(args, capture_output=True)
                out = r.stdout; n = r.returncode
                settled = 0
                if n > 0 and resolve:
                    txt, settled, n = resolve_hunks(out.decode("utf-8", "replace")); out = txt.encode("utf-8")
                verdict = ("union merge" if f in union else ("merged" if not settled else f"settled {settled}")) if n == 0 else f"CONFLICTS {n}"
                if n > 0: conflicts += n
        print(f"{verdict:14s} {f}")
        if apply:
            os.makedirs(os.path.dirname(os.path.join(backup, f)) or backup, exist_ok=True)
            shutil.copy2(m, os.path.join(backup, f)); open(m, "wb").write(out)
    for f in sorted(new):
        m = os.path.join(main_dir, f); w = os.path.join(work, f)
        if os.path.exists(m) and not filecmp.cmp(m, w, shallow=False):
            print(f"NEW-CLASH      {f} (main has a different file)"); conflicts += 1; continue
        if os.path.exists(m): print(f"same           {f}"); continue
        print(f"new file       {f}")
        if apply:
            os.makedirs(os.path.dirname(m), exist_ok=True); shutil.copy2(w, m)
    print(f"{'APPLIED' if apply else 'DRY RUN'}: {len(changed)} changed, {len(new)} new, {conflicts} conflicts")
    return 1 if conflicts else 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
