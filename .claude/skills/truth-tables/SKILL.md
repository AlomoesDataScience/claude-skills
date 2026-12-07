---
name: truth-tables
description: "Design what an event does as a truth table: inputs to states and recovery costs plus a friction cascade of non-lethal breaks, then collapse it into composable per-part terms. Use when designing what a hit, strike or event does."
keywords: "truth table, state machine, outcome table, friction cascade, disruption model, not HP, hit points, soft kill, hard kill, suppression, neutralization, destruction, recovery cost, counterbattery, pakfront, wire cut, blinded, de-tracked, first salvo, shock vs sustained, collateral check, decoy, contact confidence, salvo limits, combinatorial explosion, tick order, friction debt, whole-battle skeleton, Gemini truth table"
---

# Truth tables - outcomes as states, not hit points

**Origin (the user 2026-12-06, rule):** after pasting a Gemini exchange on Kursk counterbattery and Pakfront fighting (saved verbatim:
`Projects/Our Games/4x Game Engine/plans/pastes/2026-12-06 Gemini counterbattery, SPGs, truth tables and salvo limits (verbatim).md`,
grade C): "Heyo. You see the point." then "Add this kind of truth table logic as a skill." The point: a gun, tank or unit is not an
HP bar; it is a machine of men, kit, wire and movers that breaks in many non-lethal ways, and a whole battle comes out of those
states meeting each other, not out of kill counts.

## The method
1. **Name the event and its inputs.** One event per table (a counterbattery strike, an armoured assault pulse, a mine strike). Inputs
   are the few things that change the outcome, by mechanism: target posture (open / dug in / armoured / moving), sensor fix
   (pre-plotted / observed / sound-flash / unverified), intensity and timing (hurricane in under 3 min / harassing over 10 min),
   and support (suppressed defenders or not). Keep it to 3-4 inputs.
2. **Write the outcome columns as states, not damage:** hard loss share (the small part: 5-15 % per exchange in Gemini's Kursk
   rows), the operational state next phase (pinned, neutralized, blind, displaced, trapped, baited, untouched), and the recovery
   action with its time cost (splice wire 15-45 min, re-lay sights 3-5 min, re-survey 10-15 min, tow at night).
3. **Add the friction cascade:** the non-lethal breaks every hit rolls against, each with a trigger and an effect on a named
   variable: comms severed (no new orders), sights off (dispersion up until re-laid), movers or ammo hit (rate down, displacement
   time up), specialist lost (accuracy down for the day), tracks or optics (mobility or spotting down), crew shock (bail with no
   penetration).
4. **Shock vs sustained.** The first salvo on an unalerted target rolls the lethal/break table; later salvos on an alerted,
   pinned target mostly extend suppression (Gemini: ~70 % of casualties in the first 15-30 s; grade C, check before use).
5. **Contacts, not units.** A strike resolves against what the shooter believes: real and present, real and gone (scooted), or a
   decoy. Wasted rounds still cost ammunition and still reveal the shooter.
6. **Soft kills recover; hard kills don't.** Route soft kills into a pool that comes back through repair and recovery (who holds
   the ground at night decides it); only burnt, detonated or wrecked is permanent.
7. **Check every row against history** (order of truth): each number gets a source and a grade, or is marked PROPOSAL with a band
   and a Fails-when (failure-clauses). A row that disagrees with the record is a finding, never tuned away.

## The table is a design document, not runtime code (Gemini's own critique, same paste; agreed)
- **No clean buckets:** a battery or platoon is several sub-elements in different states; binary flags on one node make
  all-or-nothing swings. Keep state per element or per part (the 4X engine's dmg3: damage per part with integer severity, effects
  derived from a part x severity table).
- **No combinatorial tables at runtime:** hand-authored rows don't compose. Collapse each row into a few terms that multiply:
  detection confidence, fire-control delay, effective tubes or hulls, dispersion/accuracy, posture exposure. That is exactly the
  pure-math-model identity (total = sum of causes; each = arrivals x P(hit) x P(effect | hit)); the table names the causes and
  effects, the math carries them.
- **No tick-order coin flips:** events on different clocks (60 s scoot, 8 min plot, 35 min wire splice) are timed events, not one
  pulse; resolve from one snapshot, apply at the step's end (counterfactual-testing, symmetry).
- **Friction accumulates:** add a debt that doesn't reset each exchange (spare wire, glass, sleep, ammunition, fear), or units
  bounce back like rubber bands.
- **Legible to the player:** every hidden gate shows its cause in the UI or the log (honest mechanics: mystery yes, opacity no).

## Build order (the point the user made with the paste)
Don't perfect one table while half the battle is missing: a mechanic looks broken when its counter-pressure isn't built (counter-
battery without decoys, delays and recovery; tanks without mines, engineers and optics). Wire the thin whole loop first with rough
terms (detection, delay, strike, state, recovery), run whole battles, then find which missing system distorts the results most,
and fill that one. Tune last.

## Per project
- **4X engine (Kursk):** damage states and repair per part (Dmg1/Dmg3/Dmg4, plans/loss-formula.md), the hull checker (beliefs per
  side), counter-battery (CounterBattery.cs, plans/operational-layer.md). Gemini's Kursk counterbattery and Pakfront tables and
  timetables are in the paste above, grade C.

## Fails when
- The inputs chosen aren't the ones that decide the outcome (a missing column hides the real cause): check against what the
  sources say decided it.
- A state's recovery depends on a system that isn't built yet: the table then over- or under-states losses until that system runs.

## Related skills
pure-math-model (the runtime form: terms that multiply), combat-models (salvo and Lanchester), counterfactual-testing (one cause
per check, symmetry), wargame-design (intent first, history versus tuning), failure-clauses memory (every number's Fails-when),
own-theories, ww2-tactics, ww2-armour, soviet-doctrine.
