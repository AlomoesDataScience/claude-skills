---
name: skill-sanity
description: "Sanity-check one skill before installing or after changing it: skillsanity.py for format, body, related links, paths, scripts, portability, overlap and routing, then a by-hand read of claims and quotes. Use when a skill is drafted, imported or edited."
keywords: "check skill, skill check, sanity check a skill, skill passes, validate skill, review skill, skill draft, skill-drafts, install skill, skill quality, skill lint, skillsanity, overlap, duplicate skill, broken path, related skills exist, origin quote check"
---

# Skill sanity - does this skill pass before it goes in?

**Origin (the user 2026-12-07):** "I want a skill spam skill, and and check skill skill to check if a skill passes a sanity check."
skills.py check covers format across all skills; skill-evaluation judges use over time from transcripts. This is the gate for ONE
skill, now: fast, mechanical first, then a short read.

## The method
1. **Run the script:** `python3 -I .claude/skills/skill-sanity/scripts/skillsanity.py <skill folder> [...]` (drafts work from
   `.claude/skill-drafts/<batch>/<name>`). Exit 1 = a FAIL.
2. **FAIL = fix before install:** frontmatter (exact keys, name = folder, description <= 40 words with "Use when"), missing Origin /
   method / Fails when / Related skills, a script that does not compile or has no docstring.
3. **WARN = judge:** `overlap` > 0.45 -> read the named skill: extend it instead, or sharpen both descriptions. `related` names a
   skill that doesn't exist -> fix the name. `paths` missing -> fix or mark as a future file. `portable` -> skill-portability rules.
   `route` not top 5 -> add keywords (or a routes.md row) and a routing test case.
4. **Read by hand (2-3 minutes):** every quote in the Origin is the user's verbatim words (grep the transcript:
   `compaction-review/scripts/userwords.py SESSION --since HH:MM`, or the doc it cites); never an invented quote. Each method step is
   something I can actually do with our tools. The rules don't contradict another skill (grep 2-3 key words across skills).
   House rules hold: never delete code, gio trash, commit only on his go, no floats in sim code.
5. **After install:** `skills.py check`, `skills.py index`, a routing case in `skills-manager/tests/routing.json`, `routetest.py`.
6. **Record:** a draft that failed and why goes in the batch README (skill-spam), so the drafting brief improves.

## Fails when
- The checks pass but the skill is useless (nobody needs it): that shows only in use (skill-evaluation, skilluse.py).
- Overlap by shared words misses two skills that mean the same thing in different words: read the top 3 overlaps anyway.

## Related skills
write-skill (the format), skills-manager (check, index, route), skill-evaluation (judged from use), skill-debugging (a skill that
misfires), skill-spam (many drafts at once), skill-portability (paths, names, contact info), sanity-check (the general method)
