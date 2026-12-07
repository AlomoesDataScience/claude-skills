"""skilluse.py - measure how skills are actually used in Claude Code session transcripts.

Usage:
  skilluse.py SESSION.jsonl [--since ISO] [--window N] [--top 25]
  skilluse.py latest [--since ISO] ...           # the newest transcript of this workspace
For every check-skills hook hint ("Likely matches: a, b [folder], ...") it asks: was that skill already loaded since the last
compaction, or loaded within the next N assistant tool calls (default 6)? A load = a Skill tool call, or a Read/cat of
.../skills/<name>/SKILL.md. A compaction (summary / compact boundary) clears the loaded set (check-skills: "after a compaction
they count as not loaded").
Prints: hints, honoured (already loaded or loaded in the window), ignored, the honour rate, per-skill rows, loads with no hint,
and the hint matcher's noise (hints for skills of another folder than the session's work: likely irrelevant).
The rate is a LOWER bound of adherence: a hint can be wrong (the matcher is keyword-based); read the per-skill rows.
"""
import json, sys, os, re, glob, collections

# PROJ = <personal path>   ... as it was (2026-12-06; replaced so the script works in any workspace)
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), *[".."] * 4))   # folder holding .claude/
PROJ = os.path.join(os.path.expanduser("~/.claude/projects"), re.sub(r"[^A-Za-z0-9]", "-", ROOT))   # Claude Code's transcript folder

def events(path, since):
    for line in open(path, errors="replace"):
        try: d = json.loads(line)
        except Exception: continue
        ts = d.get("timestamp", "")
        # if since and ts and ts < since: continue   ... as it was (2026-12-06 audit: dropping earlier events also dropped
        # skills loaded before --since but still in context, so the rate read 1 %)
        d["_before"] = bool(since and ts and ts < since)
        yield d

def hint_names(text):
    m = re.search(r"Likely matches: (.*?)\.(?:\s|$)", text)
    if not m: return []
    out = []
    for part in m.group(1).split(", "):
        name = part.split(" [")[0].strip()
        folder = part.split(" [")[1].rstrip("]") if " [" in part else ""
        if name: out.append((name, folder))
    return out

def loads_in(d):
    msg = d.get("message") or {}
    out = []
    for c in msg.get("content", []) if isinstance(msg.get("content"), list) else []:
        if c.get("type") != "tool_use": continue
        inp = c.get("input") or {}
        if c.get("name") == "Skill" and inp.get("skill"): out.append(inp["skill"].split(":")[-1])
        s = json.dumps(inp)
        # for m in re.finditer(r"skills/([a-z0-9-]+)/SKILL\.md", s): out.append(m.group(1))   ... as it was
        for m in re.finditer(r"([a-z0-9-]+)/SKILL\.md", s): out.append(m.group(1))   # 2026-12-06 audit: relative paths and writes count (the text is in context)
    return out

def main():
    a = sys.argv[1:]
    if not a: print(__doc__); return
    path = a[0]
    if path == "latest": path = max(glob.glob(os.path.join(PROJ, "*.jsonl")), key=os.path.getmtime)
    since = a[a.index("--since") + 1] if "--since" in a else None
    win = int(a[a.index("--window") + 1]) if "--window" in a else 6
    top = int(a[a.index("--top") + 1]) if "--top" in a else 25
    loaded = set(); pending = []  # (name, folder, calls_left)
    hints = honoured = 0; per = collections.defaultdict(lambda: [0, 0]); nohint = collections.Counter(); noise = collections.Counter()
    hinted_recent = set()
    for d in events(path, since):
        t = d.get("type")
        if t == "system" and d.get("subtype") == "compact_boundary": loaded.clear()
        if t == "user":
            c = d.get("message", {}).get("content")
            txt = c if isinstance(c, str) else ""
            if "This session is being continued from a previous conversation" in txt: loaded.clear()
        if t == "attachment":
            att = d.get("attachment") or {}
            if att.get("type") == "hook_additional_context":
                text = " ".join(att.get("content") or [])
                for name, folder in ([] if d.get("_before") else hint_names(text)):
                    hints += 1; per[name][0] += 1; hinted_recent.add(name)
                    if folder: noise[folder] += 1
                    if name in loaded: honoured += 1; per[name][1] += 1
                    else: pending.append([name, win])
        if t == "assistant":
            ls = loads_in(d)
            msg = d.get("message") or {}
            calls = sum(1 for c in (msg.get("content") or []) if isinstance(c, dict) and c.get("type") == "tool_use")
            for n in ls:
                if n not in hinted_recent: nohint[n] += 1
                loaded.add(n)
            keep = []
            for p in pending:
                if p[0] in loaded: honoured += 1; per[p[0]][1] += 1; continue
                p[1] -= calls
                if p[1] > 0: keep.append(p)
            pending = keep
    rate = (100 * honoured // hints) if hints else 0
    print(f"{os.path.basename(path)}: {hints} hints, {honoured} honoured, {hints - honoured} ignored: honour rate {rate} %")
    print("per skill (hinted, honoured), most hinted first:")
    for n, (h, o) in sorted(per.items(), key=lambda x: -x[1][0])[:top]: print(f"  {n:28s} {h:5d} {o:5d}  {100*o//h:3d} %")
    if nohint: print("loaded with no hint: " + ", ".join(f"{k} {v}" for k, v in nohint.most_common(12)))
    if noise: print("hints for folder skills (often another project's, likely noise): " + ", ".join(f"{k} {v}" for k, v in noise.most_common(8)))

if __name__ == "__main__": main()
