# TOAW IV scenario files: the XML game file (.gam) and the Scenario Dump (.txt), decoded

Made 2026-12-05 (agent toaw1) from "The Great War 1914 - 1918" (v4.1 editor, scenario version field 151): `Dumps/Great War 1914-18.gam`
(File > Save Game(XML) As...) and `Dumps/Great War 1914-18 dump.txt` (File > Dump Scenario As...). Reader: `scripts/toawxml.py`.
**Method:** the dump spells values out in words, the XML holds codes. Units and events are in the same order in both files (3,999 units
and 465 events matched one to one, zero name mismatches), so each code was read off by cross-tabulating it against the dump's words.
Source column: **dump** = matched against the dump on every row; **manual pN** = TOAW IV manual EBOOK page; **PROBABLE** = a fit on
counts, not proven; **unknown** = not decoded. One scenario only: a code seen here may have values this scenario never uses.

## General rules (they bite)
- **XML references are 0-based, the dump shows 1-based**: a unit reference in an event is `(force-1)*10000 + (unit ID-1)`; Cancel / Enable /
  Theater Option targets are `VALUE+1`; a timer event's `TURN` is turn-1. Exceptions: an event's `CONTINGENCY` (trigger event) and a
  unit's `ENTRY` are shown as stored. (dump, all 465 events)
- **The XML keeps stale fields.** An event keeps old VALUE/TURN/CONTINGENCY/X,Y from earlier edits; the dump prints only the fields the
  trigger and effect use. `X=46 Y=21` is this scenario's unused default location. Read a field only if the trigger or effect uses it.
- **The game calendar has no 29 February**: turn 119 = 5 Nov 1916 in the dump, 4 Nov on a real calendar. (dump)
- **What the XML lacks**: equipment stats (they are in the equipment database, neither file); most of the replacement table (the XML
  REPLACEMENTS lists only the 8 items with stock on hand; Rate/Begin/End for all ~300 items is only in the dump); the dump's computed unit
  strengths (AT, AP, AA, defence, movement, weight).

## Dump layout (line numbers for this file)
| Section | Line | Content |
|---|---|---|
| Scenario Information / Header | 1, 5 | title, version, briefing text, the three outcome texts (win / lose / draw) |
| Calendar Information | 199 | turn length, first turn date, last turn (number and date) |
| Environment Information | 204 | scale, climate area, precipitation, temperature |
| Events | 207 | per event: `Event: N, news`, then Trigger (or `Trigger turn: N (date)`), Effect, Value, Delay, `Turn range = a...b`, `Delay range`, `Probability N%`, `location x,y (place) Radius: r`, `Trigger Event N (news)`, `Affected Event N (news)`, `Resulting climate area temperatures` |
| Valued Objectives | after the last event | every VP hex: `x,y (place), Value:v` (642 here) |
| Supply Points | 3274 | `Force: x,y (place)` |
| Force (one per side) | 3346, 60458 | force proficiency and supply; then per formation: proficiency, supply, support scope, orders and emphasis, objectives (track 1 only); per unit: `Unit:name,formation (formation ID-1)`, `Enters: x,y event:N` or `turn N`, or `Location: x,y`; type, size and weight, proficiency and untried/veteran, readiness, supply, the five computed strengths, movement, `Reconstitute? Yes/No/Fixed x,y`, equipment lines `name:assigned/authorised` |
| Inventory and Replacements | 57547, 117761 | every equipment item of the database era: Assigned, On Hand, Rate, Begin, End |
| Complete Equipment Inventory | 57657, 117952 | totals per item over the whole OOB (includes units that may never enter) |
| Deployment | 57833, 118169 | `units at x=,y=:` stacks; then reinforcement lines `formation, unit enters at x,y on turn N / on event N` |

