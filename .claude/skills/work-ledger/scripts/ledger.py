"""ledger.py - one machine-checked record of what we built, found, broke and predicted.

Usage (LEDGER = path to a .jsonl file, one record per line; ROOT = the code root evidence paths are relative to):
  ledger.py add LEDGER id=ID kind=bug|feature|finding|gap|question|prediction title="..." [key=value ...]
  ledger.py set LEDGER ID key=value [key=value ...]        # updates a record; the old value is kept in its "history"
  ledger.py verify LEDGER ROOT [--toggles FILE]           # checks every evidence pointer and toggle claim against the code
  ledger.py render LEDGER OUT.md                          # writes the readable view, grouped by state then kind
  ledger.py calib LEDGER                                  # prediction calibration: hit / miss / direction
  ledger.py board LEDGER [--limits doing=4,review=3]     # kanban view of kind=job records by column (backlog, ready, doing, review, done), WIP limits flagged
Values: key=value strings; key:=JSON for lists, numbers, objects (evidence:='["Sim/Fire.cs:1028:PenFromDirect"]').
Evidence pointer = "path:line:needle": verify passes when the needle is found within +-15 lines of line (code moves a little);
it reports MOVED (found elsewhere in the file, with the new line), STALE (not in the file) or MISSING FILE.
Toggle claim = toggle=TAC_X and default=on|off: verify reads the line holding "TAC_X") in --toggles (e.g. Bench/Program.cs):
'!= "0"' reads as on, '== "1"' as off; a mismatch is reported.
Nothing is ever deleted: set keeps every old value with its date in the record's history.
"""
import json, sys, os, datetime

def load(p):
    if not os.path.exists(p): return []
    return [json.loads(l) for l in open(p) if l.strip()]

def save(p, recs):
    with open(p, "w") as f:
        for r in recs: f.write(json.dumps(r, ensure_ascii=False) + "\n")

def kv(args):
    out = {}
    for a in args:
        if ":=" in a: k, v = a.split(":=", 1); out[k] = json.loads(v)
        elif "=" in a: k, v = a.split("=", 1); out[k] = v
        else: sys.exit(f"bad argument {a!r}: use key=value or key:=JSON")
    return out

def today(): return datetime.datetime.now().strftime("%Y-%m-%d %H:%M")

def add(p, args):
    recs = load(p); r = kv(args)
    if "id" not in r or "kind" not in r or "title" not in r: sys.exit("add needs id=, kind=, title=")
    if any(x["id"] == r["id"] for x in recs): sys.exit(f"id {r['id']} exists: use set")
    r.setdefault("state", "open"); r["opened"] = r["updated"] = today(); r["history"] = []
    recs.append(r); save(p, recs); print("added", r["id"])

def setv(p, rid, args):
    recs = load(p); hit = [r for r in recs if r["id"] == rid]
    if not hit: sys.exit(f"no record {rid}")
    r = hit[0]; new = kv(args)
    for k, v in new.items():
        if k in r and r[k] != v: r["history"].append({"at": today(), "key": k, "was": r[k]})
        r[k] = v
    r["updated"] = today(); save(p, recs); print("set", rid, ", ".join(new))

def find_near(lines, line, needle, span=15):
    lo, hi = max(0, line - 1 - span), min(len(lines), line + span)
    for i in range(lo, hi):
        if needle in lines[i]: return i + 1, True
    for i, l in enumerate(lines):
        if needle in l: return i + 1, False
    return None, False

