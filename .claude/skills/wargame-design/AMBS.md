# AMBS - the user's own design book, section by section (summary in Claude's words)

Source: `Projects/Stuff I made/Advanced_Mecha_Battle_Simulator-1.pdf` (text beside it, 25 pages, about 10.8k words),
"AMBS, Advanced Mech Battle Simulator, Version 3 Rev. 8", by the user. Read in full 2026-12-05 (worker wgd). The PDF holds
no images, so the text lost no tables. Pages are the printed page numbers. Quotes only where a line carries a rule.

**Status of this source.** the user 2026-12-05: "this is an old book" and "(best? IDK)". Treat everything here as
**The user's practice at the time**, not proven best practice. He wrote it while still in school (p25), and flagged his own
doubts (below). Our 4X engine has moved past several of these rules (see SKILL.md, "Where the 4X engine differs").

## What the game is (p3-4)
A miniatures-agnostic tactical wargame for fast, evasive anime mecha fights, on hexes or squares. It deliberately drops
crunch such as limb damage to stay fast. "Special care was taken to manage the balance of the game" so roughly equal
forces are not lopsided "for unknown reasons". The rules give no objectives: those belong to the scenario designer.
Freeform: any rule may be changed if the whole group agrees (p4).

## Who designs (p3, p19)
The scenario designer is whoever builds the scenario: in a skirmish each player who builds a team and whoever made the
map are designers. A game master or umpire may run it in a role-playing style.

## Core resolution, in design terms (p4-9)
- I-go-you-go turns, but all effects (damage, removal) resolve at round end: a hit unit still acts this turn.
- 2 actions per unit (move, attack, save for a reaction, overwatch); reactions: dodge, parry, counter-attack.
- Contested d6 rolls: 1 always fails, 6 always succeeds; the designer may add contested actions (spotting) or declare
  actions uncontested for narrative.
- To hit = d6 + accuracy + MR difference against the target; a dodging target adds d6. Floor 1 in 36 per shot.
- Guided missiles hit automatically at a set value unless dodged; salvo rule: hits = missiles x (margin / 6), so many
  dice become one roll ("unless you can do it in 30 seconds or less, it is recommended not to" split defences, p8).
- Squads may share one tile and move in formation to speed play (p9).

## Unit design (p9-18)
- Two costs: labour (cost points) and resource (weight). Weight converts to thrust cost through the maneuver rating (MR).
- Recommended limits: a low-tech squad 500-1000 points, a mecha about 200 points and 100-200 weight (p9); weight limits
  keep units in the mecha theme ("lest units get too large or expensive for mecha theming").
- Armour: one whole-unit pool; standard, advanced, ultralight trade cost against weight; "It is generally good to limit
  scenario elements by weight so the various values don't scale too high" (p10).
- MR: a difference above 6 changes nothing, "so higher grade units are not always more desirable" (p11).
- Weapon types (guided, unguided, projectile, energy, melee, energy melee) differ only in the cost multipliers of
  damage, rate of fire, accuracy, range, ammo and weight: the type is a price profile (p13-16).
- Special equipment buys rule exceptions with points: focus device (rerolls, the "ace" stand-in), extra-action
  computer, slow-unit controller (a discount for labour mecha that "does not scale well", p17-18).
- Pilot points (an RPG currency worth about 1.25 cost), grunt skill -3..+3 (+0 average, -3 civilian, +3 ace) and command
  buffs are optional (p18-19). Skill changes need a narrative reason (a stolen prototype drops skill by two, p19).

### Note for Scenario Designers I (p10)
A rules loophole that breaks the theme: either run with it and let the theme change, or change the rule. Prices are
setting values: change the price of armour if your world armours differently.

### Note for Scenario Designers II (p12)
Designers may add special resistances, immunities or weapon types, but should not overcomplicate: "having nine types of
special countermeasures or armor types to protect against 20 combinations of various weapon types isn't worth it, as
bookkeeping just blew up to an unplayable level." Use a different system for that detail. Area weapons are fine to try;
remotes "didn't quite mesh with the game balance".

