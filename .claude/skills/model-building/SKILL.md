---
name: model-building
description: "Build a simulation model: identity first, mechanisms not scripts, every term sourced or banded, calculate what is calculable, aim counterfactuals at the model's breaking points. Use when designing, extending or judging a model."
keywords: "build a model, modelling, model building, simulation design, mechanism, identity, terms, calculable, push the model, break the model, adversarial test, regime change, interaction, emergence, divergence, historical divergence, degenerate strategy, conservation, model limits, counterfactual purpose, not testing obvious, rifle accuracy kills more, alien standard"
---

# Model building - build it from causes, then try to break it

**Origin (the user 2026-12-06, rule):** "Add the idea of building a model as a skill. The point of counterfactuals is to push the model,
not test whether the game results says increasing accuracy of shooting rifles kills more people. We know that, we can literally
calculate how much change is expected 1:1 perfectly. It's nonsense to sit here testing random things." And the bar: "Better than
normal is not what we're building here. We're building something people need to look at and say wow, that's alien."

## 1. Build
1. **Identity first** (pure-math-model): write the quantity as a sum of causes, each a product of terms, no numbers. The identity is
   the model's spine; every line of code maps to one term.
2. **Mechanisms, not scripts** (you-are-the-universe): each term is a process with its own causes (who sees, who decides, what flies,
   what it hits, what breaks, what is repaired). No outcome is written in; history must come out of the processes.
3. **States, not hit points** (truth-tables): what an event does is a state with a recovery cost; tables are design documents,
   collapsed into terms that multiply.
4. **Every term has a source or a band** (engine4x-numbers, failure-clauses): graded source, or PROPOSAL with a band and a
   Fails-when. Unknowns are bands, never a single guessed number.
5. **Thin whole loop before depth:** every system that pushes on another exists in rough form before any one is refined; a term
   can't be judged while its counter-pressure is missing (gap-audit ranks what to fill).

## 2. What is calculable is calculated, not tested
- If a change's effect follows from the identity (double rifle accuracy -> P(hit) doubles -> that cause's losses scale by the
  known factor, less saturation), **compute the expected value and check the code against it with a unit check** (a micro test on
  that term, exact or within the draw's own noise). That is a code check, not a counterfactual, and it costs seconds.
- Never spend a whole-battle run to learn a direction or size the algebra already gives.

## 3. Counterfactuals push the model (where the algebra stops)
Aim each one where the answer is NOT computable from one term, because terms interact, regimes change or the system adapts:
1. **Interactions:** two causes that meet (suppression x repair, counter-battery x displacement, mines x engineers x artillery).
   Does the combined effect differ from the product of the single effects, and is that difference historical?
2. **Regime changes and thresholds:** the point where behaviour flips (a defence breaks, a unit routs, supply runs dry, the
   first-salvo cliff). Sweep the input across the band and find the knee; is the knee where history puts it?
3. **Historical divergence from causes:** the same model, given each case's real inputs, must produce the different outcomes
   history recorded (Kursk north vs south counter-preparation; a battle won from a worse position). If the model needs a
   different number per case, it is a script.
4. **Adversarial:** try to break it as a player or an opponent would: degenerate strategies, exploits of tick order, units that
   never tire, sides that win by doing nothing, conservation violations (men, rounds, fuel created or lost from nowhere). Symmetry
   (counterfactual-testing) is the first of these.
5. **Extremes and absences:** remove a whole system (no artillery, no air, no recovery) and predict where the burden shifts
   (helmet and Wald traps); push inputs past their band and watch for nonsense rather than a smooth curve.
6. **Stability:** small input changes give small output changes except at known knees; a chaotic end point from a tiny change
   is a finding (or a sign one draw dominates).
Each push is written before the run: what the model should do, why that is not already computable, and what result would show
the model wrong (solve-once). A push that only confirms the algebra is waste: delete it from the list.

## 4. Judge
- Against history term by term (performance-evaluation): which term carries the gap, measured, not guessed.
- A divergence is a finding with a cause, never tuned away; fix the term that is wrong, at its source.

## Fails when
- The identity itself is wrong (a cause missing): every term can match its source and the total still miss. Check the identity
  against the record's own breakdown of causes.
- The sources for a band disagree by more than the effect being studied: the push can't decide anything until the band narrows.

## Related skills
pure-math-model (the identity), truth-tables (states and recovery), counterfactual-testing (symmetry and the traps; now aimed by
section 3 here), performance-evaluation (scorecard), gap-audit (what is missing and how much it matters), work-ledger (records),
engine4x-numbers (integers, bands), solve-once, failure-clauses memory, design-you-are-the-universe memory.
