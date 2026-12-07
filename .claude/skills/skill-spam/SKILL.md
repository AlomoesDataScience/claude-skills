---
name: skill-spam
description: "Mass-produce skills to cover gaps fast: gap list, route check against existing skills, workers draft into .claude/skill-drafts, skill-sanity gate, install, routing tests, index, export; best practices go to memory when triggered. Use when the user asks for many skills at once."
keywords: "skill spam, spam skills, many skills, mass produce skills, bulk skills, skill batch, cover everything, fill out best practices, obvious best practices, skill gaps, gap list, skill drafts, skill-drafts, drafting worker, skillspam, install drafts, best practice memory, triggered"
---

# Skill spam - many skills, fast, without junk

**Origin (the user 2026-12-07):** "start spamming out skills to cover everything. I want a skill spam skill, and and check skill skill to
check if a skill passes a sanity check. Sanity check skill too. We can fill out obvious best practices, and keep throw them in memory
when it's triggered." First batch: worker skillspam1 (opus), drafts in `.claude/skill-drafts/skillspam1/`.

## The method
1. **Gap list** (me or a drafting worker): `skills.py wanted`, BACKLOG.md, rules that live only in memory, the practices docs
   (AI Use Best Practices), hint misses from the adherence audit (skilluse.py), and jobs we did twice this week with no skill.
2. **Route check every candidate:** `skills.py route "<task in plain words>"`; covered by an existing skill -> extend that skill
   (a section or keywords), don't add a new one. Record the drop and why.
3. **Draft in a staging folder,** never straight into `.claude/skills/`: a worker writes `.claude/skill-drafts/<batch>/<name>/SKILL.md`
   + `ROUTING.json` (one test case per draft) + `README.md` (table: name, gist, why, nearest existing skill). Brief: write-skill
   format, our real paths and tools, house rules, Origin quotes only verbatim with the file named, never invented. 8-12 drafts per
   worker is about one 150k-token run.
4. **Gate each draft:** skill-sanity (`skillsanity.py <draft dir>`, then the by-hand read). Expect some to fail; a failure pattern
   goes back into the next brief.
5. **Install the passing ones:** copy the folder (never move the draft: the batch stays as the record), `skills.py check`,
   `skills.py index`, add the routing cases to `skills-manager/tests/routing.json`, `routetest.py` must stay 100%.
6. **Link both ways:** add each new skill to the Related skills of the 1-3 skills that should lead to it.
7. **Export** under the skill-portability gate, then tell the user: names + one line each, and what was dropped.
8. **Best practices to memory when triggered:** a best practice is written into a skill once; when a situation actually triggers it
   (it was needed, used, or missed), add or update a one-line memory pointer to that skill, so it loads next time. Memory stays at
   40 lines (memory-merge): pointers, not content.
9. **Evaluate the batch** after a week of use: skilluse.py for the new names (hinted, loaded, followed); a skill never hinted or used
   gets merged into its neighbour or retired (skill-evaluation).

## Fails when
- Volume beats need: skills nobody triggers add listing cost every turn (descriptions are re-sent). Step 9 is the brake.
- Drafts written from general knowledge, not our practice, give generic advice that conflicts with house rules: the by-hand read
  must check them against our rules.

## Related skills
skill-sanity (the gate), write-skill (format), skills-manager (route, check, index, export), skill-evaluation (judged from use),
skill-portability (export rules), worker-management (running the drafting worker), archive-curator (the periodic memory merge)
