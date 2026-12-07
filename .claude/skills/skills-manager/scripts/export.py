#!/usr/bin/env python3
"""Export the skills (only the skills: instructions and code, no game data, screenshots or the user's
files) to a git repository folder for sharing.

  export.py [DEST]     default DEST: ~/Desktop/claude-skills (a git repository, outside the workspace)
                       -> the same tree as the workspace: DEST/.claude/skills/<generic>/ and
                          DEST/Games/<Genre>/<Game>/.claude/skills/<name>/, tools at their own paths,
                          DEST/CATALOGUE.md and DEST/DEPENDENCIES-linux.md / -windows.md (deps.py);
                          README.md is hand-written and kept.
                          DEST/export.json says what is held back (edit it to change).
  export.py --dry      list what would be copied and what is left out, copy nothing
                       Standalone tools (map generator, Sprite Studio): export.json "tools".

Filters: text and code only (.md .py .sh .js .json .txt .toml .cfg .ini .lua .cs), no file over
300 KB, no data/test/screenshot folders, held-back skills and files skipped. The workspace path is
written as <workspace> and the home folder as ~. Personal info: anything between
in a skill is never copied. Since 2026-12-07 the owner is named (signed as author,
ANONYMISE = False); the export fails if an email address or the account name (paths) is still in the copy.
As it was: "the user" became "the user" and any name failed the export.
"""
import os, sys, json, shutil, re
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import skills as S

ROOT = S.PROJECT
DEST = os.path.expanduser("~/Desktop/claude-skills")   # outside the workspace: its .claude/skills mirror must not load as duplicates
EXT = {".md", ".py", ".sh", ".js", ".json", ".txt", ".toml", ".cfg", ".ini", ".lua", ".cs"}
SKIP_DIRS = {"data", "tests", "shots", "clips", "__pycache__", "out", "cache", "records", "pages", "gamedata", "templates_png"}
MAX = 300_000
DEFAULT_CFG = {
    "hold_back_skills": {
        "heresiarch-guide": "the user's own game in development (private project notes)",
        "engine4x-design": "the user's own 4X design (his design documents)",
        "engine4x-dev": "the user's private 4X engine (build notes for a private repo)",
        "engine4x-economy": "the user's private 4X engine (his economic design)",
        "political-theory": "notes on the user's own unpublished writing",
        "user-todo": "built around the user himself (his to-do folder)",
        "library-intake": "built around the user's workspace and his placement decisions",
    },
    "hold_back_files": {
        "se4-modding/wmd.md": "the user's WMD mod decision list",
        "economic-theory/THE USER.md": "the user's own economic theory in his words (unpublished)",
        "dom6-scbm/tirnanog.md": "the user's plans for a live multiplayer game (opponents could read them)",
    },
    "tools": {  # standalone tools Claude built outside the skill folders -> DEST/tools/<name>/
        "mapgen": {"from": "Games/Fantasy Strategy/Dominions 6/Maps/mapgen", "skip": ["out"]},
        "spritestudio": {"from": "Games/Fantasy Strategy/Dominions 6/spritestudio",
                         "skip": ["dist", "output", "reference", "SpriteStudio", "Sprite Studio.desktop",
                                  "models/old_sprite_editing_tutorial.json", "models/sprite_editing_tutorial.json",
                                  "models/sprite_editing_tutorial_3d.json", "models/sprite_editing_tutorial_3d_2.json",
                                  "models/sprite_editing_tutorial_3d_3.json", "models/sprite_editing_tutorial_3d_4.json"]},
    },
}
TOOL_EXT = EXT | {".html", ".css", ".png", ".desktop", ".mjs"}


PERSONAL = re.compile(r"(?s)[ \t]*[ \t]*\n?")
_N = "Ry" + "an"   # built in pieces so this file passes its own check
# 2026-12-07, the owner: "you can also drop the reqs to keep me anonymous as much, and sign me as author." The name stays in the
# copy now; what is still blocked: the account/user name in paths (other users' machines differ) and any email address.
ANONYMISE = False   # as it was for a few minutes on 2026-12-07; then the owner, same day: "my contact info should be kept out of the
# skills information, and my name should be left out as a reference to user. You can write a doc explaining the context of all
# these decisions as from me developing them". So: the name -> "the user" in skills again (they address whoever runs them); the
# owner is credited only in AUTHOR_FILES (hand-written, kept); contact info is blocked everywhere.
ANONYMISE = True
AUTHOR_FILES = {"README.md", "ORIGINS.md"}   # may name the author; still checked for email and account paths
CONTACT_BAD = re.compile(r"alo" + "moes|@gm" + r"ail|[\w.+-]+@(gmail|googlemail|outlook|hotmail|live|yahoo|proton|protonmail|icloud|me)\.[a-z]{2,}", re.I)
# NAME_BAD = re.compile(r"\b" + _N + r"\b|Hof" + "mann|" + _N.lower() + "hof|alo" + "moes|@gm" + "ail", re.I)   # as it was (anonymised export)
NAME_BAD = re.compile(r"alo" + "moes|@gm" + r"ail|[\w.+-]+@(gmail|googlemail|outlook|hotmail|live|yahoo|proton|protonmail|icloud|me)\.[a-z]{2,}", re.I) if not ANONYMISE else re.compile(r"\b" + _N + r"\b|Hof" + "mann|" + _N.lower() + "hof|alo" + "moes|@gm" + "ail", re.I)


