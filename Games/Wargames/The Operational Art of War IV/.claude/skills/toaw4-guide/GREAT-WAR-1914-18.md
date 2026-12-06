# "The Great War 1914 - 1918" (TOAW IV): what the scenario teaches

Read 2026-12-05 (agent toaw1) from the editor's XML save and Scenario Dump (`Dumps/`, made that night by Claude from the editor), with
`scripts/toawxml.py` (codes: DUMP-FORMAT.md). Read-only; the game was not opened. Numbers below come from the script runs unless a
briefing quote is given.

**Credit.** Designer: **Piero Falotti** (briefing: "Version 4.3", built from TOAW-3 3.0; thanks "for collaboration on 3.5-4.1" to
Daniel McBride, Polish map corrections Jan Skudlinski; map started from the "Gotterdammerung 1945" scenario). Sources named in the
briefing: Ellis and Cox, *The World War I Databook*, and the Nafziger collection. The briefing, event texts and OOB are the designer's
work: quoted briefly here, for study only. **Grade C** as a data source (designer-tuned, see "Data use").

## 1. Scale and frame
- 293 x 300 hexes, 87,900 cells, 800 named places; the world "cut" into theatres (West, East, Italy, Balkans, Middle East, Africa, Far
  East) on one map. Briefing: "ca 15 km/hex", but "I used the 15 Km per hex to represent 10Km hexes to further decrease movement
  ability", and "in Africa, Russia and Middle East, the scale is more 20Km/hex". So hex size is a movement lever, not a measurement.
- Full-week turns, 1 Aug 1914 to turn 280 (7 Dec 1919); briefing: "230-280 turns". Units: divisions (1,437 division-size units of 3,999;
  874 brigades, 418 corps and 409 army counters, the latter mostly HQs and army-level artillery).
- Two forces: Central Powers (force 1, moves first) and Entente. Each force carries many nations, told apart by name prefix and counter
  colour (GE, AH, OT, BUL; FR, BR, RU, IT, US, RUM, SER, BEL ...). The Bolshevik Red Army ("CCCP", 62 units) and the Finns sit in the
  **Central Powers** OOB, and the Whites in the Entente: TOAW has only two sides, so the Russian civil war is drawn on the side line.
- PBEM only by design: "P.O. is very dumb and not programmed very well! I encourage play by email only."

## 2. Force sizes, quality, schedule
Units per nation at start and arriving per year (by turn; `toawxml.py schedule`):

| Nation | On map at start | Divisions at start | Arrive T1-52 | T53-104 | T105-156 | T157-208 | T209+ | By event | Median proficiency at start |
|---|---|---|---|---|---|---|---|---|---|
| GE | 551 | 125 | 200 | 61 | 62 | 92 | 19 | 10 | 45 |
| RU | 268 | 116 | 179 | 72 | 52 | 15 | 4 | 14 | 30 |
| AH | 279 | 82 | 62 | 47 | 14 | 12 | 1 | 6 | 40 |
| FR | 185 | 79 | 111 | 70 | 20 | 20 | 2 | 1 | 40 |
| IT | 149 (neutral, zone-locked) | 34 | 52 | 45 | 29 | 15 | 2 | 1 | 40 |
| BR | 53 | 35 | 135 | 52 | 37 | 10 | 3 | 1 | 80 |
| OT | 161 | 63 | 31 | 25 | 40 | 20 | 6 | 1 | 40 |
| BUL | 30 | 0 | - | 32 | 1 | 2 | - | - | 40 |
| US | 0 | 0 | - | - | - | 26 | 32 | 1 | (60 at entry) |
| RUM | 45 (neutral) | 27 | - | - | - | - | - | - | 45 |
| CCCP (Reds) | 0 | 0 | - | - | - | 3 | - | 59 | (20-40) |

