"""churnscan.py - find likely allocation (churn) sites in C# code, and sample a process's memory.

Usage:
  churnscan.py scan PATH... [--hot NAME,NAME] [--loops] [--n 40]
      List lines that allocate on the managed heap: ToList/ToArray, new collections and arrays, LINQ, lambdas
      (capture objects), string building, boxing, Keys/Values copies. PATH = .cs files or folders.
      --hot   only inside the bodies of these methods (e.g. Step,Tick,LiveTick,Render)
      --loops only lines inside a for/foreach/while body (the per-element cost)
      Prints a per-file count, then the lines, highest-cost pattern first. It's a candidate list; measure
      before fixing.
  churnscan.py rss PID [--every 1] [--for 60]
      Sample VmRSS of PID and print min/max, number of drops (GC sawtooth) and the trend. Use it to tell
      LEAK (steady rise, no drops) from CHURN (sawtooth that drops back).

Read only. Run with python3 -I.
"""
import os, re, sys, time

PATTERNS = [  # (weight, label, regex)
    (5, "ToList/ToArray copy", r"\.To(List|Array|Dictionary|HashSet)\s*\("),
    (5, "Keys/Values copy", r"\.(Keys|Values)\s*\.\s*To(List|Array)"),
    (4, "new collection", r"\bnew\s+(List|Dictionary|HashSet|SortedDictionary|SortedSet|Queue|Stack|LinkedList)\s*<"),
    (4, "new array", r"\bnew\s+[A-Za-z_][\w.<>]*\s*\[\s*[^\]\s]"),
    (3, "LINQ (iterator + delegate)", r"\.(Where|Select|SelectMany|OrderBy|OrderByDescending|ThenBy|GroupBy|Distinct|Concat|Zip|Skip|Take|Reverse)\s*\("),
    (2, "LINQ scalar (delegate if it captures)", r"\.(Any|All|Count|Sum|Min|Max|Average|First|FirstOrDefault|Last|LastOrDefault|Single)\s*\(\s*\w+\s*=>"),
    (3, "lambda (capture object if it uses locals)", r"(\(\s*[\w\s,]*\)|\b\w+)\s*=>\s*[^>]"),
    (3, "string building", r"\$\"|string\.(Format|Join|Concat)\s*\(|\.ToString\s*\(|\+\s*\"[^\"]*\"\s*\+"),
    (2, "boxing / interface enumeration", r"\(object\)|\bIEnumerable<|\bIList<|\bICollection<"),
    (2, "params / tuple array", r"\bparams\b|\bnew\s*\(\s*\)"),
    (1, "new object", r"\bnew\s+[A-Z]\w*\s*\("),
]
LOOP = re.compile(r"^\s*(for|foreach|while|do)\b|Parallel\.For(Each)?\s*\(")

def strip(line):
    line = re.sub(r"//.*", "", line)
    return line

def files(paths):
    for p in paths:
        if os.path.isdir(p):
            for root, dirs, fs in os.walk(p):
                dirs[:] = [d for d in dirs if d not in ("bin", "obj", ".git")]
                for f in sorted(fs):
                    if f.endswith(".cs"):
                        yield os.path.join(root, f)
        elif p.endswith(".cs"):
            yield p

