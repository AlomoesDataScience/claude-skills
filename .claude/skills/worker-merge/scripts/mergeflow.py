"""mergeflow.py - the whole worker merge in one command, short output (worker-merge skill).

The user 2026-12-05: "Can you build a proper merge tool? Reduces token usage." and "you can overwrite specific lines with specific
lines in case of a conflict or an impropper merge."

Usage:
  python3 -I mergeflow.py merge PROFILE SLUG [SLUG ...] [--apply]   dry run (default) or apply, one worktree after another
  python3 -I mergeflow.py fix FILE --old "LINE" --new "LINE" [--new "LINE" ...] [--apply]
                                       replace one line (matched stripped, must be unique) with new lines; in code files the old
                                       line stays as a comment "... as it was (merge fix, DATE)"; --new "" deletes nothing, it
                                       only comments the old line out. Conflict blocks: --hunk N --take main|worker|both
  python3 -I mergeflow.py check PROFILE [--suite]                  build, the guard hashes, conflict-marker scan, (suite in background)
PROFILE: JSON (see the 4X engine's plans/merge-profile.json): main, worktrees, backup, union, build, guards, alloff, suite.
merge: wmerge.py --resolve per worktree (one-side-added hunks settled), backups under PROFILE backup/<slug>-<time>; stops at the
first worktree with a conflict it cannot settle and prints that hunk with 3 lines of context. A worker's NEW default-on toggles
(TAC_* "!= \"0\"" lines it added to the toggle file) are added to the profile's all-off list on --apply.
check: prints one line per step; the all-off guard must equal its hash; all-on is info (compared with the last run, kept in the
profile's state file). Suite: started in the background with a done file; the line to wait on is printed.
No args: print this help.
"""
import json, os, re, subprocess, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
CODE = (".cs", ".py", ".js", ".ts", ".java", ".c", ".cpp", ".h")
TOG = re.compile(r'GetEnvironmentVariable\("(TAC_[A-Z0-9_]+)"\) != "0"')

def sh(cmd, cwd, env=None, timeout=None):
    e = dict(os.environ); e.update(env or {})
    return subprocess.run(cmd, cwd=cwd, shell=isinstance(cmd, str), capture_output=True, text=True, env=e, timeout=timeout)

def load(p):
    pr = json.load(open(p)); pr["_dir"] = os.path.dirname(os.path.abspath(p)); pr["_path"] = p
    for k in ("main", "worktrees", "backup"):
        if k in pr and not os.path.isabs(pr[k]): pr[k] = os.path.normpath(os.path.join(pr["_dir"], pr[k]))
    return pr

def merge(pr, slugs, apply):
    wm = os.path.join(HERE, "wmerge.py")
    for slug in slugs:
        wt = os.path.join(pr["worktrees"], slug)
        if not os.path.isdir(wt):   # 2026-12-05: a slug without its folder prefix ("eq1" for "src-eq1") printed an empty line and exit 0
            alt = [d for d in os.listdir(pr["worktrees"]) if d.endswith("-" + slug)] if os.path.isdir(pr["worktrees"]) else []
            print(f"{slug}: NO SUCH WORKTREE {wt}" + (f"; did you mean {', '.join(alt)}?" if alt else ""))
            return 1
        args = [sys.executable, "-I", wm, wt, pr["main"], "--resolve", "--union"] + pr.get("union", [])
        r = subprocess.run(args, capture_output=True, text=True)
        lines = r.stdout.strip().split("\n")
        bad = [l for l in lines if l.startswith(("CONFLICTS", "NEW-CLASH", "MISSING"))]
        settled = [l for l in lines if l.startswith("settled")]
        print(f"{slug}: {lines[-1]}" + (f"; {len(settled)} files settled by --resolve" if settled else ""))
        for l in bad + settled: print("   " + l)
        if bad:
            print(f"   STOP: unsettled conflict in {slug}. See the hunk with: wmerge.py {wt} {pr['main']} (dry run), then fix --hunk")
            return 1
        if apply:
            bk = os.path.join(pr["backup"], f"{slug}-{time.strftime('%H%M%S')}")
            r = subprocess.run(args + ["--apply", "--backup", bk], capture_output=True, text=True)
            print(f"   {r.stdout.strip().split(chr(10))[-1]} (backup {bk})")
            tf = pr.get("alloff", {}).get("file")
            if tf:
                base = sh(["git", "show", ":" + tf], wt).stdout; work = open(os.path.join(wt, tf)).read()
                new = sorted(set(TOG.findall(work)) - set(TOG.findall(base)))
                lst = pr["alloff"].setdefault("off", [])
                add = [t for t in new if t not in lst]
                if add:
                    lst.extend(add); save(pr); print(f"   all-off list += {' '.join(add)}")
    return 0