## Scenario design (p19-23)
- Start with a blank open map and two 5-unit, 500-point squads to learn the game.
- Scenario design = **team design** (what each side brings) + **map design** (the circumstances), and each side has a
  narrative reason for fighting.
- Mass battles: keep armour (or damage) such that basic weapons kill mass-production units in one burst; use squad rules
  and several units per tile; let one squad target a whole squad.
- Remotes, fuel and range limits are scenario rules and do not change point costs.
- **Balance (p20):** the 1/6 and 1/36 floors mean "if there are 36 units firing on one ace unit, the minimum shots that
  should hit are, on average, 1 per round"; a unit out of actions and countermeasures is hit on every 6th shot. Range is
  not a hard limit, so kiting never makes a unit safe.
- Skirmish setup: a team cost limit, a unit weight limit, optionally a team size limit; 500-1000 points, weight 100-200
  (50 for very early mecha); a game should start within 30-60 minutes.
- **Terrain (p20-23):** effects by point of contact or line of sight, or global. Terrain only affects units that use it.
  An advantage one side's units get from the map should be priced into their cost (a desert-capable unit, an aquatic unit
  with double movement); ignore this if all units respect terrain equally. Speed caps per movement type; scale tiles (a
  tile = 10 moves worked for him).
- **Modifier sizes (p21-22):** keep them on a 1-6 scale, "greater than + or -3 being a massive change"; combat terrain
  usually +-1 or +-2; movement x2, x3, /2, /3; multipliers are easier to grasp than counted flat bonuses; size a movement
  change against the scenario's normal units so the intended units feel it.
- Terrain types: basic, easy, rough, cover (defence only), fortification (accuracy), impassable, hostile.
- **Scenario events (p23):** weather by a d6 table every x rounds; triggered or random events (artillery, a nuclear
  strike, a superweapon). "When designing the map, consider whether the map is balanced. If the map is unbalanced,
  consider giving one side extra points or the ability to prepare variant units."

## Formulas (p24)
Cost = armour + weapons + moves + thrust; weight = armour + weapons + moves; MR cost modifier MR+1 (or 1/(|MR|+1) when
negative); thrust = modifier x weight; thrust cost = thrust/10; move cost = moves / modifier. Attack d6+MR+accuracy;
dodge and countermeasures d6+MR; hit when attack > dodge.

## His own doubts and what is old (p25 and internal)
- "Some of the things I am a little unsure about are the values for armor weight and cost, as well as the associated
  values for shields. I might produce errata once I playtest it further later." Weapon balance "I changed a lot over time".
- Released because "the design has crept way too much": feature creep is named as a risk.
- Never finished: operational campaign, maintenance, fuel, sorties, morale and breaks, campaign design, production,
  spotting, stealth, crits and malfunctions (cut because they "detracted from the game's theme", p13), remotes.
- Internal slips (Claude's reading, for errata, not judged): armour is 1 cost / 3 weight per point (p10) but the sample
  frame books 2 armour as 20/20 and Note I speaks of "10 cost and 10 weight per 1 armor"; the p16-17 datasheet drops ammo
  from the weapon yet keeps cost 59 and weight 94 ("10 + 5 + 2 + 12 = 59", "17x2 = 94"). (The frame cost 28 on p12 vs
  38 on p16 is not a slip: the MR changed from +2 to -1, which triples the move cost.)

## Sibling files (same folder, short)
- `Mecha Scenarios/Symmetric Warfare Test`: a mirror test setup (1000 points, 500 weight) with a **scale table that names
  each value in words** (armour 1 ultralight .. 10 heavy; MR -5 slow .. +5 fast, 0 "average for begining of the mech age";
  moves 2 walking .. 30 supersonic; accuracy -10 "blind man driving" .. 10 smart gun; "Damage 5 = 1 shot one kill").
- `Mecha Scenarios/Combined Arms Testing/`: one grunt frame with loadout variants and a squad layout: test variants
  against a fixed base.
- `AMBS Operational Rules/Operational Rules Overview`: plan to lift the tactical rules to company-to-division scale by
  averaging squad stats, fighting 1-D duels to elimination for odds, a retreat roll, frontage, and a casualty table.
