---
name: wargame-design
description: "Scenario and wargame design: intent first then numbers, the user's AMBS design practices, reading another designer's numbers for intent, history versus tuning, OOB checks, TOAW scenarios as data. Use when designing or balancing a scenario, or reading one as a source."
keywords: "scenario design, wargame design, game design, designer intent, design intent, balance, balancing, victory conditions, victory points, objectives, OOB, order of battle, TO&E, row by row, tuning for effect, fudge numbers, fudged, relative numbers, proficiency, readiness, shock, surprise, attrition divider, supply stockpile, distribution efficiency, reinforcements, events, playtest, errata, AMBS, Advanced Mech Battle Simulator, mecha, point cost, point buy, weight limit, terrain modifiers, modifier scale, scale and abstraction, bookkeeping, monopoly money, history vs tuning, scenario dump, TOAW, operational art of war, Kursk, symmetric test, mirror test"
---

# Wargame design - decide the intent, then the numbers; read others' numbers for theirs

**Origin (the user 2026-12-05, rule):** "we can technically use TOAW as data, the numbers are just tuned relative for
effect a lot of the time. So you can learn how TOAW IV works, then understand how the numbers are tuned, and from that
understand scenario designer intent. Mind, I have a lot of information on scenario design intent and practices (best?
IDK) in my Advanced Mech Battle Simulator PDF file ... though this is an old book. I recommend you read through it, make
a scenario design/wargame design skill." Earlier that day: "scenario designers in TOAW IV often fudge numbers to get
appropriate results" and "stats for each tank are for an operational simulator and don't reflect the information we need."

Side files: **AMBS.md** (the user's book, section by section, with his doubts) and **TOAW-TUNING.md** (every number a
TOAW designer sets: what it does, how it is tuned, the tell for intent, record vs judgement, manual page).

## 1. The user's design practices (AMBS V3 Rev 8, his own rulebook; pages are its printed pages)
His practice, not proven best practice ("best? IDK"; "old book"). Each with its Fails when (failure-clauses).
1. **Theme decides the rules.** Cut what detracts from the intended feel (crits cut, p13; limb damage left out, p3). A
   loophole that breaks the theme: "either run with it as written, changing the theme of the gameplay, or change the
   rules" (p10). *Fails when* players play to win under shared rules: a change needs everyone's consent (p4).
2. **Everyone who builds a side or a map is a designer** (p3, p19). Scenario = team design (what each side brings) + map
   design (the circumstances) + a narrative reason for each side to fight (p19). *Fails when* the forces are history's:
   then team design is OOB research, not a choice.
3. **No one is safe.** A 1 always fails and a 6 always hits, so a shot never drops below 1/36: "if there are 36 units
   firing on one ace unit, the minimum shots that should hit are, on average, 1 per round" (p20). Caps too: an MR edge
   above 6 buys nothing (p11). *Fails when* the world has real immunity (a rifle against a heavy tank): a floor there is
   a leak; our 4X engine uses penetration, not a floor.
4. **Price with two axes and cap both.** Cost (labour) and weight (resource); limit team cost and unit weight so units
   stay in theme (500-1000 points, weight 100-200, 50 for an early era; p9-10, p20). *Fails when* forces are historical
   rather than bought: balance then moves to victory conditions and the outcome band.
5. **Price situational advantages.** A unit that exploits the map pays more; an unbalanced map gets "extra points or the
   ability to prepare variant units" (p21, p23). *Fails when* all units respect terrain equally (his own exception), or
   when history fixed the map and forces.
6. **Small modifiers, as multipliers, sized to the normal unit.** A 1-6 scale, "greater than + or -3 being a massive
   change", combat terrain +-1 or +-2, movement x2, x3, /2, /3; a change must be felt by the units it is aimed at (p21-22).
   *Fails when* the value is physical (speed, armour in mm): the small scale is for designer-set modifiers, not physics.
7. **Bookkeeping is a cost.** "nine types of special countermeasures or armor types to protect against 20 combinations
   ... isn't worth it" (p12); simplify any step that takes over 30 seconds (p8); thrust adds no weight "for sanity's
   sake" (p17). *Fails when* the computer keeps the books: the cost moves to whether a reader can follow the cause
   (honest-mechanics), not to play time.
8. **Size numbers for the battle's scale.** In mass battles, set armour against damage so basic weapons kill line units
   in one burst, group squads on a tile, let a tile stand for 10 moves (p19, p22). *Fails when* the scale needs
   attrition over days: aggregate instead (his unfinished operational rules average stats and fight duels to elimination).
9. **Name every number in words.** His Symmetric Warfare Test sheet anchors values ("Damage 5 = 1 shot one kill", MR 0
   the average for the start of the mech age, accuracy 10 a smart gun). A scale table makes numbers readable and intent
   recoverable. *Fails when* words get read as measurements: the table is relative.
10. **Events and narrative change the board, not the result.** Weather from a d6 table every x rounds; triggered fire
    support; skill changes only for a narrative cause (a stolen prototype: skill -2) (p19, p23). *Fails when* an event
    becomes a script that decides the outcome (balance-of-power-method: pressures, not scripts).
11. **Test symmetric first, then variants, and publish the doubts.** A mirror test scenario and a variants-against-one-
    base test exist beside the book; p25 lists what he was unsure of (armour and shield prices, weapon balance) and
    names feature creep. *Fails when* a symmetric pass is read as proof of an asymmetric scenario: it proves the engine's
    fairness, not the scenario's history (counterfactual-testing).

