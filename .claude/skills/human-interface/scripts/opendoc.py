"""opendoc.py - open documents for the user to read, and log each open (to learn how many at once is too many).

Usage: python3 -I opendoc.py PATH [PATH ...]      opens each file with the desktop's default app (gio open / xdg-open)
       python3 -I opendoc.py --log                 shows the log: when, how many per call, which files
Rule (the user 2026-12-06): use it when a reply asks the user to read something; he can take several documents; the log is the test of
how many is too many. Never for files he didn't need to read. No arguments = this help.
"""
import sys, os, subprocess, datetime, json, shutil

LOG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "state", "opendoc-log.jsonl")

def main():
    a = sys.argv[1:]
    if not a: print(__doc__); return
    if a[0] == "--log":
        if os.path.exists(LOG):
            for l in open(LOG): print(l.rstrip())
        return
    paths = [os.path.abspath(p) for p in a]
    missing = [p for p in paths if not os.path.exists(p)]
    if missing: sys.exit("not found: " + ", ".join(missing))
    opener = ["gio", "open"] if shutil.which("gio") else ["xdg-open"]
    for p in paths:
        subprocess.Popen(opener + [p], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)
    os.makedirs(os.path.dirname(LOG), exist_ok=True)
    with open(LOG, "a") as f:
        f.write(json.dumps({"at": datetime.datetime.now().strftime("%Y-%m-%d %H:%M"), "n": len(paths), "files": paths}) + "\n")
    print(f"opened {len(paths)}: " + "; ".join(os.path.basename(p) for p in paths))

if __name__ == "__main__": main()
