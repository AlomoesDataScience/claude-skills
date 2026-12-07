---
name: performance-evaluation
description: "Evaluate a model against history and our own work: a standing scorecard with bands, each gap tied to its term, seeds and run hashes, regressions, prediction calibration. Use after merges and measures, before claiming progress."
keywords: "performance evaluation, scorecard, history targets, bands, G10, pass targets, regression, attribution, per term, which term, calibration, predictions hit rate, prediction miss, measured vs predicted, run hash, seeds, noise, confidence interval, worker performance, tokens per finding, progress claim, evaluate model, evaluate workers"
---

# Performance evaluation - the scorecard, the gap's term, and our own calibration

**Origin (the user 2026-12-06, rule):** "we need to create a skill for proper evaluation of performance, proper job gap auditing, and
proper documentation of what we're doing. Better than normal is not what we're building here. We're building something people
need to look at and say wow, that's alien."

## 1. The model's scorecard (one per project, standing, regenerated)
1. **Targets:** every historical figure we judge by (loss bands, rounds per casualty, pace, gun losses), each with its source,
   grade, band and the exact measure that compares to it (same units, same window, same population).
2. **Each row per build:** measured value, seeds used (several; a single seed is a reading, not a result), the spread across
   seeds, the run hash and switch set, and the verdict: in band / above / below / not comparable (and why).
3. **Attribution, every gap:** which term of the identity carries it (pure-math-model): arrivals, P(hit), P(effect | hit), or a
   missing cause. A gap without a named term is not evaluated yet.
4. **Regression:** a row that moved out of band between builds is flagged with the merge that moved it; moves inside the seed
   spread are noise, said so.
5. **Never a pass by tuning:** a row brought into band by changing a number without a source is marked TUNED and counts as open.

## 2. Our own performance (the work, not the model)
- **Prediction calibration:** every prediction a worker or I write before a run goes in the ledger with its measured result.
  Track the hit rate and the direction of misses (too high, too low, wrong mechanism). Repeated misses on one system mean our
  understanding of it is wrong, which is itself a finding.
- **Claims verified:** share of report claims checked at file:line before merge, and how many were wrong.
- **Cost per finding:** tokens and wall time per real finding (a bug, a wrong term, a sourced number), not per line written.
  Volume is not output.
- **Rework:** merges that had to be fixed after (resurrected lines, wrong defaults, crashes the suite found): each gets its cause
  and the guard that now prevents it (worker-merge LOG).

## 3. Reporting progress
Say what moved on the scorecard and why (which term), what is still out of band, and what our predictions got wrong. "Built" is
not progress; a row moving into band for a sourced reason is.

## Per project
- **4X engine (Kursk):** targets in `Kursk pass targets.md`, the G10 bands (plans/loss-formula.md), Glantz/Zetterling figures.
  Measures from Bench probes (dmg2probe, kill1 tables, lethal2 measure). Scorecard file: plans/scorecard.md (to build: regenerated
  from the ledger and probe outputs).

## Fails when
- The measure and the historical figure count different things (killed vs casualties, a sector vs the front, a day vs the
  operation): the row is "not comparable" until a matching measure exists.
- Seeds are too few for the effect: report the spread, don't call it.

## Related skills
model-building, pure-math-model, gap-audit, work-ledger, counterfactual-testing (seed counts, sensitivity), worker-merge (rework
log), worker-model-choice (model trials), context-audit (token use).
