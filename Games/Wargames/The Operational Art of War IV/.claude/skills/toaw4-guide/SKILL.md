---
name: toaw4-guide
description: "Starter guide to The Operational Art of War IV, operational hex wargame and scenario editor. Use when playing or learning TOAW, or asking how a rule, screen or the editor works."
keywords: "matrix, slitherine, series, begun, norm, koger, operational-level, covering, century, warfare, units, built, individual, equipment, proficiency, readiness, supply, combat, rounds, player-turn, median-round, turn, advance, battlefield, time, stamps, variable, initiative, programmed, opponent, elmer, database, key, commands, page, map, manual, extra, guides, what's, new, assist, primer, editing, recolouring"
---

# The Operational Art of War IV - starter guide

Status 2026-11-03: installed version **4.1** (readme 4.1.0.40) - update notes override the manual: read
**SOURCES.md** (source-triage: which document for what, read order). **COMMANDS.md** = keys, screens, menus,
options and the danger list from the manual (not yet checked in game). Not played yet.

**Launch on Claude's virtual screen: WORKS (2026-12-05).** The AutoPlay Media Studio launcher (autorun.exe, "Gamemenu")
draws pure black on Xephyr, so skip it: `bgplay.py steam 792660 --env ~/.cache/game-ui/toaw-direct.sh`. The wrapper is the last
word of the steam-env line, so `env` runs it with Steam's command as arguments; it swaps `.../autorun.exe` for `.../Opart 4.exe`
and execs. The user's Steam settings are untouched (the usual bgplay launch option only). Window "The Operational Art of War",
1400x874 at +4+36 on :5 (WineD3D, llvmpipe + VirtualGL). The user: "Oh yeah we had to do some shenanigans to get it to work."
Running `proton run` or the prefix's wine outside Steam's runtime fails (exit 1; fontconfig "out of memory").
Old status, as it was: **NOT WORKING YET (2026-11-03).** Steam launch option set (game-ui recipe).
`bgplay.py steam 792660` (GPU and `--nogpu`) brings up the Game Menu launcher (autorun.exe, 900x550 at
506,225, plus hidden "Debug" and "Steam" windows) but the screen grab of it is pure black; the user saw the launcher
pop up and close several times (my relaunches). Running `Opart 4.exe` directly with `proton run` exited with
code 1 at once. Next: ask the user where he saw it (the Claude game screen window or his desktop); try the launcher
with `BGPLAY_VGL=egl`, and a Proton log (`PROTON_LOG=1`); try `proton run` with the Steam runtime env.

## Graphics
Terrain tile sheets (one per terrain layer) and equipment icons are in the install's `Graphics/`, per-scenario art in
`Graphics Override/` (the user 2026-12-05). Names and the slot link: DUMP-FORMAT.md, "Terrain graphics".

## Data formats and checks
`EQUIPMENT-FORMAT.md`: how equipment is stored (each scenario carries its own 5,000-item database), joined (XML lines by NAME,
replacements by index+1) and how it breaks. `GREAT-WAR-OOB-CHECK.md`: the Great War's Aug 1914 armies vs the offline Wikipedia
(70 % match, fudges listed). Reader: `scripts/toawxml.py` (summary, units, events, map with slot names, equipment, eqp, schedule, replacements).

## Editor menus
`EDITOR-MENUS.md`: every top-left menu item of the Scenario Editor (seen in game 2026-12-05), what it does, page, danger.
For data: File > Save Game(XML) As... (whole scenario as XML) and Dump Scenario As... (text dump).

## Files here (SOURCES.md rates them; Whatsnew 4.1 and the 4.1 readme copied from the install 2026-11-03) (all in `Manuals/` since the user's reorganisation; mod scenarios in `Modded Scenarios/`)

- **Scenario data (2026-12-05):** `DUMP-FORMAT.md` (the .gam XML and the Scenario Dump decoded, code by code, with sources), `scripts/toawxml.py` (summary, units, events, map, equipment, schedule, replacements; iterparse), `GREAT-WAR-1914-18.md` (Falotti's Great War scenario read for design: event engine, levers, lessons; dumps in `Dumps/`).
- `Operational Art of War manual EBOOK.pdf` (176 pages, bookmarked, PDF page = printed page) and
  its `.txt`: **the TOAW IV manual, the main source**. `... TO PRINT.pdf` is damaged (no trailer,
  pdfinfo fails): use the EBOOK.
- `Whatsnew 4.0.docx` (text in `Whatsnew 4.0.txt`): changes in 4.0 that **override the manual**,
  plus appendices on naval combat, repair, sea interdiction, naval spotting, splitting TO&E lines
  and the equipment.nqp file.
- `KeyCommands.txt`: every hotkey (below are the main ones).
- Editor guides: `How to Edit the Equipment Database.pdf`, `Elmer Assist Primer.pdf` (letting the
  AI deploy and move your units), `ScenarioBMP-HowTo.pdf`, `Recoloring the Unit Counters.pdf`,
  `Equipment List.rtf` (the equipment database, 11 MB).
- Older: `TOAW3-Manual-[EBOOK].pdf` and `TOAW3 Scenario Descriptions` (many scenarios carry over).
  `Matrix_Catalog.pdf` and `Revised Catalogue sep14.pdf` are Matrix product catalogues (adverts).

## What it is (Claude's summary)

A general engine for operational warfare from WWI to modern and hypothetical wars: hexes of 2.5 to
50 km, turns of six hours to a week, units from a few vehicles to a corps. Each unit is a list of
real equipment (squads, guns, tanks, aircraft) with proficiency, readiness and supply; formations
cooperate badly with strangers; pushing troops tires them. Air, land and sea all exist, land and
sea in most detail. Hundreds of scenarios plus the same editor the designers use, with a large
equipment database and a programmed opponent (PO).

## The turn (sections 9-14)

Automatic bookkeeping (reinforcements, supply, readiness, events), then the phasing player gives
orders, then combat is resolved. Its signature: **combat uses up time**. Each battle is fought in
tactical rounds; a player-turn is ten rounds. In TOAW IV, after the combats the turn advances to
the round of the **median** combat (earlier versions used the longest one, so one stubborn fight
could "burn" the whole turn). Every unit's remaining movement is capped by the rounds left (round 7
leaves at most 30%). A battle that runs long leaves a **battlefield time stamp** on its hex: units
entering it or fighting there start from that later round. So: plan attacks to finish quickly,
mass for decisive odds, and do moves that matter before risky attacks. Variable initiative
(10.1) and loss-limit settings per unit (L key: how hard to push) shape every attack. Victory
(15) is by victory points from objectives and scenario events.

