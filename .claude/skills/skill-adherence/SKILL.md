---
name: skill-adherence
description: "Hold myself to the skills on a schedule: the hook requests an audit every 15 real prompts (skilluse.py); each relevant miss gets a why and fix; the user gets the rate. Use when the audit is due or the user asks."
keywords: "skill adherence, following skills, am I following my skills, holding to skills, scheduled audit, timer, every 15 prompts, adherence rate, honour rate, skilluse, hook, self check, discipline, skills ignored"
---

# Skill adherence - the scheduled check that I follow the skills

**Origin (the user 2026-12-06, rule):** "You also have an issue with holding yourself to skills, and that's a major concern I have. I
believe the process pipeline necessarilly has to be me saying hey are you following your skills every once in a while. If you don't
actively document stuff, and properly use skills like the skill building skill on a scheduled timer every so often efficiently it
breaks. Theoretically you can build that."

## The timer (built 2026-12-06)
check-skills' hook (checkskills.py `adherence_due`) counts real prompts (notifications don't count) in
`.claude/state/adherence.json`; every 15th it appends "SKILL ADHERENCE AUDIT DUE" with the skilluse command since the last audit.

## The audit (keep it to a few calls)
1. Run `python3 -I .claude/skills/skill-evaluation/scripts/skilluse.py latest --since <last>` (the hook gives the time).
2. Read only the rows of skills relevant to the work done (hint noise from other projects is a matcher bug, not a miss: log it
   once under skill-debugging).
3. For each relevant miss: one line: skill, class (skill-debugging 1-6), why, fix (applied now if small, else a ledger item).
4. Check the session's own records: The user's words captured in the doc (doc-capture), ledger updated for what was built, waits
   started this session ended (never a loop left running: worker-merge LOG 2026-12-06).
5. Tell the user one line: "Skill audit: N relevant hints, M honoured, misses: ..., fixed: ...".

## Also run it
At the end of any task with more than ~10 tool calls; when the user asks "are you following your skills"; after a compaction
(compaction-review step 2 is the same check).

## Fails when
- The honour rate is gamed by loading skills without following them: check 3 of skill-evaluation on one real use per audit.

## Related skills
skill-evaluation, skill-debugging, check-skills, continuous-improvement, compaction-review, doc-capture, work-ledger.
