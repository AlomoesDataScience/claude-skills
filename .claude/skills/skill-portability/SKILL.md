---
name: skill-portability
description: "Rules for sharing skills: portable paths, the owner written as 'the user', contact info never exported, author credit only in README and ORIGINS, export gate before any push. Use when writing a skill script or exporting skills."
keywords: "portability, portable, anonymise, anonymize, anonymisation, export skills, share skills, claude-skills repo, the user, username, home path, hard-coded path, contact info, email, author credit, origins, ORIGINS.md, README author, personal details, export.py, PERSONAL DETAILS LEFT, push skills"
---

# Skill portability - skills that work for anyone, credit that stays with the author

**Origin (the user 2026-12-07, rules; master copy of these rules):**
- "I don't exactly care if it includes my username, but it's a problem for people who have their own username and the skill is
  pointing to my username, so we should pull it if it's referring to me as user."
- "you can also drop the reqs to keep me anonymous as much, and sign me as author."
- "Just keep in mind, that my contact info should be kept out of the skills information, and my name should be left out as a
  reference to user. You can write a doc explaining the context of all these decisions as from me developing them, and explain
  the process."
- "you gotta document the portability and rules on anonymousation down, ideally in memory or as a skill."

## Why
Whoever runs a shared skill is its user. "Ask <owner>" or `/home/<owner>/...` points a stranger at someone else's machine and person:
the skill breaks or misleads. The author still deserves credit, in one place made for it. Contact details invite spam and are
never needed by a skill.

## The rules
1. **Paths:** no `/home/<user>`, no `~/.claude/projects/-home-<user>-...`, no `~/Desktop/AI Development` in skill scripts or text.
   Derive from the script's place (`os.path.dirname(os.path.abspath(__file__))`, walk up to `.claude`), `$HOME`, or the workspace
   root found at run time (the memory folder name = the workspace path with every non-alphanumeric character as `-`).
   Old hits: job J-PORT1. (Copy: write-skill section 5.)
2. **The owner as user:** in the private workspace, skills quote the user by name (the Origin lines are his words). The export replaces
   his name with "the user" (`export.py`, `ANONYMISE = True`, name from `.claude/private/export-name.txt`). Write skills so the
   replacement reads well: "the user's rule" -> "the user's rule".
3. **Contact info:** never in any skill, private or shared: no email, phone, account handles. The export blocks any personal-mail
   address and the account name everywhere, including the author files.
4. **Author credit:** only in the export repo's hand-kept `README.md` and `ORIGINS.md` (`AUTHOR_FILES` in export.py; the only files
   allowed to name him). ORIGINS.md explains the decisions as his, and the process; master copy:
   `Projects/Other Projects/AI Use Best Practices/skills-export-ORIGINS.md`.
5. **Export gate (NC-11):** run `export.py` in its own call; read the output; "PERSONAL DETAILS LEFT" = fix the source and re-export.
   Then `git grep -nE "/home/[a-z]+|-home-|Desktop/AI Development"` in the repo: nothing new. Only then commit and push (main).
   Never chain export, commit and push.
6. **Private content stays home:** held-back skills and files (export.json: his designs, live-game plans) are not an anonymity
   question; they stay out unless he says.

## Fails when
- A name or path is built at run time from pieces the checks can't see (read new scripts, don't trust the grep alone).
- A quote's meaning depends on who said it ("my game"): after the replacement it can read oddly; reword in the source.

## Related skills
write-skill (script rules: section 5 portable paths), skills-manager (export.py, the export gate), license-check (what a shared
repo must carry), redundant-docs (these rules are copied in write-skill, skills-manager and memory; this skill is the master)
