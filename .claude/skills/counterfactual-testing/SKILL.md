---
name: counterfactual-testing
description: "Prove a simulation is built right with what-if checks: change one cause, name the direction before running, symmetry first, a list per system phrased by mechanism. Use when checking any model for correctness."
keywords: "counterfactual, counterfactuals, what-if, what if, symmetry check, sanity check, mechanism test, built right, implementing correctly, CF check, air counterfactuals, ground counterfactuals, doctrine failure test, Lanchester direction, order bug"
---

# Counterfactual testing - change one cause, predict the direction

**Origin (the user 2026-12-03, rule):** "this is one of the counterfactuals to know if we're implementing everything correctly, and I
suggest running through a list of em to test for air combat stuff. Remember, eventually we're generalizing the engine, and adopting
it for various other wars, from antiquity to cold war to ww1 to napoleon to medieval to 19th century." Then: "make a skill for
counterfactual testing." First worked example: the 4X engine's air combat (Kursk 1943.md "Counterfactuals to prove air combat is
built right"), where the symmetry check found an order-of-processing bug on its first run.

## Purpose: push the model, don't confirm the algebra (the user 2026-12-06, rule; supersedes reading this skill as "test every cause")
"The point of counterfactuals is to push the model, not test whether the game results says increasing accuracy of shooting rifles
kills more people. We know that, we can literally calculate how much change is expected 1:1 perfectly. It's nonsense to sit here
testing random things." So: a change whose effect follows from one term of the identity is CALCULATED and checked with a unit
check on that term (seconds, exact). Counterfactual runs are kept for what the algebra can't give: interactions, thresholds,
historical divergence from causes, adversarial breaks, extremes and absences, stability (model-building section 3). Symmetry stays
first (an order bug is not computable from any term). The direction-only checks below remain valid as cheap code checks, not as
proof the model is right.

## Why
A feature test says "it runs". A counterfactual says "it responds to its causes the way the world does". A model can pass every
feature test and still have a cause that does nothing (height not paying in a dogfight) or a hidden bias (the first-listed side
winning). Only a what-if with a named direction shows those. History gives one outcome; counterfactuals test the machinery behind it.

## The method
1. **List the causes the system claims to model**, by mechanism, not by period: warning, drill (doctrine held), quality, numbers,
   position (height, slope, flank), protection (armour, cover), weapon size, speed, agility, ammunition and supply, escort and
   support, command and signals, light and weather, morale, repair. Phrase each so it reads the same for knights, cavalry, WW1
   aircraft or jets (mechanism words, not "Bf 109").
2. **Always include symmetry first:** equal sides (same type, skill, drill, habit, numbers, mirrored places) must come out near even
   (each side within x0.7-1.4 over many seeds). A failure means the code favours whoever is processed first or second: steering on
   the other side's new places, hits taking effect mid-step, list order in target choice. Fix the order (two passes: all decide
   from one snapshot, then all act; effects applied at the step's end), never the numbers.
3. **One cause per check, the direction written before the run** (solve-once): "the larger side loses fewer", "armour off, more
   lost". A band only where a source gives one; otherwise the direction alone.
4. **Many seeds, small scale (enough of them).** Small fights are often bimodal (a squad duel is won or lost whole): 30 seeds
   can show x0.6-3.6 from luck alone; use 200-400 for squad duels and report a paired z, not only the ratio (ground agent, 2026-12-04).
   Also: a mirror test (same seed, sides created the other way) proves side number carries no weight exactly.
   Original point: 20-30 seeds of a small fight beat one big run: the noise of one battle hides a cause. Watch the
   setup itself: a test can measure its own geometry (400 aircraft in one 15 km file in a 2-minute fight measured formation length,
   not skill). If a check fails, first ask what the setup measures.
5. **A failing check is a finding.** Read the code at the place the cause should act and write the reading as a hypothesis before
   changing anything (solve-once). Two surprises on one question = stop and reread. Keep the bar; make the model meet it properly
   (the user 2026-12-03 on two failing bars: "Bar is good, we're close to it, but we want to make it proper.").
6. **Historical failures are counterfactuals too:** a known disaster must reproduce from its cause (day-1 Soviet air at Kursk:
   regiments that break doctrine get butchered; the check compares holding with breaking).
