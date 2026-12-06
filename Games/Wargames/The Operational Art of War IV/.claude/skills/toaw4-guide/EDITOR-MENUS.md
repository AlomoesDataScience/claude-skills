# TOAW IV Scenario Editor: the top-left menus (seen in game 2026-12-05, v4.1, "The Great War 1914 - 1918" loaded)

The user 2026-12-05: "open up the editor, load the great war scenarion 1914-18, and go learn what the top left menu options do."
Each item: what the manual says it does (page) + what the game showed. Menu bar y = 36 on the bgplay screen (window at +0+26):
File x 12, Edit 42, View 74, Options 114, Sound 160, Help 198. Menus are Windows popups; item rows are ~17 px apart.

## File (manual 7.3, p27)
| Item | Does | Danger |
|---|---|---|
| New Scenario... | blank scenario (open terrain map) | discards unsaved work |
| Open Scenario... | load a .SCE (Open dialog starts in the last folder; type the file name + Enter) | - |
| Close | close the application | - |
| Save Scenario As... | save the .SCE | **writes**: never over an installed scenario; new name in our folder only |
| Dump Scenario As... | a text file that completely describes the scenario ("Scenario Dump", manual 18.1/18.3: study dumps of existing scenarios) | writes a new .txt: safe with a new name |
| Open Map / Save Map As... | the map alone | Save writes |
| Create Map Image (BMP) | the whole map as one big image (manual says JPEG, several MB) | writes |
| Open Map(XML) / Save Map(XML) As... | the map as XML text | Save writes |
| Open Game(XML) / Save Game(XML) As... | **the entire scenario as XML text**: the machine-readable export for our tools | Save writes |
| Save Equipment(XML) As... | Equipment.eqp as XML (needed for the Equipment Editor) | writes |
| Export to Steam... | not in the manual: uploads to the Steam Workshop | **never** (the user's uploads rule) |
| Go To Game | leave the editor and play the scenario | - |

## Edit (manual 16.24, p111-113; editor only; items change with the editor mode: Map mode was active)
| Item | Does |
|---|---|
| Undo | undo the last action |
| Environment | the scenario's environment (weather zones, theater settings; editor 17.6-17.7, p131-132) |
| Calendar | the scenario calendar (start date, turn length, last turn; 17.8, p132) |
| Events | the event editor (triggers, effects, event engine variable, theater options; 17.9, p133-139) |
| Forces | the Force Editor (the OOB: forces, formations, units, equipment; 17.3-17.4, p122-129). While it is open Edit gains "Copy/Cut/Paste Formation", "Modify Current Force" (proficiency 1-100, supply stockpile, PGW level, air refuelling, NBC, night, electronic support...) |
| Replacements ▸ | Replacements Editor, Default 1 % / 2 % Replacements (whole scenario, per turn), Unit Replacement Priorities (17.10, p139) |
| Deployment | Deployment Editor (place units, formation objectives, supply points; 17.11, p141-149). Adds: Microview icon colours, 3D icon tint, Remove All Units, Automatic Ownership, Objective Tracks 1-5 (+copy, clear), and the **scenario-wide rate knobs**: Attrition Divider, Max Rounds Per Battle, AAA Lethality, Engineering Build Rates, Enemy Hex Conversion Costs, Entrenchment Rates, Density Combat Penalty, Supply / Readiness Costs of Movement, Improved-Road Motorised Divisor, Naval Attrition Divider (the designer's tuning levers: wargame-design TOAW-TUNING.md) |
| Briefings ▸ | Scenario Briefing, Force 1 / Force 2 Victory Briefing, Draw Briefing (text) |
| First Force | which force moves first on turn 1 |
| Advanced Rules Preset | the game-options preset saved with the scenario (17.12, p149) |
| Map Boundaries ▸ | Set Map Boundaries (20x20 to 300x300), Increase / Clip Top, Right, Left, Bottom margin | 
| Clear Map | **wipes all terrain to open** (Undo first if hit) |
| Auto Contouring ▸ | On (rounded terrain inside hexes) / Off (painted to hex sides) |

## View (manual 7.6, p29-30)
Properties (completion status of the scenario's parts), Order of Battle (all units), Place Names ▸ (Visible / Floating / Invisible),
Location Grid ▸ (Visible / Invisible), Unit Visibility ▸, Unit Icons ▸ (strength or movement shown), Unit 3d Bases ▸ (with / without),
Text Contrast ▸ (Standard / Highlight / Maximum). The manual also lists Intro Cinematic; not seen in this menu.

## Options (editor): Map View ▸ only (manual p30): 2D Huge / Large / Small / Tiny / Ultra Tiny, 3D Large / Small.
## Sound: Background ▸, Sound Effects ▸ (on/off). ## Help: Help Topics, About The Operational Art of War.

## Lessons from getting here (2026-12-05)
- After a dialog closes, the editor window repaints black on Xephyr until the mouse moves over it: `move` twice, then shot.
- Big maps draw slowly (llvmpipe): `mark` + `waitchange 60` before reading.
- A crop shot's coordinates start at its box: add the box's top-left before clicking (I clicked "Save Scenario As" instead of
  "Open Scenario" by forgetting the 20 px; cancelled, nothing saved).
- **Save dialogs (2026-12-05, two strays):** the Dump dialog may ignore a typed full path and save into the open scenario's own folder in
  the INSTALL (two dumps landed in Scenarios/WW I/; moved out, the install is clean again). Safe method: in the dialog, type the folder
  path alone + Enter (navigates), check "Save in:" reads Dumps (OCR the box 0 45 440 75 or crop), clear the name box (End, shift+Home,
  Delete; ctrl+a does not work) and type a bare file name; afterwards `find <install> -newer <launch marker> -type f` must list nothing.
- **"NOT LOADABLE - This version of TOAW can not load this scenario"**: older-format .SCE files (e.g. WW I/Marne 1914.SCE) don't open in
  4.1; Continue dismisses it. The T4.1 versions (e.g. "Home Before The Leaves Fall 1914 T4.1.sce") load.
- **Calendar in XML (confirmed on 2 scenarios):** startYear = shown year - 1; month, day and finalTurn are 0-based.
- Exports so far (Dumps/): Great War 1914-18 (dump, .gam, equipment .eqp), Home Before The Leaves Fall 1914 (dump, .gam).