def save(pr):
    out = {k: v for k, v in pr.items() if not k.startswith("_")}
    raw = json.load(open(pr["_path"]))
    for k in ("main", "worktrees", "backup"): out[k] = raw.get(k, out.get(k))
    json.dump(out, open(pr["_path"], "w"), indent=1); open(pr["_path"], "a").write("\n")

def fix(f, olds, news, hunk, take, apply):
    L = open(f).read().split("\n"); date = time.strftime("%Y-%m-%d")
    if hunk is not None:
        starts = [i for i, l in enumerate(L) if l.startswith("<<<<<<<")]
        if hunk < 1 or hunk > len(starts): print(f"no conflict block {hunk} ({len(starts)} in file)"); return 1
        a = starts[hunk - 1]
        e = next(j for j in range(a, len(L)) if L[j] == "=======")
        z = next(j for j in range(e, len(L)) if L[j].startswith(">>>>>>>"))
        b = next((j for j in range(a, e) if L[j].startswith("|||||||")), e)
        mine, work = L[a + 1:b], L[e + 1:z]
        keep = {"main": mine, "worker": work, "both": mine + [l for l in work if l.strip() not in {m.strip() for m in mine}]}[take]
        print(f"block {hunk} (lines {a + 1}-{z + 1}) -> {take}: {len(keep)} lines")
        L[a:z + 1] = keep
    else:
        old = olds[0].strip()
        hits = [i for i, l in enumerate(L) if l.strip() == old]
        if len(hits) != 1: print(f"--old matches {len(hits)} lines (needs exactly 1)"); return 1
        i = hits[0]; ind = L[i][:len(L[i]) - len(L[i].lstrip())]
        rep = []
        if f.endswith(CODE): rep.append(f"{ind}// {old}   ... as it was (merge fix, {date})")
        rep += [ind + n.strip() if n.strip() else "" for n in news if n.strip()]
        print(f"line {i + 1}: {old[:70]} -> {len(rep)} lines")
        L[i:i + 1] = rep
    if apply:
        open(f, "w").write("\n".join(L)); print("written")
    else: print("dry run (add --apply)")
    return 0

def check(pr, suite):
    m = pr["main"]; st = os.path.join(pr["_dir"], pr.get("state", "merge-state.json"))
    state = json.load(open(st)) if os.path.exists(st) else {}
    marks = sh("grep -rln --include=*.cs --include=*.json -e '^<<<<<<< ' -e '^>>>>>>> ' " + " ".join(pr.get("scan", ["."])), m).stdout.split()
    print(f"markers: {'none' if not marks else ' '.join(marks)}")
    if marks: return 1
    b = pr["build"]; r = sh(b["cmd"], m, timeout=b.get("timeout", 900))
    errs = sorted(set(l.strip()[:160] for l in (r.stdout + r.stderr).split("\n") if " error " in l))
    ok = re.search(b.get("ok", "Build succeeded"), r.stdout) and not errs
    print(f"build: {'ok' if ok else 'FAILED'}"); [print("   " + e) for e in errs[:6]]
    if not ok: return 1
    for g in pr.get("guards", []):
        env = {t: "0" for t in pr.get("alloff", {}).get("off", [])} if g.get("env") == "ALLOFF" else dict(g.get("env", {}))
        r = sh(g["cmd"], m, env=env, timeout=g.get("timeout", 900))
        hm = re.search(g.get("hash", r"hash\s+([0-9A-F]{16})"), r.stdout)
        h = hm.group(1) if hm else "none"
        if g.get("expect"): verdict = "PASS" if h == g["expect"] else f"DIFFERENT (expected {g['expect']})"
        else: verdict = f"info (last {state.get(g['name'], 'none')})"
        print(f"{g['name']}: {h} {verdict}"); state[g["name"]] = h
    json.dump(state, open(st, "w"), indent=1)
    if suite and "suite" in pr:
        s = pr["suite"]; done = s["done"]
        subprocess.Popen(f"( {s['cmd']} ) > {s['log']} 2>&1; touch {done}", cwd=m, shell=True, start_new_session=True)
        print(f"suite: started; wait for {done}, then: grep -E '{s.get('fails', 'checks FAIL')}' {s['log']}")
    return 0

def main(a):
    if not a: print(__doc__); return 0
    apply = "--apply" in a; a = [x for x in a if x != "--apply"]
    if a[0] == "merge": return merge(load(a[1]), a[2:], apply)
    if a[0] == "check": return check(load(a[1]), "--suite" in a)
    if a[0] == "fix":
        def opts(k): return [a[i + 1] for i, x in enumerate(a) if x == k and i + 1 < len(a)]
        h = opts("--hunk"); t = opts("--take")
        return fix(a[1], opts("--old"), opts("--new"), int(h[0]) if h else None, t[0] if t else "both", apply)
    print(__doc__); return 2

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