## XML elements and attributes
### GAME / HEADER, SECURITY, CALENDAR, ENVIRONMENT, WEATHERZONES
| Attribute | Meaning | Source |
|---|---|---|
| HEADER version | scenario version level (151) | dump |
| HEADER fileType, firstPlayer | file type code (2); first force to move, 0-based (0 = Central Powers) | manual p111 (First Force); fileType unknown |
| HEADER name, forceName1, forceName2 | title; force names | dump |
| HEADER/description, outcomesWin/Lose/Draw | briefing; victory texts (Win = force 1 wins) | dump |
| SECURITY CDRequired, pbem, exeChecksum | copy/PBEM flags; checksum | unknown (not game data) |
| CALENDAR turnLength | 0 six hours, 1 half day, 2 day, 3 half week, **4 full week** | manual p132 order; 4 = dump |
| (as it was (toaw2, 2026-12-05)) CALENDAR startDay, startMonth, startYear | 0-based day and month; **shown year = startYear+1** (1913 -> 1914) | dump (one scenario: treat the +1 as observed) |
| CALENDAR startDay, startMonth, startYear | 0-based day and month; **shown year = startYear+1**: Great War 1913/7/0 = 1 Aug 1914, "Home Before The Leaves Fall 1914 T4.1" 1913/7/1 = 2 Aug 1914 (its dump l.73) | dump, **two scenarios** (coordinator 2026-12-05) |
| (as it was (toaw2, 2026-12-05)) CALENDAR currentTurn, finalTurn | 0-based (finalTurn 279 = last turn 280) | dump |
| CALENDAR currentTurn, finalTurn | 0-based (finalTurn 279 = last turn 280; Home Before The Leaves Fall 49 = 50); turnLength 2 = full day there | dump, two scenarios |
| ENVIRONMENT scale | map scale code, 3 = 15 km | dump |
| ENVIRONMENT precipitation, temperature, zone | 1 = moderate; 5 = temperate; 0 = northern climate area | dump; order manual p132 (Heavy, Moderate, Light, Occasional, None) |
| ENVIRONMENT boundary1, boundary2 | weather-zone boundary rows (101, 202 on a 300-row map: three zones) | manual p132 (zones by north-south size); PROBABLE |
| ZONE ID, precipitation, temperature, visibility, deltaT, direction, olddeltaT, olddirection, nextClouds | per weather zone state; temperature 5/6/7 north to south | manual p132; the drift fields unknown |

### FORCEVARIABLES/FORCE (one per side) and OOB/FORCE
| Attribute | Meaning | Source |
|---|---|---|
| OOB/FORCE NAME, proficiency, supply, flag | force name, force proficiency (40), **force supply stockpile** (30), flag image | dump ("Proficiency:40% Supply Level:30%") |
| forceMoveBias | movement bias % (80 both; default 100) | manual p45 |
| forceCommunication | communications level (CP 50, Entente 40; manual norm WWI 75) | manual p44 |
| forceLossIntolerance, forcePestilence, ZOCCost, RFCScalar | loss intolerance %, pestilence %, ZOC cost scalar, retreat-from-combat scalar | manual p44-45 |
| roadSupplyRadius | road supply radius (4 = default) | manual p135 (event Supply Radius) |
| globalRailcap*/Aircap*/Seacap* Initial/Current/Last | rail, air, sea transport capacity (0 here: set by turn-1 events instead) | manual p135, p138 |
| globalRecce, globalGuerillas | theater recon, guerrilla level | manual p135 |
| globalRailRepair, globalRailDestruction | rail hexes repaired per turn, % chance to cut enemy rail | manual p135 |
| globalHandicap, globalAirHandicap | shock and air shock level % (100) | manual p135 (Shock Level) PROBABLE |
| forceNBCReadiness, forcePGWMultiplier, forceElectronicSupport, forceAirRefuel, forceNightProficiency | force-wide technology levels (Modify Current Force) | manual p43-44; EDITOR-MENUS.md |
| reconstitutionPointX/Y/Value | force re-entry point (999 = none) | manual p140 |
| chemicals*, nukes* | chemical / nuclear release and counts | manual p135 |
| newReinforcements, interdiction, microUnitIcon, iconTints, victoryModifications, externalPOBias, currentTrack, extendedSupply, navalCriticalScalar, recentAirLosses | display options, PO bias and active objective track (0-based), state counters | names only; values unknown |

