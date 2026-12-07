---
name: thought-experiment
description: "Find logical bugs before running anything: walk a skill, rule or design through concrete scenarios (normal, edge, conflict, adversarial, ignored, scale), trace each step, record contradictions and gaps. Use when a skill or design is new or changed."
keywords: "thought experiment, logical bugs, walk through, mental simulation, scenario walk, edge case, conflict between rules, adversarial case, what if ignored, at scale, dry run, desk check, logic review, skill review"
---

# Thought experiment - run it in your head, step by step, on real cases

**Origin (the user 2026-12-06, rule):** "we're doing a massive skill boom, we're going to evaluate our skills and thought experiment them
to figure out if there's any logical bugs. Thought experiment skill."

## The method
1. **Pick six concrete scenarios** (real tasks from the transcripts, not abstractions): the normal case; an edge case (empty,
   huge, first use, after a compaction); a conflict (another skill or the user's instruction says otherwise); an adversarial case
   (someone trying to get round it, or a worker taking it literally); the ignored case (what breaks if nobody follows it); scale
   (100 uses a day, 10 workers at once).
2. **Trace each scenario through every step:** what the step needs as input, what it produces, who does it, where it is
   recorded. Write the trace in one line per step.
3. **Mark every bug:** a step that needs an input nothing produces; an output nobody reads; two steps that contradict; a loop
   with no exit; a step that depends on memory or discipline with no trigger; a cost that grows with scale; a term with two
   meanings.
4. **Each bug goes to the ledger** (kind=finding) and to solutions-probe if the fix isn't obvious.
5. **Re-run the scenario after the fix.**

## Output
Per scenario: the trace, the bugs found (none is a valid answer only after all steps were traced).

## Fails when
- The scenarios are invented to pass: use transcript cases, and at least one chosen by asking "where would this break?".
- The skill depends on the world (a file layout, a tool): a thought experiment can't see a stale fact; pair it with a grep.

## Related skills
skill-evaluation, skill-debugging, solutions-probe, logic-check, summarize-logic, model-building (pushes for models), tradeoff-analysis.