- Quality is the main national lever (division proficiency counts): BR 59 of 142 divisions at 80 (the regular BEF), RU 258 of 293 at 30,
  GE mostly 40-45 with Guards at 55-80, FR 35-45, US 60. Serbia 60 ("well trained ... after its recent victories in the 1913 Balkan War").
  Only 163 of 3,999 units are veteran; the rest are untried (manual p154: untried at a campaign's start).
- **Austria-Hungary starts tired:** 349 of 421 AH units at readiness 90, most others at 100: a standing handicap.
- **The Schlieffen tune:** 406 German units start with supply above 100 (295 at 150, 110 at 130), and German units at start hold 9,920
  trucks against France's 140. The briefing says so: "I resolved to artificially equip German forces with extra trucks and troops as well
  as to prove a shock bonus for the first few turns". France is told: "The first 7 turns of the game will be important".
- 101 "Minefield" units (naval mine belts as units), 281 Fixed Artillery counters (fortress belts: Liege, Namur, Antwerp, Verdun...).

## 3. How the designer builds a WWI front
- **Supply set low on purpose.** Both forces: stockpile 30, proficiency 40. Briefing: "I made the supply ability of all forces extremely
  low to simulate the low movement abilities of most armies and the static nature of warfare." Formations mostly at supply 15-20.
- **Slow movement:** movement bias 80 on both sides (default 100), the 15-km-as-10-km hex, roads removed in Russia and the Middle East.
- **Command friction:** communications 50 (CP) and 40 (Entente), below the manual's WWI norm of 75 (p44): support fire, AA and
  reorganisation suffer; the Entente more (allied armies of many nations).
- **Bloodier combat:** attrition divider 8 instead of 10 (losses x1.25); the only global lever off default. Max rounds 99, entrenchment,
  engineering and the other rate knobs at 100: trench war comes from low supply, low movement and the event engine, not from rate knobs.
- **Rail:** both sides get 100,000 rail capacity on turn 1 (events 5, 16): effectively unlimited. House rule caps the Middle East:
  "only one division or two brigades ... may use rail transport per turn". Sea lift: Entente 50,000 tons, Germany 15,000 (events 6, 12).
- **Replacements, the cleverest part.** Replacement pools are per force, but each nation fights with its own squad type, so each nation has
  its own stream inside the shared pool: RU 74 % of all "Rifle Squad (Musket)" (Entente rate 3,000/turn to turn 220), GE 87 % of "Rifle
  Squad" (CP 2,450/turn), IT 82 % of "Rifle Squad (Early)", FR and AH "Light Rifle Squad" (in different pools), US 51 % of "Heavy Rifle Squad"
  (from turn 210). The item names are **nation tags, not weapons** ("Musket" squads are Russian infantry). Begin/End windows script the
  industrial timeline: CP 88 of 108 replaced items and Entente 154 of 189 have windows (assault squads from turn 130, 77 mm guns from 52,
  trench mortars from 20; mounted rifles end at 200). The Red Guards fill from 180 to 2,000 men through their own item
  ("Reconnaissance Rifle Team", 10,000 a turn from turn 159), a private channel for one faction.
- **Exclusion zones** keep neutrals out: zone 2 (4,058 cells: Italy, also the Bulgarian hexes) is removed by event 75 on turn 43 ("ITALY
  DECLARES WAR ON AUSTRO-HUNGARY!"), zone 1 (725 cells, Rumania) by event 109 on turn 107. Bulgaria and the Ottomans are kept out by house
  rule, not by zone.
- **House rules** carry what the engine cannot: Plan XVII ("French units must attack on turn 1"), no German sea transport in the
  Mediterranean or Atlantic, one amphibious division per turn, "NO CAVALRY IS ALLOWED IN AFRICA", Italy surrenders if Milan falls.

## 4. The event engine (465 events)
Triggers: Turn 266, Event activated 115, Unit destroyed 30, occupies 41, Variable value 9, attacks 4. Mechanical families
(`toawxml.py events`): news only 150, supply 56, shock 54, weather 50, victory points 45, withdraw/disband 27, event variable 26, theater
option 25, event control 8, transport 5, recon 4, pestilence 4, scenario end 4, cease fire 2, exclusion zone 2, ownership 2, refugees 1.
29 events sit at turn 999 (after the last turn): **parked**, they fire only when an option or another event activates them.

By purpose (the families above sorted by what they are for; counts overlap where one event does two jobs):
| Purpose | Count | How |
|---|---|---|
| Calendar narrative | ~150 | news only; 53 of them are also triggers for other events, 12 bring units |
| Entries into war and neutrals | ~25 | turn-1 declarations carrying the real effects (event 7 "July 28th : Austria-Hungary declares war to Serbia" = Supply +60 for the CP); zone removals for Italy and Rumania; Japan, Bulgaria, Greece, Portugal, US by turn and units on event |
| Yearly offensives (theater options) | 25 options + their parked targets | below |
| Morale and surprise (shock) | 54 | turn-1 surprise (CP 160 and Entente 120 on turn 1, Entente 80 from turn 2, CP 140 on turn 4 with Hindenburg); winters (both 80 on turns 73, 125, 178); mutinies 1917 (France 90-95, chance 50 %); offensive bonuses and their resets |
| Economy and blockade | 56 supply | blockade -2 % steps (often chance 75 %), harvests and "great industrial output" +2..+5 (chance 50 %), famine -5 and -10, strikes 1919 |
| Russian revolution | 26 variable + 9 thresholds + 26 children of event 390 | below |
| Victory points | 45 | 34 chained from other events (naval losses, Bulgaria's collapse +10, Wilson +10), Zeppelin raid +1, Easter Rising +2 |
| Endings | 4 end + 6 end-victory | random armistice from Nov 1918 (turns 223-225, chance 10-20 %); Budapest falls = end; Metz falls -> "Germany accepts a negotiated Peace" (Entente victory, 2 turns later) |
| Weather | 50 | cool/warm fronts and storms by turn; the news strings on them are unrelated history ("Steel helmets are beeing introduced" is a Cool front): news text rides on whatever event fires that turn |
| One-offs | ~10 | Christmas Truce (Cease Fire turn 22, Open Fire turn 23), Spanish flu (pestilence 1-5 % from turn 200), refugees at Lille, parachutes 1919 (chance 40 %) |

**The yearly offensive (theater options).** Each spring each side is offered "Launch 1915 Offensive?" (event 78 for the CP, 81 for the
Entente; again for 1916-1919 and a second "II" offensive each summer). Choosing it fires a parked event: event 225 "Spies report Central
Power 1915 offensive to begin" = Shock 1 to 120 (turn range 3), then event 429 six turns later "Central Power Offensive slows down" = Shock
back to 100, and event 226 twenty turns later "Central Power forces learn lessons of their last attacks" = Supply +2. Bonuses grow by year:
120 (1915), 130 (1916-17), 180 for the 1918 "Kaiserslacht" (event 231, reset after 8 turns), Entente 160 in 1918-19. The enemy gets the
"Spies report" news: warning is part of the price. So the player picks *when* the year's big push happens, the designer fixes *how big*
and *how long*.

**The Russian revolution (the event engine variable).** The variable starts at 35 (event 13 on turn 1, whose news is about Belgium: the
designer reuses a turn-1 slot). Unrest adds to it: socialist conferences +5, "Russian population tired of war effort!" +10, the cold winter
of 1916-17 +20, "Severe unrest" +20 (turn 180), "Severe turmoil" +20 (turn 200). Battles move it: losing Warsaw, Grodno, Kovno, Riga,
Minsk or Odessa +5 each, Kiev +10; Russia taking Koenigsberg -10, Constantinople -10, Krakow, Danzig, Posen, Thorn, Breslau or Przemysl -5.
Thresholds: 40 Tsar takes command, 60 Rasputin murdered, **100 = revolution** (events 388-395). Event 390 "New Russian Governements vows to
continue war." is the hub of 26 children with delays: desertions (disband units, +30 turns), the second revolution (+38 turns, 21 Red units
enter), "Russian army dissolves completely." (+44 turns: the Russian army is withdrawn, 55 units enter). Briefing: "If Russia manages to be
successful and seize important objectives in East-Prussia or Silesia, it may well be that the Russian revolution is cancelled or delayed".
This is a pressure that resolves from causes, not a scripted date.

**Unit-destroyed VP for ships:** 30 Unit destroyed triggers (fleets and cruisers) chain to victory awards; v4.2 notes: "victory point
penalties added in the event engine for the loss of naval units". Event 408: the Koenigsberg sunk brings 4 units in Africa.

## 5. Tuning levers (per TOAW-TUNING.md: Kind R record, M mixed, J judgement)
| Lever | Value | Default | Reading | Kind |
|---|---|---|---|---|
| Attrition divider | 8 | 10 | losses x1.25: an attritional war | J |
| Max rounds per battle | 99 | 99 | untouched | - |
| Entrenchment, engineering, AAA, density, hex conversion, supply/readiness cost of movement | 100 | 100 | untouched: trenches come from elsewhere | - |
| Force supply stockpile | 30 / 30 | - | "extremely low" by statement | J |
| Force proficiency | 40 / 40 | - | equal; nations differ at unit level | J |
| Movement bias | 80 / 80 | 100 | slow armies | J |
| Communications | 50 CP / 40 Entente | 100 (WWI norm 75) | friction, worse for the coalition | J |
| Unit supply > 100 | 406 German units | 100 | the Schlieffen punch, briefing-stated | J |
| Readiness 90 | 349 AH units | 100 | Austria starts worn | J |
| Shock events | 54 | 100 | surprise, winters, mutinies, yearly offensives | J |
| Rail / sea capacity | 100,000 / 50,000 and 15,000 | - | rail unlimited; sea lift a CP handicap | M |
| Replacement rates and windows | see section 3 | 1-2 % default | nation streams via item types; tech timeline | M |
| VP map | 642 hexes, 1,948 VP; Berlin and Vienna 50, Paris, London, capitals 25 | - | what each side is paid to take | J |

## 6. What we learn (for the user's games)
Pointers go to `Projects/Our Games/4x Game Engine/plans/operational-layer.md` (headings only read): "Proposed shape", "Event-driven op
layer: schedules and interceptions", "Background battles for testing and counterfactuals".

1. **PROPOSAL: events as data, a trigger -> effect table with chance, delay and range.** Falotti's 465 rows do diplomacy, economy,
   morale and endings with ~40 effect kinds and no code. For the "Event-driven op layer" section: our schedule entries as rows of
   (trigger, condition, chance, delay, range, effect, value). *Fails when:* the logic needs state beyond one counter (TOAW has one global
   variable; Falotti spends it all on Russia), or events need to read the world continuously (then a pressure model, not rows, is right).
2. **PROPOSAL: pressure counters with thresholds instead of dates** (the Russian variable). Many counters (one per nation or
   question), fed by named causes (losses, cities taken, winters, conferences), each crossing a threshold opens a chain. Fits "You are the
   universe" and balance-of-power-method. *Fails when:* the inputs are so lumpy (a +20 winter, a +10 Kiev) that the outcome is set by a few
   events; check that causes are many and small, and run the counterfactual (no losses -> no revolution by 1919).
3. **PROPOSAL: theater options = the player buys timing, the designer fixes size.** A yearly option that converts into a bounded
   bonus (shock 120-180 for 4-8 turns), announced to the enemy, followed by a late lesson (+2 supply). For the operational layer: a
   commander's "offensive" decision as a resource with a warning cost, not a free toggle. *Fails when:* the bonus is a flat multiplier
   with no mechanism; ours should come from the causes (stockpiled shells, rested units, concentration), so the option is "stockpile and
   commit", and the bonus falls out of the stocks.
4. **PROPOSAL: supply points as places, and three supply layers** (stockpile 30, formation distribution 15-20, unit supply up to 150).
   For "Proposed shape": supply sources tied to named cities (35 per side here, including Moscow and Petrograd for the Reds' later use).
   *Fails when:* the three layers are tuned only to get static fronts; ours should come from transport capacity per route.
5. **PROPOSAL: replacement streams with begin/end windows** = the industrial timeline and equipment transitions as data (authorise a
   later item, it arrives as replacements; manual p140). *Fails when:* used as TOAW does, with item names as nation tags: our engine
   has nations, so a stream should belong to a nation and an item, never a fake item.
6. **PROPOSAL: objective tracks for the AI** (5 tracks per formation, switched by events: manual p136). For our op-AI: plans as
   ordered objective lists, swapped when a trigger fires (Plan XVII -> defence). *Fails when:* the AI is meant to reason; tracks are a
   script, Falotti himself calls his PO "very dumb" and wants PBEM.
7. **PROPOSAL: surprise and exhaustion as timed force-wide states** (turn-1 shock, winter 80, mutinies 90). Use the *timing* as the
   lesson (surprise lasts about 1-4 weeks, winter about 1 turn here, offensives lose punch in 4-8 weeks) and model the causes in ours.
   *Fails when:* treated as numbers: the values are judgement (Kind J), never data.
8. **Background battles for counterfactuals:** the scenario itself is a counterfactual machine (yearly options, a revolution from causes,
   random armistice). Its own counterfactuals to run in TOAW if the user wants: no German trucks, Russia wins in Prussia (revolution delayed?).

**Data use.** The OOB is a **lead, grade C**: which divisions, under which corps and armies, arriving when, from Ellis and Cox and Nafziger
via the designer. Cross-check every row against a historical source (wargame-design section 4) before use. Do not use: unit strengths
(15 km hexes drawn as 10 km, supply 150 for Schlieffen, AH readiness 90, nation-tag squad types: "Musket" squads are Russian riflemen),
proficiency (relative only, within this scenario), equipment stats (not in these files at all), dates of political events (many news
lines are pinned to unrelated mechanical events).

## 7. Odd or clever
- Bolsheviks in the Central Powers force; their supply points (Moscow, Petrograd) are CP supply points from the start.
- News strings ride on unrelated effects (weather fronts carry history), and one turn-1 event's news ("French troops are not allowed to
  enter Belgium!") carries the Russian variable's starting 35.
- 29 parked events at turn 999 as a subroutine library for options and chains.
- "debug" news strings as designer comments (events 11, 175: an Aleppo capture event disabled on turn 1, re-enabled on turn 200).
- The armistice is random (10-20 % a turn from turn 223) rather than fixed; Budapest's fall ends the game outright.
- Formation proficiency 15-20 for most formations against unit proficiency 30-45 (what the formation value does: manual p47, not read).
- Assigned above authorised for some items (CP "Rifle Squad (Musket)" 218,382 / 186,133): over-strength by design or slip.