### VARIABLES (global, both sides)
scenarioIsOver, ceaseFire, eventEngineVariable (0 at start), riversAlongEdges, **attritionDivider 8** (default 10), maxRoundsPerBattle 99,
AAALethalityRate, engineeringRate, hexConversionRate, entrenchmentRate, combatDensityRate, supplyMovementRate, supplyReadinessRate (all 100),
roadCost 1, navalAttritionDivider 10, newMudRulesScalar 100. Meanings and defaults: manual p45-47, wargame-design TOAW-TUNING.md.

### MAP, CELL, PLACE
| Item | Meaning | Source |
|---|---|---|
| MAP maxx, maxy (offsetx/y, minx/y, version) | map 0..292 x 0..299 = 293 x 300 hexes | count of CELLs |
| CELL loc | "x,y" | - |
| CELL b | 48 values after a leading "/" | see below |
| b slot 44 | **victory points of the hex** | dump: 642 non-zero cells = 642 Valued Objectives, values equal (Berlin 50) |
| b slot 41 | **exclusion zones**: bit 8 = zone 1, bit 16 = zone 2; bit 1 unknown | events: Remove zone 2 at Italy's entry (Milan, Rome = 16), Remove zone 1 at Rumania's (Bucharest = 8) |
| (as it was (toaw2, 2026-12-05)) b slots 0-37 | terrain and feature layers, each a 6-bit mask of hex sides or sectors (63 = whole hex; 64 occurs too); values 9/18/36 = opposite sides = linear features (roads, rails, rivers PROBABLE) | value pattern; which layer is which: unknown (needs the editor palette order) |
| b slots 0-37 (toaw2) | one layer per slot; value = 6-bit mask of the hex's six sectors or sides (63 = whole hex) plus **64 = a centre dot** (a small town or point feature: 14 has 675 cells = 64); linear layers use opposite-side pairs 9/18/36. Names per slot in the next table. Slot 37 is not a mask (values 3-100) | value counts over 87,900 cells |


| b slots 38, 39, 40, 42, 43, 45 | 42 is 12 everywhere; 40 always set (48, 52, 56...); 38/39 bit sets; 45 values 10-199 on 51 cells (entrenchment or distance PROBABLE: manual p118 per-hex Distance and Entrenchment) | unknown |
| PLACE ID, loc, name | named place (800) | dump |

