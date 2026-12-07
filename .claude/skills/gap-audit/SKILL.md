---
name: gap-audit
description: "Audit what a model is missing: list what the sources require, map each to code (built, stub, missing, wrong), bound each gap's effect through the identity, rank the queue by distortion. Use before choosing the next job."
keywords: "gap audit, job gap, what is missing, missing systems, unbuilt, stub, distortion, rank by effect, requirement inventory, source inventory, coverage, built vs missing, next job, queue, priorities, counter-pressure, whole loop, thin loop, which system distorts results"
---

# Gap audit - what's missing, and how much it bends the results

**Origin (the user 2026-12-06, rule):** "we need to create a skill for proper evaluation of performance, proper job gap auditing, and
proper documentation of what we're doing." And earlier the same day, with the Gemini counterbattery paste: a mechanic can't be
judged while half the battle that pushes on it is missing.

## The method
1. **Inventory from the sources, not from the code:** list every system, state and process the sources say mattered (manuals,
   histories, the design doc, graded pastes), each with where it is stated. The code is what we check against; it never defines
   the list.
2. **Map each item to the code:** BUILT (file:line, switch, default), STUB (exists but placeholder: say what it fakes), MISSING,
   WRONG (built against the source). Read the lines; never mark from memory or from a doc's status line.
3. **Name the term it acts on** (pure-math-model): which identity term the gap changes (arrivals, P(hit), P(effect | hit),
   recovery, a missing cause), and in which direction.
4. **Bound its effect:** from the sources' own figures, how much the term would move (e.g. decoys drew N % of fire, displacement
   saves M % of batteries); then which scorecard rows it moves and roughly how far. A gap with no bound gets a band and a
   Fails-when, not a guess.
5. **Rank by distortion x confidence:** the queue is ordered by how much each gap bends today's results, not by how easy it is.
   A cheap gap that moves nothing waits.
6. **Check counter-pressure:** for each built system, is the system that pushes back on it built? (Counter-battery without
   displacement or decoys over-kills; mines without engineers over-block.) Unbalanced pairs go to the top.
7. **Write the audit into the ledger** (work-ledger): one record per gap, so status is tracked, not re-derived.

## Output
A table: item, source, state (built/stub/missing/wrong) with evidence, term, bound, scorecard rows affected, rank. Then the top
three jobs with their briefs' first lines.

## Fails when
- The source inventory is thin (one source): the list misses what that source didn't cover; say so and widen it.
- Effects interact (two gaps that only matter together): rank the pair, and plan a push (model-building section 3) to measure it.

## Related skills
model-building, performance-evaluation, work-ledger, truth-tables, pure-math-model, source-triage, own-theories, planning.