def verify(p, root, toggles):
    recs = load(p); bad = 0; tog = open(os.path.join(root, toggles)).read().split("\n") if toggles else []
    for r in recs:
        for ev in r.get("evidence", []):
            parts = ev.split(":", 2)
            if len(parts) < 3: print(f"{r['id']}: BAD POINTER {ev}"); bad += 1; continue
            path, ln, needle = parts[0], int(parts[1]), parts[2]
            fp = os.path.join(root, path)
            if not os.path.exists(fp): print(f"{r['id']}: MISSING FILE {path}"); bad += 1; continue
            at, near = find_near(open(fp, errors="replace").read().split("\n"), ln, needle)
            if at is None: print(f"{r['id']}: STALE {ev} (needle gone)"); bad += 1
            elif not near: print(f"{r['id']}: MOVED {ev} -> line {at}"); bad += 1
        t, d = r.get("toggle"), r.get("default")
        if t and d and tog:
            live = [l for l in tog if f'"{t}")' in l and not l.lstrip().startswith("//")]
            got = "on" if any('!= "0"' in l for l in live) else "off" if any('== "1"' in l for l in live) else "?"
            if got != d: print(f"{r['id']}: TOGGLE {t} default is {got}, record says {d}"); bad += 1
    print(f"{len(recs)} records, {bad} problems"); return bad

def render(p, out):
    recs = load(p); order = ["open", "built", "merged", "verified", "closed", "wontfix"]
    lines = [f"# Ledger view (generated {today()} from {os.path.basename(p)}; edit the ledger, never this file)", ""]
    for st in order + sorted({r['state'] for r in recs} - set(order)):
        group = [r for r in recs if r["state"] == st]
        if not group: continue
        lines += [f"## {st} ({len(group)})", "", "| id | kind | title | evidence | toggle | updated |", "|---|---|---|---|---|---|"]
        for r in sorted(group, key=lambda r: (r["kind"], r["id"])):
            ev = "<br>".join(r.get("evidence", []))
            tg = f"{r.get('toggle','')} {r.get('default','')}".strip()
            lines.append(f"| {r['id']} | {r['kind']} | {r['title']} | {ev} | {tg} | {r['updated']} |")
        lines.append("")
    open(out, "w").write("\n".join(lines)); print("wrote", out)

def calib(p):
    pr = [r for r in load(p) if r["kind"] == "prediction" and "verdict" in r]
    if not pr: print("no predictions with a verdict"); return
    from collections import Counter
    c = Counter(r["verdict"] for r in pr); d = Counter(r.get("miss", "") for r in pr if r["verdict"] == "miss")
    print(f"{len(pr)} predictions: " + ", ".join(f"{k} {v}" for k, v in c.items()))
    if d: print("misses by direction: " + ", ".join(f"{k or 'unstated'} {v}" for k, v in d.items()))

def board(p, limits):
    """Kanban (2026-12-06 kaizen blitz): jobs are records with kind=job and column=backlog|ready|doing|review|done, owner=..."""
    cols = ["backlog", "ready", "doing", "review", "done"]
    jobs = [r for r in load(p) if r["kind"] == "job"]
    for c in cols:
        g = [r for r in jobs if r.get("column", "backlog") == c]
        lim = limits.get(c)
        flag = f"  OVER WIP LIMIT {lim}" if lim is not None and len(g) > lim else (f"  (limit {lim})" if lim is not None else "")
        print(f"{c.upper()} {len(g)}{flag}")
        for r in g: print(f"  {r['id']:10s} {r.get('owner','?'):8s} {r['title']}")


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) < 2: print(__doc__); sys.exit(0)
    cmd = a[0]
    if cmd == "add": add(a[1], a[2:])
    elif cmd == "set": setv(a[1], a[2], a[3:])
    elif cmd == "verify":
        tg = a[a.index("--toggles") + 1] if "--toggles" in a else None
        sys.exit(1 if verify(a[1], a[2], tg) else 0)
    elif cmd == "render": render(a[1], a[2])
    elif cmd == "calib": calib(a[1])
    elif cmd == "board":
        lim = dict(x.split("=") for x in a[a.index("--limits") + 1].split(",")) if "--limits" in a else {"doing": "4", "review": "3"}
        board(a[1], {k: int(v) for k, v in lim.items()})
    else: print(__doc__)