**CELL slot names** (toaw2 2026-12-05, from one script over the Great War: slot counts, the slots set at 37 named PLACEs, and the share of
cells per region box; `toawxml.py map` prints them). Grades: **probable** = two or more independent fits; **possible** = one fit; none is
**proven** (that needs one painted test hex per terrain in the editor). Tile-sheet names from `Graphics/tiles_<name>.png`.
| Slot | Cells (=63) | Name | Evidence | Grade |
|---|---|---|---|---|
| 0 | 377 (0) | unknown point feature (values 1, 2, 64) | Verdun 1 | unknown |
| 1 | 17,667 (14,152) | desert / arid | Sahara box 67 %, Arabia 42 %; 63 at Mosul, Jerusalem, Damascus, Medina, Mecca, Tiflis | probable |
| 2 | 6,193 (4,480) | second desert kind (sandy or rocky) | Arabia box 38 %, not in Europe | possible |
| 3, 4 | 1,177, 705 | desert-region extras (badlands, escarpment?) | Arabia box 8 % | unknown |
| 5 | 16,439 (8,751) | hills (rough) | Alps box 90 %; 63 at Innsbruck, Sarajevo, Bastogne (Ardennes), Roma, Belfort | probable |
| 6 | 5,462 (1,657) | mountains | Alps box 76 %; 63 at Innsbruck (with 5) | probable |
| 7 | 871 (63) | high mountain / impassable | Alps box 38 %, rare elsewhere | possible |
| 8 | 1,590 (398) | marsh | Pripet box 32 %, nowhere else above 8 % | probable |
| 9 | 465 (79) | flooded marsh or swamp | Pripet box 10 % | possible |
| 10 | 561 (561) | whole-hex water kind (lake or deep water?) | always 63 | unknown |
| 11 | 13,772 (13,772) | open water (sea), whole hexes only | 13 % of the Arabia box (Red Sea, Gulf), 11 % Sahara box (Mediterranean); never on a city | probable |
| 12 | 4,480 (935) | cultivated (farmland, irrigated) | N. France box 37 %, Hungary 17 %; Cairo 51, Baghdad 62, Warszawa 62, Berlin 15 | probable |
| 14 | 954 (6; 64 x 675) | urban, town in centre (64) or city sectors | 64 at Sedan, Bastogne, Malta, Mosul, Jerusalem, Lemberg; 63 at Paris, London | probable (urban; light vs ruined unknown) |
| 15 | 230 (2; 64 x 166) | second urban kind (as 14) | 64 at Köln, Budapest, Tiflis, Odessa, Lemberg; 63 at Paris, London | probable (urban) |
| 22 | 7,516 (0) | river (hex sides) | Sedan 62 and Verdun 9 (Meuse), Strassburg 22 (Rhine), Budapest 21 (Danube), Gorz 4; Pripet 25 %, Alps 23 % | probable |
| 23 | 2,034 (1) | major river or canal (hex sides) | Köln 9 (Rhine), Kiev 5 (Dnieper), Baghdad 5 (Tigris), Berlin 5, Moskva 40 | possible (major river vs canal open) |
| 24 | 400 (44) | unknown (mixed linear and whole) | N. France box 11 % | unknown |
| 27, 28 | 6,603, 10,170 | forest (two kinds) | N. Russia forest box 18 % / 19 %, Pripet 33 % / 12 %, N. France 15 % / 23 % | probable (forest; which kind unknown) |
| 30 | 150 (140) | fortified (fortress hex) | 63 at Belfort; 150 cells only | possible |
| 31, 33 | 8,630, 8,087 | road and railroad (one each; which is which unknown) | opposite-side pairs 9/18/36 dominate; at nearly every city; N. France 45 % / 39 %, Hungary 31 / 30, Alps 17 / 18; Medina has 33 only (Hejaz railway terminus) but Mecca (no railway) has both | probable (road + rail) |
| 32 | 73 (3) | heavy urban (big-city sectors) | Berlin 63, London 63, Paris 61, Petrograd 47, Cairo 41, Moskva 31, Kiev 18 | probable |
| 35, 36 | 1,830, 7,346 (0) | coastal or shallow water sectors (never whole) | Venezia 61 / 43 (lagoon), Odessa 59 / 61, Lake Constance 32 / 32, Malta 36 = 62; Arabia box 11 % (36) | probable (water partial) |
| 37 | 688 | **not a mask**: a value 3-100 (100 at Cairo, Odessa, Lemberg, Brest-Litovsk, Medina; 80 Innsbruck; 50 Jerusalem, Damascus) | values | unknown |
| 13, 16-21, 25, 26, 29, 34 | 77, 1, 1, 1,432, 583, 1,625, 707, 39, 901, 1,708, 314 | not named (19-21, 25, 34 linear: more line features, e.g. improved road, damaged rail, escarpment, fortified line; 18, 29 whole-hex: more surface types) | counts only | unknown |
The first test's "11 = deep water" stays open between 10 and 11 (both whole-hex only); 32 = heavy urban, 14/15 = urban edges, 5 = hills,
6 = mountains hold. The exe's tile-name list (`tiles_misc, tiles_c_forest, tiles_h_urban, ...` at offset 15,204,712) is a string pool,
not the slot order (it does not fit slots 5, 6, 32).