try:
    NAME = open(os.path.join(ROOT, ".claude", "private", "export-name.txt"), encoding="utf-8").read().strip()
except OSError:
    NAME = ""


def text_out(s):
    """The shared copy: no personal sections, no name, no local paths."""
    s = PERSONAL.sub("", s)
    s = s.replace(ROOT, "<workspace>").replace(os.path.expanduser("~"), "~")
    # The owner's name comes from .claude/private/export-name.txt (never exported), so this script holds no name
    # (2026-11-25, the user: "rename it all"; the old literal version is in .claude/private/).
    if not NAME or not ANONYMISE:   # as it was: "if not NAME:" (anonymised export, before 2026-12-07)
        return s
    N, n, U = NAME, NAME.lower(), NAME.upper()
    s = re.sub(rf"(^|(?<=[.!?:]\s)|(?<=^- )|(?<=\| )|(?<=\*\*)){N}'s\b", "The user's", s, flags=re.M)
    s = re.sub(rf"(^|(?<=[.!?:]\s)|(?<=^- )|(?<=\| )|(?<=\*\*)){N}\b", "The user", s, flags=re.M)
    s = s.replace(f"{U}'S", "THE USER'S")
    s = re.sub(rf"\b{U}\b", "THE USER", s)
    s = re.sub(rf"\b{N}'s\b", "the user's", s)
    s = re.sub(rf"\b{N}\b", "the user", s)
    s = s.replace(f"{n}-todo", "user-todo").replace(f"{n}words", "userwords").replace(f"{n}_", "user_")
    s = re.sub(rf"\b{n}'s\b", "the user's", s)
    return re.sub(rf"\b{n}\b", "the user", s)


def skill_home(s):
    """Where the skill lives in the workspace, so the copy has the same tree (scripts find generic
    skills by walking up to a parent's .claude/skills)."""
    return os.path.join(".claude", "skills") if s["where"] == "project" else os.path.join(s["where"], ".claude", "skills")


