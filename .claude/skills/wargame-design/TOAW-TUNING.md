# TOAW IV - the numbers a scenario designer sets, how they are tuned for effect, what each tells

Sources: TOAW IV manual EBOOK (`Games/Wargames/The Operational Art of War IV/Manuals/`, printed page = PDF page):
unit characteristics 8.2 (p35-36), force and global settings 8.5 (p43-47), events (p134-135), "General Notes on
Scenario Creation" 18 (p150-157); `How to Edit the Equipment Database.pdf` (TOAW III era, 2007, still the editor's
logic). Read 2026-12-05 (worker wgd). Not yet checked against a real scenario dump (the game does not launch on
Claude's screen yet, toaw4-guide).

Columns: **Kind** = R record (usually history), M mixed (history bent to make the game work), J judgement (tuning).

## Unit level
| Number | What it does | How it is tuned for effect | Tell for intent | Kind | Page |
|---|---|---|---|---|---|
| Equipment assigned vs authorized | strength; authorized slots also receive replacements | manual: start below authorized unless at a war's very start; above authorized is rare | assigned/authorized = the designer's read of attrition before turn 1 | M | 154 |
| Equipment type in a slot | which database item | an empty authorized slot for a later model = a planned equipment transition (Korea: Sherman, Pershing, Patton) | the slot list shows the designer's timeline of re-equipment | R | 156 |
| Proficiency (0-100) | multiplies strength through morale and quality checks | the main quality lever between sides and between units | one unit above its peers of the same type = a judgement about that unit; a whole side shifted = a national quality assumption | J | 36 |
| Veteran / Untried | untried proficiency is revealed at first combat, up to 33 % relative off | manual: veterans mid-war, many untried at a campaign's start, reinforcements untried | Untried on purpose = the designer wants uncertainty in that unit's outcome | J | 36, 154 |
| Readiness (33-100) | fatigue and wear; caps through supply | low start = units that marched in or were just hit | a gap from 100 at turn 1 = a stated prior event | M | 36 |
| Unit supply (can exceed 100) | beans and bullets on hand | over 100 only for forward stockpiles at a war's start; drops to 100 on moving | over 100 mid-war = the designer buying an offensive's punch | J | 154, 157 |
| Deployment status, reserve orders | defending, entrenched, fortified; local or tactical reserve | set for units that historically reacted, since the attacker may move first | which reactions the designer judged historical | M | 154 |
| Loss tolerance per unit | how hard it pushes before breaking off | reasonable starts are asked for in final polish | a stubborn setting = a unit meant to hold | J | 152 |
| HQ command groups, support squads | HQ loss forces reorganising; support squads set supply distribution | "allows a Scenario designer to build a vulnerability"; two command groups advised | an army with no HQs (Israelis, Middle East 1973) = decentralised command modelled as structure | J | 155 |
| Icon colours, formation support level | cooperation between units (full, limited, none) | colours are command friction: allied contingents given other colours fight together badly | different colours inside one side = designed friction | J | 152-156 |
| Formation size | the programmed opponent (PO) uses at most about 12 line units well | over 12 makes the PO attack in echelons; "You may actually want this effect" | an overloaded formation may be a deliberate Soviet-style echelon | J | 152 |

## Force level (one value per side)
| Number | What it does | How it is tuned | Tell | Kind | Page |
|---|---|---|---|---|---|
| Supply stockpile / formation distribution efficiency / unit supply | three separate layers: what the side has, how well it moves it, what units hold | manual's own examples: West good/good/good; Soviet good stockpile, poor distribution (why offensives stalled, why echelons); Japan poor stockpile; Isandlwana good stock, poor distribution | the pattern across the three = the designer's model of that army's logistics doctrine | J | 157 |
| Force proficiency | turn length (proficiency checks end turns), reconstituted units | lower = shorter, more fragile turns | a side meant to act clumsily | J | 43 |
| Communications level (25-100) | artillery, air and AA support, reorganising | manual: 100 for WW2 on, 75 WWI, 50 or less before 1900 | off those norms = a deliberate command handicap | J | 44 |
| Shock level, air shock level (events) | multiplies strengths; changes movement cost, combat time, reorganising; air shock under 70 = no interception | surprise: set at the start, reset by a later event; "remember to restore to 100%" | the turn it is reset = the designer's length of surprise; a lasting value under 100 = a handicap the engine cannot express otherwise | J | 134-135 |
| Precision guided weapons, NBC, air refuelling | multipliers on whole equipment classes | era and doctrine | non-default = a technology claim | J | 43-44 |
| Loss intolerance (10-999 %) | victory points only, not combat | how much the side's politics cares about losses | high = the designer thinks losses decide this side's war | J | 44 |
| Pestilence (0-50 %) | equipment lost to disease each turn | rarely above 5 % | disease campaign intended | J | 44-45 |
| Movement bias (14-455 %), ZOC cost, retreat-from-combat scalar, overextended threshold | mobility and overrun ease | to get advances at the historical pace | non-default = the pace was tuned | J | 45 |

## Global (both sides)
| Number | Default | Effect | Note | Page |
|---|---|---|---|---|
| Attrition divider | 10 | losses divided by it (1 = x10, 100 = x0.1) | "Scenario designers who change this from the default should indicate the value used in their Scenario Briefing." | 45 |
| Max rounds per battle | 99 | caps turn burn | keep at least (highest shock - 70) / 10; "playtest for overall effect" | 45-46 |
| AAA lethality, engineering, entrenchment, hex conversion, density penalty, supply and readiness cost of movement, road divisor, naval attrition divider | 100 (road 1, naval 10) | scale one process each | every non-default value is a deliberate effect | 46-47 |

## Time, events and victory
- Reinforcements, withdrawals, replacements (1-2 % default: "reasonable, if uninspired"), replacement multipliers when a
  belligerent joins, theater recon (about 10 %), guerrilla level, supply radius and transport capacity events (p151, 156).
  Arrival turns are records bent to the turn length; a turn that differs from the record by more than a turn is a lead
  for tuning.
- Objectives and victory points are set on formation objectives only; loss penalties equal the total objective value
  (p153-154). Zero-value "tripwire" objectives stage reactions and meeting engagements for the PO (p153). VP values are
  the designer's purest statement of intent: what each side must do.

## Equipment database: why its numbers are not tactical stats
- Displayed "game value" = database value / 8 (aircraft / 2); tank defence = 5 + armour / 10; the tank's weight field
  holds something else (equipment guide, TOAW III).
- On tank armour: "Trying to figure units for the armor value seems pointless. Just fit it relatively into the pattern for
  the existing tanks using your own judgement." The guide's author cut the M4/76's anti-armour value from 16 to 10 by his
  estimate of 1944 ammunition. So equipment values are relative fits to a pattern, adjusted by a designer's judgement.
- Use them as **ratios inside TOAW** (which gun the designer thought better, by about how much), never as penetration,
  range or hit numbers for a tactical model (ww2-armour holds those).

## Reading a scenario for intent (checklist)
1. Get every number at once: the Scenario Dump (manual 18.1, 18.3; can run past 150 printed pages) or the editor.
2. Mark every global and force value that is not at its default: each is a deliberate effect; read the briefing for the
   designer's reason (the manual asks designers to state attrition divider and max rounds).
3. Per unit type, find the norm (most common proficiency, readiness, assigned share); list the units off the norm.
4. Find the events that change shock, supply, replacements or VP: the turn they fire is the designer's timeline.
5. Sort every number into R, M, J (columns above). R rows go to the OOB check (SKILL.md section 4); J rows become
   statements of intent ("the Soviet first line is meant to hold about N turns"), never data.
6. Fails when: a mod changed the equipment database or defaults (mod-docs: check the mod first); the designer's notes
   give a source for a value (then it is a sourced lead, not a judgement).
