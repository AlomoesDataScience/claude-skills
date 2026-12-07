---
name: solutions-probe
description: "Probe solutions before fixing: for a problem with a known cause, list three or more fixes with mechanism, cost, risk, cheap test and Fails-when; rank by expected value; test the decisive one first. Use when choosing a fix."
keywords: "solutions probe, candidate fixes, options, alternatives, choose a fix, fix selection, expected value, cheapest test, decisive test, root cause fix, design options, trade-offs between fixes"
---

# Solutions probe - several fixes, one cheap decisive test

**Origin (the user 2026-12-06, rule):** "If a skill is not 100% used as designed 100% of the time, it needs evaluation on why, and a probe
on solutions. Solutions probe skill". It applies to any problem with a known cause, not only skills.

## The method
1. **State the problem and its cause in one line each** (from skill-debugging, solve-once or gap-audit). No cause, no probe.
2. **List at least three fixes that act on different levels:** the text or data (rewrite a step, a number), the tool (a script,
   a hook, a check that runs itself), the workflow (who does it when, a gate). Include "remove the thing" when it may be the
   problem.
3. **For each:** mechanism (why it prevents the cause), cost (time now, upkeep later, context per turn), risk (what it breaks),
   cheapest decisive test (one run, one transcript replay, one thought experiment), Fails-when.
4. **Rank by expected value:** prevented misses x their cost, minus the fix's cost. Prefer fixes that work without anyone
   remembering them (a hook, a check in the merge tool) over fixes that need discipline.
5. **Test the top one with its decisive test**; keep the result in the ledger; only then apply. A test that can't decide gets
   a better test, not a guess.

## Output
A short table (fix, level, mechanism, cost, risk, test, Fails-when, rank) and the decision with its test result.

## Fails when
- The cause is wrong: every fix tests badly; go back to skill-debugging or solve-once.
- Fixes interact (two cheap fixes that conflict): probe the pair as one option.

## Related skills
skill-debugging, gap-audit, tradeoff-analysis, thought-experiment, solve-once, priority, work-ledger.