7. **Test the mechanics and the decisions separately, before the whole (the user 2026-12-03, rule):** "you have to test
   physics/simulator mechanics, and also the AI decision matrix interpretation of things seperate." Layer 1, the simulator: flown
   or run by script with no AI (top speed, climb equals the type's figure, energy never gained faster than the engine gives,
   sustained turn holds speed; for ground: a shot's hit chance, a march rate). Layer 2, the decision matrix: staged situations,
   no physics run, count the choices (slow and no shot -> extend; threat behind -> break; veterans pick so more reliably). Only then
   the whole-fight counterfactuals; a whole-fight failure with both layers passing is in how they meet. Worked lesson: the dogfight
   height check failed through four guesses until a read showed the AI (zoom angle) breaking good physics.
8. **Keep the list as a table** in the project (cause, change, must move, check built or not) and each check in the test suite with
   its numbers in the message, so a regression shows which cause stopped working.

## Read the count, not just the direction: the helmet and Wald traps
The user 2026-12-04, after Kursk runs where letting broken men rally RAISED losses: "Rallies also raise casualties, same with healing
the wounded, this is the helmet problem." Two classic traps (the helmet story is a teaching parable; the real records exist):
- **Helmet (a category shift):** steel helmets raised hospital head-wound counts because men who used to die now lived to be
  counted as wounded. A change that keeps men in the game (rally, healing, cover that saves lives) can RAISE the count you
  watch while the system works better. Check: the population at risk. Count per man-minute exposed, and split killed /
  wounded / missing, before calling a result wrong.
- **Wald (a filtered sample):** returning bombers had no holes in the engines because planes hit there never came back.
  Check: whether the data you read only includes the survivors (elements still alive, firms still trading, ships that
  returned). Look at what is missing from the sample.
- **Shift, not removal:** take one cause away and the losses often move to another (Kursk, all artillery off: German losses
  -14 % only, small arms +10 %). Predict where the burden goes, not only that the total falls.
- **The record behind it** (the user 2026-12-04, paste, grade C lead): the "British generals nearly banned the helmet" story is a
  teaching puzzle (Sloane, Lateral Thinking Puzzles, 1991, #85); the real shift is in French records after the 1915 Adrian
  helmet (more head wounds reached the clearing stations, head-wound deaths fell; surgeons answered the critics with the data).
  And the survivors became data: men living with occipital wounds under the shallow Brodie let Gordon Holmes map the visual
  cortex. The user: "survivorship bias literally allowed us to map the brain and figure out what stuff did." So the new survivor
  population is a source in itself: when a rule keeps men alive, read what the new wounded tell you (where hits land, which
  causes now leave wounded rather than dead), not only the total.
- These traps sit in every model with flows between states (the user: "Your economic stuff is absolutely full of things like
  that I'm sure, so this kind of counterfactual testing will clean it up fast").

## Sensitivity: what one value does to the end point (the user 2026-12-06, rule)
The user: "yeah we kinda need to be able to say okay, what does changing a value do to the end point, and how does it matter, and you
can do this with counterfactual testing." So every tuning value we suspect gets a sensitivity run, not a guess:
1. **End points first:** the outcomes we judge by (the pass targets: time to break the first belt, day-1 losses by side and cause,
   tank losses, rounds per man lost, loss per sortie). Fixed list, same for every run.
2. **One value, a few steps** (e.g. x0.5, x0.75, x1, x1.5, x2, or the sourced low/high), everything else equal, same seeds, enough
   seeds for the noise (paired). Direction predicted before the run.
3. **How it matters:** per end point, the change and its spread; elasticity (% change in the end point per % change in the value);
   and whether it moves the end point TOWARD or AWAY from the history band. Rank values by effect (a tornado table), so we tune the
   few that matter and leave the rest at their sourced values.
4. **Traps:** a value that moves an end point by changing who is counted (helmet), or moves losses to another cause (shift), is
   read per cause and per man exposed. Two values that only work together get a 2x2, not two one-way runs.
Fails when: the end point is noisier than the effect (more seeds or a smaller scenario); or the value acts only past the run's end.

## Per project
- 4X engine tactical (C#): checks in `src/Sim/Tactical/SelfTest.cs` ("CF ..." and "DF1c ..."), the duel helper `DfDuelForTest`
  (DogFight.cs). Air list: `Build Proposal/battles/Kursk 1943.md` "Counterfactuals to prove air combat is built right". Ground list:
  `plans/ground-counterfactuals.md` (G1-G20). Scenario-level counterfactuals (no warning, no Sicily, no Steppe reserve, no repair):
  `Kursk pass targets.md`.

## Fails when
- The direction itself is disputed by the sources (record both and ask the user).
- A cause matters only at scale (operational reach, attrition over days): a small fight cannot show it; use a scenario run.

## Related skills
model-building (what to push and why; calculate what is calculable), performance-evaluation, work-ledger.
solve-once (hypotheses before runs), logic-check (sanity checks on a formula), combat-models (Lanchester and salvo directions),, pure-math-model (explain a sim total as an identity of hit and kill terms)
engine4x-tactical and engine4x-dev (where the checks live), failure-clauses (every theory's Fails when), own-theories.
wargame-design (symmetric test first in scenario design; the user's AMBS mirror test).
micro-tests (run checks as small named groups)
truth-tables (outcomes as states and recovery costs, not HP; collapse to composable terms)

## Unknown inputs are bands, not numbers (the user 2026-12-06, rule)
The user, on paper establishment vs real strength: "We solve this by counterfactual testing. There's other ways of handling it for sure,
I'm just not aware." Method: give each unsourced input a band (floor, ceiling: e.g. 55-100 % of establishment), run the end points at
both ends and across it, same seeds; if the result doesn't move, the unknown doesn't matter; if it does, source it first (sensitivity
ranking). Companions: draw unknowns from their bands per seed (the result becomes a spread); a prior from the units that ARE sourced
(their real share of establishment); bounding runs (all at floor / all at ceiling). Never fit unknowns to the historical outcome: that
is tuning to the answer. Fails when: the bands are so wide the result says nothing; then report "unknown" plainly.