## Main keys (Manuals/KeyCommands.txt)

E end turn (only with the user's go), P combat planner, O order of battle, U unit report,
F formation dialog, D dig in, T tactical reserve, L loss limit (Shift-L the whole stack),
Z undo, M remaining movement/strength, Space hide units to read terrain, I range circles,
N/- next/previous unit, F12 Elmer deployment mode (Shift-F12 Elmer moves your units), F9 quick
save. Menu Delay 1 = "classic" right-click menus; other values = right-click moves or attacks.

## Manual map (pages)

Starting the game and options 8-19, interface 21-26, displays and menus 27-33, game definitions
and unit characteristics 34-48 (equipment 40, force 42, formation 47), the turn 49-62
(bookkeeping 50), orders 63-71 (initiative 63, control panel 64, attack planning 69), movement
72-78 (rail, sea, air, airborne, PO assist 77), engineering 79, **combat 80-91** (naval 83,
supporting fire 86, environment 87, flanks 89, assault ratios 90), turn end and time stamps
92-94, victory 94, information and player aids 95-116, **scenario editor 117-149**, scenario
design notes 150-157, appendices 158-172, hints 173.

## Modded scenarios (`Modded Scenarios/`, zipped)

Korea 2020, Hot War 1950, Astartes vs Traitors, Civil War Scenario Vanilla. Unzip one into the
game's scenario folder when the user wants to play it (check what is inside first).

## To learn next

1. Play a tutorial scenario (the game asks for a scenario folder on first start: choose
   Tutorials) with the user's go, mapping the screen with game-ui.
2. Read combat (80-91) and the what's-new naval appendices in full; summarise them here.
3. For our own game: the equipment-database and editor chapters show how a data-driven wargame
   is organised.

## War skills (the user 2026-11-02: call the military skills when playing; build on them)
- Level of war: **operational (hex, fog of war matters)**; domain: **land+air**. Vocabulary: military-operations (FM 3-0) + military-doctrine; soviet-doctrine for the
  opposing school; war-concepts (glossary, `warwiki.py look TERM`).
- Every turn / battle: **war-language** (UP: the situation in doctrine terms -> THINK: intent,
  form of manoeuvre, a task and purpose per unit -> DOWN: concrete orders -> CHECK) and **army-log**
  (read, log and evaluate both sides; `armylog.py`). Before the first real game write
  **`LEXICON.md`** in this skill folder (`warlang.py lexicon`): units -> roles, terrain -> OAKOC,
  rules -> effects, victory -> end state, task -> game actions.
- combat-models: The user's land salvo system and Lanchester (concentrate; make fights square when stronger, linear when weaker). air: sorties as salvos, interception, air supremacy/interdiction/close air support (war-concepts).
- ww2 and ww2-eastern-front: the WW2 skill group (our Kursk data and sources; panzerworld and manoftin files here).

- Source use (the user 2026-12-05): some TOAW scenarios carry a complete, well-researched WW2 OOB; usable as an OOB source (units, parents, places, dates) for the 4X engine. Their equipment stats are operational abstractions: never use them as tactical stats. The user picks which scenarios are best researched.
- The user 2026-12-05: "scenario designers in TOAW IV often fudge numbers to get appropriate results." So a TOAW OOB is a lead, cross-checked row by row against a historical source; its numbers are never data.
- The user 2026-12-05, later the same day (refines the line above; "never data" is superseded): "we can technically use TOAW as data, the numbers are just tuned relative for effect a lot of the time." So TOAW numbers are usable as ratios inside one scenario once the mechanism is known; equipment stats still never as tactical stats. Method and lever table: wargame-design (TOAW-TUNING.md).

## Related skills
wargame-design (how TOAW designers tune numbers for effect and how to read a scenario for intent: its TOAW-TUNING.md; the user 2026-12-05 "we can technically use TOAW as data, the numbers are just tuned relative for effect"), ww2-eastern-front (Kursk OOB to check a scenario against).