def scan(path, hot, loops_only):
    out = []
    try:
        lines = open(path, encoding="utf-8", errors="replace").read().split("\n")
    except OSError:
        return out
    depth = 0
    hot_until = None          # depth at which the current hot method's body closes
    pending_hot = False
    loop_stack = []           # depths at which loop bodies close
    pending_loop = False
    in_block_comment = False
    for i, raw in enumerate(lines, 1):
        line = raw
        if in_block_comment:
            if "*/" in line:
                line = line.split("*/", 1)[1]; in_block_comment = False
            else:
                continue
        if "/*" in line and "*/" not in line:
            line = line.split("/*", 1)[0]; in_block_comment = True
        code = strip(line)
        if hot and hot_until is None and re.search(r"\b(" + "|".join(map(re.escape, hot)) + r")\s*\(", code) \
                and not code.rstrip().endswith(";"):
            pending_hot = True
        if LOOP.search(code):
            pending_loop = True
        in_hot = hot_until is not None or not hot
        in_loop = bool(loop_stack) or (pending_loop and "{" not in code)
        if in_hot and (in_loop or not loops_only) and code.strip():
            for w, label, rx in PATTERNS:
                if re.search(rx, code):
                    out.append((w, i, label, raw.strip()[:150], bool(loop_stack) or pending_loop))
                    break
        for ch in code:
            if ch == "{":
                depth += 1
                if pending_hot:
                    hot_until = depth; pending_hot = False
                if pending_loop:
                    loop_stack.append(depth); pending_loop = False
            elif ch == "}":
                if loop_stack and loop_stack[-1] == depth:
                    loop_stack.pop()
                if hot_until == depth:
                    hot_until = None
                depth -= 1
        if pending_loop and code.rstrip().endswith(";"):
            pending_loop = False   # one-line loop body
    return out

def cmd_scan(args):
    hot, loops_only, n, paths = None, False, 40, []
    it = iter(args)
    for a in it:
        if a == "--hot": hot = [h for h in next(it).split(",") if h]
        elif a == "--loops": loops_only = True
        elif a == "--n": n = int(next(it))
        else: paths.append(a)
    if not paths:
        print(__doc__); return
    hits = []
    for f in files(paths):
        for h in scan(f, hot, loops_only):
            hits.append((f,) + h)
    per = {}
    for h in hits:
        per[h[0]] = per.get(h[0], 0) + h[1] * (2 if h[5] else 1)
    print(f"{len(hits)} candidate lines in {len(per)} files (score = weight, x2 inside a loop)")
    for f, s in sorted(per.items(), key=lambda x: -x[1])[:15]:
        print(f"  {s:5d}  {os.path.relpath(f)}")
    print()
    hits.sort(key=lambda h: (-(h[1] * (2 if h[5] else 1)), h[0], h[2]))
    for f, w, i, label, text, inloop in hits[:n]:
        print(f"{os.path.relpath(f)}:{i}  [{label}{', loop' if inloop else ''}]  {text}")
    if len(hits) > n:
        print(f"... {len(hits) - n} more (--n)")

def rss_kb(pid):
    with open(f"/proc/{pid}/status") as fh:
        for l in fh:
            if l.startswith("VmRSS:"):
                return int(l.split()[1])
    return None

def cmd_rss(args):
    if not args:
        print(__doc__); return
    pid, every, total = args[0], 1.0, 60.0
    it = iter(args[1:])
    for a in it:
        if a == "--every": every = float(next(it))
        elif a == "--for": total = float(next(it))
    s = []
    t0 = time.time()
    while time.time() - t0 < total:
        try:
            s.append(rss_kb(pid) / 1024)
        except (OSError, TypeError):
            print("process gone"); break
        time.sleep(every)
    if len(s) < 3:
        print("too few samples"); return
    drops = sum(1 for a, b in zip(s, s[1:]) if b < a - 2)
    third = max(1, len(s) // 3)
    first, last = sum(s[:third]) / third, sum(s[-third:]) / third
    lows_first, lows_last = min(s[:third]), min(s[-third:])
    print(f"{len(s)} samples over {total:.0f}s: min {min(s):.0f} MB, max {max(s):.0f} MB, drops {drops}")
    print(f"mean first third {first:.0f} MB, last third {last:.0f} MB; floor {lows_first:.0f} -> {lows_last:.0f} MB")
    if drops >= 2 and lows_last - lows_first < 5:
        print("reading: CHURN (sawtooth, floor flat)")
    elif lows_last - lows_first >= 5:
        print("reading: floor rising -> LEAK suspect (confirm with kept heap after a full GC)")
    else:
        print("reading: flat, no sawtooth -> little churn at this RSS resolution")

if __name__ == "__main__":
    a = sys.argv[1:]
    if not a: print(__doc__)
    elif a[0] == "scan": cmd_scan(a[1:])
    elif a[0] == "rss": cmd_rss(a[1:])
    else: print(__doc__)
