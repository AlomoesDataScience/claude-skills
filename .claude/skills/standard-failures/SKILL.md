---
name: standard-failures
description: "When a standard breaks (a skill, rule, template, tool or check fails, is skipped or is wrong): contain the damage, fix the instance, fix the standard at its cause, verify, improve the set. Use when a standard or tool fails."
keywords: "standard failure, standard broke, rule failed, rule not followed, skill failed, template broken, tool broken, gate failed, check missed, process failure, nonconformity, containment, minimize damage, damage control, root cause, corrective action, improve standards, standard wrong, standard outdated, conflicting rules, poka-yoke"
---

# Standard failures - when our own rules, skills or tools break

**Origin (the user 2026-12-07):** "It's also likely this stuff will break, so a set of standards on how to manage standard failures is a good
idea." / "with obvious goals to minimize damage, fix them, and improve the ones we have."
A standard = anything we rely on to get it right: a skill, a memory rule, a process card, a template, a script or gate (dbuild.sh,
mergeflow, export.py, skillsanity), a check (guard hash, routing test).

## 1. Contain first (minimise damage)
1. **Stop the spread:** halt what depends on the broken standard (pause merges if the gate is broken; stop workers using a bad brief:
   SendMessage the fix; don't push or release).
2. **Find what it already touched:** since when was it broken, and what passed through it (commits, merges, exports, worker runs)?
   Example: NC-12's flock line affected both app1 publishes and aot1's builds; NC-11's push went to a public repo.
3. **Undo what can be undone, safely:** revert by commenting ("as it was"), never delete; restore from Trash or git; a public leak gets
   rotated or fixed forward first, then the user decides any history rewrite (irreversible).
4. **Tell the user plainly if it reached him or the outside** (a release, a push, his review queue), with what's already done.

## 2. Fix the instance
- Repair the case at hand with the normal method (solve-once: read, hypothesis, test). Re-run the thing the standard guards.

## 3. Fix the standard (the cause, not the case)
Classify the failure (skill-debugging's classes, widened to all standards):
| Class | Meaning | Fix goes to |
|---|---|---|
| Unknown | the standard exists but wasn't triggered or found | routing, keywords, hook hints, the memory pointer |
| Skipped | known, not followed (time pressure, chained commands) | make it automatic: a script step, a gate that blocks, a brief line |
| Wrong | followed, but it gives the wrong result | rewrite the rule; old text kept "as it was" with the date |
| Stale | right once; conditions changed (new branch, new tool, new machine) | update, and list what else assumed the old condition |
| Conflict | two standards say different things | one master, the other becomes a pointer (redundant-docs) |
| Broken tool | the script or check itself is buggy | fix the tool, add a self-test or a known-answer run |
| Missing | nothing covered it | a new rule in the right skill; a new skill only if none fits (skill-spam route check) |
Then: record it (ledger NC-<n>: what, cause, fix, verified), and a case line in repeat-bugs if the class repeats.

## 4. Verify
- Show the fixed standard catching the original failure (re-run the gate on the bad input, re-run the script, a routing case).
- A third case of the same class = the fix isn't working: escalate it from a written rule to an automatic check (poka-yoke).

## 5. Improve the set
- Weekly (continuous-improvement): NCs by class; the top class gets a board job.
- After each fix, re-check old fixes the change might undo (continuous-improvement's "conditions changed").
- Keep standards few and strong: merge overlapping rules; retire unused ones (skill-evaluation). A standard nobody can follow in
  practice is wrong, not the people.

## Worked cases (2026-12-07)
- NC-10, NC-12 (lock leaks): broken tool -> dbuild fix, DBUILD_VERB, "never write flock" in the footer; third case would mean a self-test.
- NC-11 (export warning ignored): skipped -> the export gate rule (run alone, read, then commit).
- NC-13 (script edit not re-run): skipped -> coding-standards python rule 9.
- git-hygiene draft's branch 4.X: stale -> live check named in the rule; memory line updated.

## Fails when
- The failure isn't noticed: only the checks, the reviewers and the user catch it (doc reviewers by default help).
- Every fix becomes a new rule: the set bloats. Prefer fixing an existing rule or making it automatic.

## Related skills
continuous-improvement (NCs, PDCA, scheduled reviews), skill-debugging (skill misses), repeat-bugs (classes and checks),
redundant-docs (conflicts), skill-evaluation (retire unused), failure clauses memory, critique, lean (poka-yoke, andon)
