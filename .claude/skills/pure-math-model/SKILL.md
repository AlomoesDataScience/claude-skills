---
name: pure-math-model
description: "Explain a simulation as pure math: total = sum of causes, each a product of terms (arrivals, hit chance, kill chance), no numbers; check the sim term by term. Use when a sim total looks wrong, before tuning."
keywords: "pure math model, loss formula, identity, decomposition, terms, chance to hit, chance to kill, P(hit), P(kill|hit), exposure, rounds x hit x kill, why is the total wrong, too deadly, divergence, term by term, hazard, survival, Wald, double counting, explain the model"
---

# Pure-math model - explain the system as an identity, then check the sim against it

**Origin (the user, 2026-12-06, rule):** on a battle sim's shell losses being too high: "So for DMG we need to create a formula for damage, no
numbers, just what are the ways you can get damaged and die in math = total. We can then say okay, we want to make a formula for
number of vehicles lost to shells or a formula for chance to die to a shell." Then: "Also we should consider seperating chance to
hit from chance to kill." and "The model is intended to be pure math explaining what's going on." Then: "add pure math modeling
as a skill".

## Why
A sim total (losses, output, prices) that is wrong has many possible causes. Tuning the total hides which one. A pure-math model
writes the total as an identity of named terms, so each term can be measured in the sim and checked against a source on its own,
and a wrong total points at the term that is off. The math is the explanation; the sim is checked against it, not the other way round.

## The method
1. **Write the identity, no numbers.** Total = sum over every cause c of N_c. List every cause (every way to be damaged, lost,
   produced, spent). Each event is booked to exactly one cause (the first that did it); later events on the same thing are their
   own term (re-hits, upgrades), never a second count.
2. **Each cause is a product of named terms**, one physical question per term. The standard shape for anything aimed:
   `N_c = Arrivals_c x P(hit | arrival) x P(kill | hit)`
   - Arrivals = how much is sent (missions x rounds per mission; shots; sorties; km driven).
   - P(hit) = where it lands relative to the target: aim point (what the side believes), dispersion, target size and spread.
   - P(kill | hit) = what it does once there: penetration, then the damage table; fragment strikes by distance and posture, then
     down or not.
   **Hit and kill are always separate terms** in the math, the code, the data and the logs. A fused number (a "casualty radius",
   a single kill chance by distance) is split before it is sourced: each half needs its own source.
2a. **Reference the user's own salvo model** (the user 2026-12-06: "Reference the salvo model." then "No, I wrote my own salvo model";
   combat-models skill, reference/salvo-combat-system-for-land-battles.md; Hughes is its parent, not the reference). His shot chain IS
   the aimed form: engaged strength (strength x frontage) -> salvo (x rate of fire, minus movement) -> accuracy -> hits -> tactics
   saves (nullified hits) -> armour (penetration - armour) -> losses on the engaged part -> repeat for the period. Intercepts (attacks
   on the salvo itself) and clustering (one shot, extra hits) are their own terms; initiative and spotting decide who fires first and
   at what. Map every term of a new formula onto a step of this chain; a term with no step is a new step to name.
   Pulses take time (the user: "we need gun shots to take time, not just be every 2 seconds one pulse"): the salvo length is the weapon's
   own cycle, so firing first is real.
3. **Write survival where time matters:** `P(lost by T) = 1 - product over steps (1 - sum of hazards)`; a target already out
   still absorbs arrivals (it enters P(hit)) but never adds to the total again.
4. **Say which term each suspicion is.** "Too much artillery called in" = Arrivals; "too precise" = P(hit); "too deadly" =
   P(kill | hit); "counted twice" = booking. Put each of the user's guesses on its term.
5. **Measure each term in the sim** (a probe that counts arrivals, landings by distance, outcomes given a landing, re-hits), and
   compare each with its own source band. Only then change the term that is off; never the total.
6. **Write it as a design doc** in the project (`plans/<topic>-formula.md`), the user's words verbatim at the top, terms named
   in plain words, a Fails-when for the model itself.

## Worked form: area fire on spread targets (Poisson density; Gemini via the user, 2026-12-06, grade C)
- Active targets N in area A: density lambda = N_active / A. A round landing inside A:
  `P(direct) = 1 - exp(-lambda x a_hit)`, `P(near) = 1 - exp(-lambda x a_near)` (a = the target's hit and near-miss areas).
  For small values this is N x a / A; the exponential caps it below 1 when targets bunch.
- The user 2026-12-06 (verbatim): "This is just how it works if you have a random distribution of shell shots in a circle." So the
  form is a derivation, not a claim: uniform random landings in the beaten circle give it exactly; only the areas and inputs need sources.
- Spreading out or bunching changes the losses by itself; dead targets are left out of N_active (no double count); a salvo of
  S rounds draws Binomial(S, P). Gemini's own open question: a barrage covering only part of a unit (A_effective = max(A_unit, A_CEP)).
- Fails when: rounds do not land uniformly inside A (aimed fire on a believed point, a creeping barrage): then P(hit) needs the
  landing distribution, not a uniform A.

## Getting help with the math (the user, 2026-12-06)
"Gemini is REALLY good at this kind of math. I've noticed, you can just ask gemini to do it by just passing them the code." Claude
cannot call Gemini; the user passes it. So when a term needs a closed form, write the user a short question file in the project's REVIEW
folder: the identity so far, the exact code lines that compute the term (file:line, pasted), and the question. Save his paste back
verbatim in `plans/pastes/`, grade it C, check its arithmetic before use.

## Traps
- Double booking (a vehicle damaged by a mine, then shelled, counted for both).
- Measuring a term on survivors only (Wald): count every arrival, not only those on targets still alive.
- Category shift (helmet): a change that keeps things alive can raise a count you watch (counterfactual-testing).
- A source's own number contradicting its context (check the arithmetic: rounds / casualties from its own totals).


## Fails when
- The causes interact so that the product form is wrong (one cause changes another's exposure, e.g. suppression stops a gun
  firing): write the coupling as its own term rather than forcing independence.
- A term cannot be measured in the sim (no event logged for it): add the log first, or the model explains nothing.

## Related skills
combat-models (the user's land salvo system: the reference chain; Hughes), counterfactual-testing (one cause at a time, helmet and Wald traps), combat-models (Lanchester, salvo), unit-combat-math (hit,
then damage after armour), dice-math (exact odds), logic-check (units, both sides of a transfer), solve-once (hypotheses before
runs), failure-clauses memory (every theory needs a Fails when), engine4x-tactical.
truth-tables (outcomes as states and recovery costs, not HP; collapse to composable terms)