## 2. Scenario design method: intent first, then numbers
1. **Write the intent** in two or three lines before any number: the question the scenario asks, the decision each side
   faces, the historical outcome band (or the balance target for a fictional one), the end state.
2. **Victory conditions carry the intent.** In TOAW, victory points sit only on formation objectives and loss penalties
   equal the total objective value (manual p153-154): what a side is paid for is what it will do.
3. **Forces from records, row by row** (section 4), never chosen to reach the result.
4. **Mark every number** SOURCED (record, with source) or PROPOSAL (judgement, with the reason). Quality, readiness,
   surprise, lethality scalars are judgements; counts, places, dates are records.
5. **Test symmetric, then the scenario** (counterfactual-testing). When a result misses the band, first read the model
   (solve-once); change a judgement number with its reason written beside it; never bend a record to fit.
6. **Disclose the tuning.** TOAW asks designers who change the attrition divider or max rounds per battle to say so in
   the briefing (p45-46): every lever moved from default is written in the scenario notes.

## 3. Reading another designer's numbers for intent
1. **Learn the engine first:** what each number does (for TOAW: TOAW-TUNING.md). A number read without its mechanism is
   a guess.
2. **Find the defaults and norms.** A value at the default was not touched; a value off it is a deliberate effect. Per
   unit type, the most common value is the norm; units off the norm carry a judgement about that unit.
3. **Sort each number:** record (identity, parent, place, date, equipment type), mixed (assigned counts, arrival turns,
   supply), judgement (proficiency, shock, scalars, VP, loss intolerance).
4. **Write the intent as a sentence** per judgement cluster: "the attacker's surprise lasts two turns" (shock reset on
   turn 3), "the defender's logistics are the weak point" (good stockpile, poor distribution).
5. **Back out history:** records go to the OOB check; mixed values are compared with the source and the difference is
   named as tuning; judgements are kept only as ratios inside that scenario.
- *Fails when* the scenario is modded (mod-docs: find the mod first), or the designer's notes give a source per value
  (then the value is a sourced lead, not a judgement).

## 4. Verifying a scenario's OOB row by row
One row per unit: name, parent, place, date (or arrival turn), strength (men, guns, tanks) as the scenario has it ->
the source's value -> agree or differ -> source and grade (ww2: source grades). A row without a source stays a lead.
A difference is first read as possible tuning (TOAW starts most units below authorized on purpose, p154), then as an
error. *Fails when* the source is itself a reconstruction (Kursk LS-7: even standard histories estimate): record a band.

## 5. TOAW scenarios as data (the user's rule, 2026-12-05)
- **OOB: yes** (which units, under whom, where, when), cross-checked row by row (section 4). The user picks which scenarios
  are well researched (question TOAW-1).
- **Numbers: relative tuning with intent.** Usable as ratios within one scenario (this side's quality against that one,
  this division against its peers) once the mechanism is known; not as absolute measurements.
- **Equipment stats: never as tactical stats.** They are operational fits: the database guide says to fit tank armour
  "relatively into the pattern for the existing tanks", and its author cut one tank's anti-armour value by estimate.
- *Fails when* the user rules a specific scenario's numbers sourced, or a database value is shown to come from a record.

## 6. Per game
- **TOAW IV** (toaw4-guide): the levers and tells are in TOAW-TUNING.md; the Scenario Dump (manual 18.1, 18.3) gives all
  numbers at once. Open: no dump read yet (the game does not launch on Claude's screen).
- **4X engine, Kursk 1943** (engine4x-design; `Build Proposal/battles/Kursk 1943/`, `Kursk pass targets.md`): intent =
  day 1 of Citadel reproduced from causes; every element in now with numbers marked PROPOSAL, tuning in version 0.5 against
  pass-target bands and counterfactuals (tuning log: `plans/day1-events.md` "Tuning items for 0.5"; finding where we part
  from history: `Kursk pass targets.md` "Where we differ from history"). TOAW scenarios are an OOB lead, their numbers
  relative tuning (13 Tests, lines near 479-494).

### Where the 4X engine differs from AMBS (the user's later rules win)
- Casualty numbers: FL-9 (Kursk 05 Direct fire): "our casualties are just monopoly money level made up ... stop checking
  for casualties"; LS-9 and RT3-9 the same. So no tuning to loss totals, while AMBS balances by expected hits per shot.
- Balance: AMBS aims at even fights between point-bought sides; Kursk aims at the historical band with unequal sides.
- Floors: AMBS's 1/36 floor against physical penetration and line of sight in the engine.
- Scale: AMBS's small hand-set modifiers against the engine's values from physical data; AMBS's bookkeeping limit is for
  table play, the engine's limit is legibility (honest-mechanics).

## Related skills
borrow-from-games (the parts bin of mechanics), balance-of-power-method (few named causes, pressures not scripts),
combat-models (the maths of force ratios), toaw4-guide (the game and its editor), engine4x-design (where this is applied),
own-theories (claims from the book as theories with tests), counterfactual-testing (symmetric tests), solve-once, mod-docs,
ww2-eastern-front (Kursk OOB and pass targets), ww2-armour (the tactical numbers TOAW's equipment values are not),
atg-guide (another scenario construction set).
truth-tables (outcomes as states and recovery costs, not HP; collapse to composable terms)
