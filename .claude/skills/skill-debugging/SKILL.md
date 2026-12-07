---
name: skill-debugging
description: "Bug-fix a skill not used as designed: classify the miss (not triggered, not loaded, not followed, wrong result, stale, conflict), find the root cause in the skill or system, then probe solutions. Use when a skill evaluation shows a miss."
keywords: "skill problem evaluation, skill debugging, bug fix skills, skill bug, skill not used, not loaded, not followed, wrong result, stale skill, conflicting skills, routing failure, hint noise, matcher, root cause, skill failure classes"
---

# Skill debugging - why wasn't the skill used as designed?

**Origin (the user 2026-12-06, rule):** "Solutions probe skill, skill problem evaluation skill, where you are essentially looking to bug
fix skills." and "If a skill is not 100% used as designed 100% of the time, it needs evaluation on why, and a probe on solutions."

## Classify the miss (one class per miss; the evidence is a transcript point)
1. **Not triggered:** the task didn't route to it (description or keywords lack the task's words; the matcher scored another
   skill higher; the hook gave no hint at all). Evidence: `checkskills.py "TASK"` output.
2. **Triggered, not loaded:** hinted and ignored. Causes: I judged it known (after a compaction nothing is known), hint noise
   trained me to skip hints, the turn was a notification, haste. Evidence: skilluse.py row.
3. **Loaded, not followed:** steps skipped or reordered. Causes: the step is vague, too long to hold, conflicts with another
   skill or with the user's instruction, or costs more than it seems worth. Evidence: the step and the action taken instead.
4. **Followed, wrong result:** the method itself is wrong or incomplete for this case (a missing step, a wrong threshold).
5. **Stale:** the skill names a file, flag, number or tool that changed. Evidence: grep for it.
6. **Conflict:** two skills give opposite rules; the newer the user rule wins; fix both texts.

## Root cause, then fix
- Ask "why" until the cause is in something we can change (the skill text, the matcher, the hook, the workflow), not "I forgot".
  "I forgot" is a class-2 or class-3 symptom; the cause is what made forgetting easy.
- Hand the cause to solutions-probe for candidate fixes; apply the cheapest that would have prevented this miss; re-run the
  skill-evaluation check that failed.

## Worked findings (2026-12-06, skilluse.py on the 4X session)
- Honour rate 9 % over 4,530 hints. Class 1/2 noise: background-task notifications produced hints (fixed: the hook skips them);
  247 hints were duplicate skills from a stale worktree (fixed: the matcher skips worktrees); Dominions skills hinted during 4X
  work (matcher scores keywords without the session's project; open).
- Class 2 real: engine4x-dev / engine4x-tactical honoured ~30 %: after the compaction they were used from memory of the summary.

- Class 3 real, mine: I forbade workers `pgrep -f` and used it in my own wait loop; it matched itself and ran 4 h (worker-merge
  LOG 2026-12-06). A rule written for others but not applied to myself is a class-3 miss with no trigger.

## Fails when
- The miss leaves no trace (work done without tool calls): ask the user or re-run the task with the skill and compare.

## Related skills
skill-evaluation, solutions-probe, thought-experiment, skill-adherence, check-skills, skills-manager, solve-once.