### OOB: FORMATION, OBJECTIVES, UNIT, EQUIPMENT
| Attribute | Meaning | Source |
|---|---|---|
| FORMATION ID, NAME | formation; dump shows ID-1 in brackets | dump |
| FORMATION PROFICIENCY, SUPPLY | formation proficiency %, formation supply distribution % | dump |
| FORMATION SUPPORTSCOPE, ORDERS, EMPHASIS | support scope (Internal / Army / Free / Force); orders (Attack, Static, Garrison, Independent, Defend, Hold); loss emphasis | dump (words in both) |
| FORMATION ENTRYTURN | formation's arrival turn (383 of 757 set) | name; PROBABLE |
| FORMATION_UNASSIGNED | holder for units without a formation (one per force) | structure |
| OBJECTIVES TRACK, OBJECTIVE ID, DESCRIPTION, X, Y | PO objective tracks 1-5 per formation; the dump prints track 1 | dump; manual p111 (Objective Tracks) |
| UNIT ID, NAME | unit; IDs restart per force (1..2000) | dump |
| UNIT ICON, SIZE, EXPERIENCE | type (from icon), size, untried/veteran | dump (words in both) |
| UNIT PROFICIENCY, READINESS, SUPPLY | % values; supply may exceed 100 | dump |
| UNIT X, Y | location of a unit on the map at start | dump `Location:` |
| UNIT STATUS | 1 = reinforcement by turn, 2 = reinforcement by event; on map: 5 = forts (Fixed and Coastal Artillery, PROBABLE Fortified), 8 = field units (PROBABLE Mobile or Defending), 3 and 4 rare, unknown | dump (`Enters ... turn/event`); deployment names PROBABLE |
| UNIT ENTRY | arrival turn (STATUS 1) or event number (STATUS 2), shown as stored; stale on units already on the map | dump |
| UNIT GOINGTOX/Y | first objective / destination of reinforcements | value match with objectives PROBABLE |
| UNIT CHARACTERISTICS (hex) | bit 0x1 = veteran; 0x8 = on the map at start; **0x20000000 clear = Reconstitute Yes; 0x80000000 set = Reconstitute No; otherwise Fixed** (at track 1's first objective); bits 0x2000-0x40000 unknown | dump (exact on all 3,999) |
| UNIT CHARACTERISTICS2 | one unit only | unknown |
| UNIT REPLACEMENTPRIORITY | 0-5 (manual: Very High 100 %, High 80 %...); order of codes | manual p140; code order unknown |
| UNIT COLOR, ICONID | counter colour scheme (nation: GE 108, RU 18, AH 61, FR 26, IT 74, OT 99); alternate icon | dump name prefixes; manual p152-156 (colours = cooperation) |
| UNIT EMPHASIS | loss emphasis (all "Limit Losses") | dump |
| UNIT NEXT | next unit in the same hex (777 set, all on-map units) | structure PROBABLE |
| EQUIPMENT ID, NAME, NUMBER, MAX, DAMAGE | TO&E line: line ID, item, assigned, authorised, damaged count | dump (`name:NUMBER/MAX`) |
| (toaw2) EQUIPMENT ID vs the database | ID is the line number in the unit, not the item; the item is found **by NAME** in the scenario's database (353 of 353 names; non-ASCII names need un-mojibaking) | EQUIPMENT-FORMAT.md section 2 |

### EVENTS/EVENT (manual 17.9, p133-139)
| Attribute | Meaning | Source |
|---|---|---|
| ID, NEWS | event number; news string ("debug ..." = designer comment, not shown) | dump; manual p138 |
| TRIGGER | Turn, Event activated, Unit destroyed, 1/2 occupies, 1/2 attacks, Variable value (others in the manual) | dump |
| EFFECT | the effect word as the dump prints it (42 kinds here) | dump |
| TURN | Turn trigger: turn-1 (**998 = turn 999, after the last turn: an event parked until something activates it**); other triggers: the delay in turns | dump |
| VARIABLE | turn range (or delay range) length: fires at a random turn in TURN+1 ... TURN+1+VARIABLE | dump |
| CONTINGENCY | trigger event (Event activated), shown as stored | dump |
| VALUE | effect value (shock %, supply %, VP, transport tons) or trigger value (Variable value threshold); unit ref `(force-1)*10000+ID-1`; event ref ID-1 | dump |
| X, Y | location for occupies/attacks triggers and refugee/ownership/supply-point effects (radius in VALUE) | dump |
| CHANCE | probability %, absent = 100 | dump |

### SUPPLIES, REPLACEMENTS
| Attribute | Meaning | Source |
|---|---|---|
| SUPPLIES/FORCE/NODE ID, node, x, y, supply | a supply point (35 per side); node = 0-based index; supply 0 here | dump `Supply Points` |
| (as it was (toaw2, 2026-12-05)) REPLACEMENTS/FORCE/NODE ID, available, rate, start, end, inventory | an item with stock: ID = equipment database ID; available = On Hand; rate per turn; start and end 0-based (999 = 1000 = open) | dump (8 of 8 rows) |
| REPLACEMENTS/FORCE/NODE ID, available, rate, start, end, inventory | an item with stock: **ID = equipment database index + 1** (ITEM_n of the .eqp is n = ID-1); available = On Hand; rate per turn; start and end 0-based (999 = 1000 = open) | PROVEN 6 of 6 printable rows with the .eqp (ID 32 = ITEM_31 Reconnaissance Rifle Team...); 2 rate-0 rows not in the dump. EQUIPMENT-FORMAT.md section 2 |

## Coverage (2026-12-05)
About 150 distinct attributes. Decoded and checked against the dump: 63. Decoded from the manual or by name, not checked: 47.
PROBABLE: 12. Unknown: 28 (most FORCEVARIABLES display/state fields, CHARACTERISTICS bits 13-18, CELL slots 0-40 and 42-43 by name, slot 45,
STATUS 3/4, SECURITY). Next step for the map: paint one test hex per terrain type in a scratch scenario and save it as XML (needs the game).

## Terrain graphics in the install (the user 2026-12-05: "you can actually go look at all the tiles in the game folder")
- `.../The Operational Art of War IV/Graphics/` (2,051 files): one tile sheet per terrain layer: 2D `tiles_<name>.png` (510x352) and
  3D `D3_tiles_<name>.BMP` (1010x336), plus backgrounds `bk_<name>.bmp`. Names: arid, badlands, canal, major_canal, c/d/m/t_forest
  (forest kinds), damaged_railroad, d_water / s_water / dc_ / sc_ / sl_water, dry_river, escarpment, major_escarpment, floodedmarsh,
  fortifiedline, frozen, h/l_cultivated, hills, plateau, h/l_urban, rh/rl_urban (ruined), impassable, improvedroad, road, railroad,
  river, major_river, marsh, misc, mountainous, mud, rocky, sandy, r_sandy, snow (+ "ALTERNATIVE FOR DESERT SCENARIOS", damaged-bridge
  and snow variants). About 38-40 base layers = CELL slots 0-37 (PROBABLE: one slot per layer; value = the 6-bit hex-side/sector mask
  that picks the tile from the sheet). Equipment icons: `i<5-digit id><view>.BMP`, views g / o / t / y (~384 each).
- `.../Graphics Override/` (2,616 files): one folder per scenario with its own tiles and icons (e.g. "Forgotten Battles - Lodz 1914").
- To name each slot: match slots to known hexes (sea = water, capitals = urban, the Alps = mountains), or read the editor's terrain
  palette order (it likely follows the slot order); no game run needed for the first.
- First slot test (Claude, 2026-12-05, known places; PROBABLE, not proven): slot 32 = 63 at Paris, London, Berlin, Milano and set on only
  73 cells in all -> heavy urban (big cities); slots 14/15 set around those cities with partial masks -> light urban / city edges;
  slot 5 = 63 at Sarajevo and Innsbruck, slot 6 also 63 at Innsbruck (the Alps) -> hills and mountains; slot 11 = 63 on all of its
  13,772 cells (never partial) -> a whole-hex layer, likely deep water. Counts per slot (cells set / cells = 63) are in the session's
  probe; method: one script over PLACE locs + CELL b. Next: sea hexes, a river line, a rail line, a marsh, to name the rest.