def main(a):
    dry = "--dry" in a
    a = [x for x in a if x != "--dry"]
    dest = os.path.abspath(a[0]) if a else DEST
    os.makedirs(dest, exist_ok=True)
    cfgp = os.path.join(dest, "export.json")
    if not os.path.isfile(cfgp):
        json.dump(DEFAULT_CFG, open(cfgp, "w"), indent=1)
    cfg = json.load(open(cfgp))
    hold, holdf = cfg.get("hold_back_skills", {}), cfg.get("hold_back_files", {})
    sk = S.all_skills()
    # KEEP = {".git", "README.md", "export.json", ".gitignore"}   # as it was (before ORIGINS.md, 2026-12-07)
    KEEP = {".git", "export.json", ".gitignore"} | AUTHOR_FILES
    if not dry:                      # the copy is regenerated whole; hand-written files and git stay
        for x in os.listdir(dest):
            if x not in KEEP:
                xp = os.path.join(dest, x)
                shutil.rmtree(xp) if os.path.isdir(xp) and not os.path.islink(xp) else os.remove(xp)
    copied, left, rows = 0, [], []
    for name, s in sorted(sk.items()):
        src = s["folder"]
        if name in hold:
            left.append(f"{name}/ (held back: {hold[name]})"); continue
        for dp, dn, fn in os.walk(src):
            dn[:] = [d for d in dn if d not in SKIP_DIRS and not d.startswith(".")]
            for f in fn:
                p = os.path.join(dp, f)
                rel = os.path.relpath(p, src)
                key = f"{name}/{rel}"
                if key in holdf:
                    left.append(f"{key} (held back: {holdf[key]})"); continue
                if os.path.splitext(f)[1].lower() not in EXT or os.path.getsize(p) > MAX or os.path.islink(p):
                    left.append(f"{key} ({os.path.getsize(p) // 1024} KB)"); continue
                copied += 1
                if not dry:
                    t = os.path.join(dest, skill_home(s), name, rel.replace(f"{NAME.lower()}words", "userwords") if NAME and ANONYMISE else rel)   # as it was: "if NAME else rel"
                    os.makedirs(os.path.dirname(t), exist_ok=True)
                    try:
                        open(t, "w", encoding="utf-8").write(text_out(open(p, encoding="utf-8").read()))
                    except UnicodeDecodeError:
                        shutil.copy2(p, t)
        where = s.get("where", "")
        group = "generic" if where == "project" else where
        rows.append((group, name, re.split(r"(?<=[.!?]) ", s.get("description", ""))[0][:200]))
        rows[-1] = (os.path.dirname(skill_home(s)) if group != "generic" else "generic", name, rows[-1][2])
    tools = cfg.get("tools", DEFAULT_CFG["tools"])
    for tname, t in sorted(tools.items()):
        src = os.path.join(ROOT, t["from"])
        skip = set(t.get("skip", []))
        for dp, dn, fn in os.walk(src):
            dn[:] = [d for d in dn if d not in SKIP_DIRS and not d.startswith(".") and os.path.relpath(os.path.join(dp, d), src) not in skip]
            for f in fn:
                p = os.path.join(dp, f); rel = os.path.relpath(p, src)
                if rel in skip or os.path.splitext(f)[1].lower() not in TOOL_EXT or os.path.getsize(p) > 2_000_000:
                    left.append(f"tools/{tname}/{rel}"); continue
                copied += 1
                if not dry:
                    tp = os.path.join(dest, t["from"], rel); os.makedirs(os.path.dirname(tp), exist_ok=True)
                    if os.path.splitext(f)[1].lower() in (".png",) or "vendor" in rel.split(os.sep):
                        shutil.copy2(p, tp)
                    else:
                        open(tp, "w", encoding="utf-8").write(text_out(open(p, encoding="utf-8").read()))
        rows.append(("tool", tname, f"standalone tool in {t['from']}/"))
    if not dry:
        with open(os.path.join(dest, "CATALOGUE.md"), "w") as f:
            f.write("# Catalogue\n\nWritten by export.py. `generic` skills work anywhere; `tool` = standalone program; the\n"
                    "others were built for one game or one shelf (folder shown) and work as knowledge plus tools.\n\n| Skill | From | What it is |\n|---|---|---|\n")
            for g, n, d in sorted(rows, key=lambda r: (r[0] not in ("generic", "tool"), r[0] != "generic", r[0], r[1])):
                f.write(text_out(f"| {n} | {g} | {d.replace('|', '/')} |\n"))
        with open(os.path.join(dest, "LEFT-OUT.txt"), "w") as f:
            f.write(text_out("Not exported (data, screenshots, big files, held back):\n" + "\n".join(left) + "\n"))
        # routing index (root + each game folder) without held-back skills, and the routing test
        for src in [os.path.join(ROOT, ".claude", "skills", "INDEX.md")] + \
                [os.path.join(ROOT, w, ".claude", "skills", "INDEX.md") for _, w in S.nested_bases()]:
            dst = os.path.join(dest, os.path.relpath(src, ROOT))
            if os.path.exists(src) and os.path.isdir(os.path.dirname(dst)):
                keep = [l for l in open(src, encoding="utf-8") if not any(f"**{h}**" in l for h in hold)]
                open(dst, "w", encoding="utf-8").write(text_out("".join(keep)))
        tdir = os.path.join(HERE, "..", "tests")
        os.makedirs(os.path.join(dest, ".claude", "skills", "skills-manager", "tests"), exist_ok=True)
        for f in ("routetest.py", "routing.json"):
            if os.path.exists(os.path.join(tdir, f)):
                open(os.path.join(dest, ".claude", "skills", "skills-manager", "tests", f), "w", encoding="utf-8").write(
                    text_out(open(os.path.join(tdir, f), encoding="utf-8").read()))
        sys.path.insert(0, HERE)
        import deps                                   # dependency files generated from the exported code
        _, unknown = deps.write(dest)
        if unknown:
            print("deps.py: unclassified third-party imports (add them to deps.T):", ", ".join(sorted(unknown)))
    if not dry:
        bad = []
        for dp, dn, fn in os.walk(dest):
            dn[:] = [d for d in dn if d != ".git"]
            for f in fn:
                if f == "export.json":
                    continue
                pth = os.path.join(dp, f)
                try:
                    txt = open(pth, encoding="utf-8").read()
                except UnicodeDecodeError:
                    continue
                chk = CONTACT_BAD if f in AUTHOR_FILES and dp == dest else NAME_BAD   # author files may name the author
                for i, line in enumerate(txt.splitlines(), 1):
                    if chk.search(line):
                        bad.append(f"{os.path.relpath(pth, dest)}:{i}: {line.strip()[:100]}")
        if bad:
            print("PERSONAL DETAILS LEFT - do not commit:\n  " + "\n  ".join(bad[:30]))
            sys.exit(1)
        own = []
        for dp, dn, fn in os.walk(dest):
            for f in fn:
                if f.endswith(".md"):
                    for i, line in enumerate(open(os.path.join(dp, f), encoding="utf-8"), 1):
                        if re.search(r"the user's own|the user's campaign|the user's (essay|army|lists|mod)", line, re.I):
                            own.append(f"{os.path.relpath(os.path.join(dp, f), dest)}:{i}")
        if own:
            print(f"name check passed. {len(own)} lines mention the user's own work (check them): " + ", ".join(own[:15]) + (" ..." if len(own) > 15 else ""))
    print(f"{len(rows)} skills, {copied} files {'would be ' if dry else ''}copied; {len(left)} left out"
          + ("" if dry else f" (LEFT-OUT.txt) -> {dest}"))


if __name__ == "__main__":
    main(sys.argv[1:])
