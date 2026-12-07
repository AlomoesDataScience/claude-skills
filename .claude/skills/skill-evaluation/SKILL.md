---
name: skill-evaluation
description: "Evaluate whether a skill does what it was made for: triggers right, gets loaded, gets followed, produces the intended result; measured from transcripts (skilluse.py) and scenario tests. Use when a skill was just made or changed, and in adherence audits."
keywords: "skill evaluation, evaluate skills, does the skill work, skill test, skill quality, skilluse.py, honour rate, hinted not loaded, loaded not followed, trigger test, routing test, scenario test, skill audit, 100 percent used as designed, skill gaps, skill effectiveness"
---

# Skill evaluation - does this skill do what I made it for?

**Origin (the user 2026-12-06, rule):** "we literally need to evaluate our skills, and say wow, I just made this skill, does it work to
what I want it to do? Skills evaluation skill." And: "If a skill is not 100% used as designed 100% of the time, it needs evaluation
on why, and a probe on solutions." The bar: legendary quality, out yesterday.

## The four checks (a skill passes only all four)
1. **Triggers:** the tasks it is for route to it, and tasks it is not for don't. Write 3 positive and 2 negative task phrasings;
   run `checkskills.py "TASK"` and `skills.py route "TASK"` for each; add them to skills-manager/tests/routetest.py.
2. **Loaded:** when hinted on a relevant task, it was loaded. Measure: `scripts/skilluse.py latest [--since ISO]` (hinted vs
   honoured per skill; a lower bound, since hints can be noise). Read the relevant rows, not the total.
3. **Followed:** once loaded, its steps were done in order. Check one real use against the method: each numbered step, done /
   skipped / done differently, with the transcript point. A skipped step is a finding.
4. **Works:** following it gave the intended result. State the result the skill exists to produce (its Origin), and check one real
   use produced it (a merge with no resurrected lines; a doc with no stale status; a number with a source).

## When it is not 100 %
Every miss goes to skill-debugging (classify why), then solutions-probe (candidate fixes, cheapest test first). Record the miss and
the fix in the work ledger (kind=finding, id SKILL-<name>-<n>).

## Right after writing a skill
Run checks 1 and 4 at once (4 as a thought experiment on a concrete task: thought-experiment), then 2 and 3 at the next real use.
A new skill is "proposed" until it has passed all four once.

## Fails when
- The transcript doesn't show the work (a step done in my head): check 3 can't see it; require the step to leave a trace.
- The hint matcher is noisy: check 2's rate understates adherence; fix the matcher too (skill-debugging class 1).

## Related skills
skill-debugging, solutions-probe, thought-experiment, skill-adherence, write-skill, skills-manager, check-skills, work-ledger,
tradeoff-analysis., skill-sanity (the gate for one skill), skill-spam
