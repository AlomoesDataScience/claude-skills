# TOAW IV equipment: how it is stored, loaded and referred to (and how it breaks)

Made 2026-12-05 (agent toaw2), read-only, from `Dumps/Great War 1914-18 equipment.eqp` (Editor: File > Save Equipment(XML) As...),
`Dumps/Great War 1914-18.gam`, the install (118 `.eqp`, 35 `.nqp`, `Opart 4.exe` strings, the gzip `.SCE`), the manual EBOOK, Whatsnew
4.1 and `Manuals/How to Edit the Equipment Database.pdf` (TOAW III, 2007). Reader: `scripts/toawxml.py eqp` and `--eqp` on `units` /
`equipment`. The user 2026-12-05: "this is really breakable for you, just wait until you find out how equipment is stored and loaded."
Grades: **PROVEN** = checked on every row it applies to (counts given); **source** = a document says so, not checked; **PROBABLE** = fits,
not tested (needs the game); **unknown**.

## 1. Where the database lives and which copy wins
- **Each scenario carries its own full database.** Whatsnew 4.0/4.1 ("Scenario-specific Equipment.eqp and Equipment.nqp file values are now
  incorporated into the .sce, .sal, and .pbm files"); manual p125. PROVEN for the Great War: its `.SCE` is gzip (66 MB raw); inside are
  5,000 records of 156 bytes from offset 65,287,684 in the same order as the `.eqp` (record 1 Irregular Squad, record 2 Civil Police
  Squad; "Phönix D.I" at record (65,508,892 - 65,287,684) / 156 = 1418 = `ITEM_1418`). Name 36 bytes, then the country string, then the values.
- **Vanilla database:** there is no `Graphics/Equipment.eqp` in the install. The item names (and the editor labels below) are strings inside
  `Opart 4.exe`; editor key **F11 "Regenerates the .eqp and .nqp files"** to the main folder (manual p8; Whatsnew: "in the event that end-users
  lack them"). So the default copy is built into the program (PROBABLE: strings seen, the loading code not read).
- **Override order when a scenario is saved in the editor** (manual p5, "Other file types besides graphics (such as eqp files) can be given
  priority in scenario-specific folders as well"): `Graphics Override\<Scenario Name>` > `Graphics\<Scenario Name>` > `Graphics Override\<year>`
  (looks backwards to the first year folder) > `Graphics\<year>` > `Graphics Override` > `Graphics`. An `.eqp` placed there is pulled into the
  scenario **when the scenario is saved** (manual p131: "putting the .eqp file in the scenario-specific named folder and saving the scenario").
  Afterwards the file is not needed to play; it is needed to **edit** equipment (Whatsnew: "they can't be modified in the Editor without them").
- **Naval extras:** `Equipment.nqp` (manual 19.9 p168, Whatsnew App. 6): six class lines (Riverine, Light, Medium, Heavy, Carrier, Embarked:
  DURABILITY, ARMOR, ACCURACY scaled x 1,000,000, AGILITY, SPEED km/week) + up to 100 per-ship lines. **A ship item points at its .nqp line
  through its WEIGHT field** (line 6 upward; WEIGHT 0 = use the class line). Same folder rules as the .eqp.
- The Great War has no `.eqp` of its own in the install (no folder `Graphics Override/The Great War 1914 - 1918`; `Graphics Override/1914`
  holds only two bitmaps). Its database is the copy in its `.SCE`, which is the stock IV layout (5,000 items, 3,072 spares).

## 2. How a unit refers to an item
| Place | Reference | Grade |
|---|---|---|
| `.gam` XML `UNIT/EQUIPMENT` | `ID` = the line number inside the unit (1, 2, 3...), **not** the item. `NAME` = the item's name. Attributes: ID, NAME, NUMBER (assigned), MAX (authorised), DAMAGE. Max 24 lines per unit (Whatsnew App. 5) | PROVEN: 1,642 of 1,653 (ID, NAME) pairs do not match ITEM_ID; 353 of 353 names found in the .eqp (after the encoding fix, section 4) |
| `.gam` XML `REPLACEMENTS/NODE ID` | **database index + 1** (1-based) | PROVEN 6 of 6 printable rows against the dump: ID 32 -> ITEM_31 Reconnaissance Rifle Team (on hand 10,000, rate 10,000); 130 -> 129 76.5mm Gun (630); 1399 -> 1398 Biplane Fighter (primitive) (5); 1719 -> 1718 Sopwith Tabloid (200); 1726 -> 1725 Bristol Bullet (50); 141 -> 140 90mm Gun (400). The other 2 (ID 71, 168, rate 0) are not printed by the dump. (toaw1 wrote "ID = equipment database ID": off by one.) |
| Dump text | item name only (`name:assigned/authorised`) | dump |
| `.SCE` binary unit records | not decoded; the database is stored by position, so a binary index is PROBABLE | unknown |
| OOB XML upload (Force Editor F4 save / F5 load, Whatsnew App. 5) | lines are copied by NAME; the loader must look the name up | PROBABLE (not seen in code) |

So the XML speaks **names**, the replacement table speaks **index + 1**, the scenario file stores a **position-ordered** database.

## 3. Fields of an `.eqp` item (`<ACOW_EXE><UNITS><UNITS_DATABASE><ITEM_n>`, n = 0..4999)
Editor labels are the strings the game's Equipment Editor shows, in this order (`Opart 4.exe`, offset about 17,219,400): Silhouette, 3D
Image, Anti-Personnel Strength, Anti-Armor Strength, Anti-Air Strength, Defense Strength, Anti-Personnel Range (km), Early Range, Anti-Air
Range (km), Nuclear Strength, Volume (cubic meters), Weight (kg), Shell Weight (kg), Armor (cm); then 64 numbered flags.
"Game value" checks: `Manuals/Equipment List.rtf` (game values per item) joined by name + country to the .eqp: 1,869 items.
| Field | Meaning | Proof |
|---|---|---|
| NAME | item name; 3,072 "Spare Equipment" (COUNTRY "Do not use"), otherwise unique in this file | count |
| COUNTRY | "Nation - year"; must match the game's nation spelling for the flag to show (how-to p5: "United States", not "USA") | how-to |
| EQUIP1 | Silhouette (2D icon) number (first editor button) | editor order; manual p130 |
| EQUIP2 | 3D image number (second editor button) | editor order; manual p130 |
| AT | Anti-armor strength, **same in game** | 1,859 / 1,869 equal (10 differ: IV revisions, e.g. PzKpfw IVH 11 vs 12) |
| AP | Anti-personnel strength, **database scale**: game value = AP/8 rounded half up; **aircraft** (flag 18, 19 or 21) AP/2 rounded down; at least 1 if non-zero | 1,347 / 1,348 ground, 521 / 521 aircraft (round-half-up for aircraft fails: 368 / 521); how-to p4 says "1/8th", aircraft "1/2" |
| AA | Anti-air strength, same in game | 1,869 / 1,869 |
| DF | Defence strength, same in game for unarmoured items; **for Armored items the field holds a weight figure** and game DF = 5 + ARMOR // 10 | unarmoured 895 / 1,112 (ER guns, SP guns etc. show +1: game adds rules); armoured 657 / 757 (SP guns and reactive armour are the how-to's "arcane exceptions"); how-to p6 Sherman: DF field 26, game DF 5, weight 0.75 x 26 = 19 |
| ARTY_RNG | Anti-personnel (bombardment) range, **km**; aircraft: combat radius in km (Fokker D.VII 100) | editor label "(km)"; list "range=" 981 / 1,035 (misses are SAMs) |
| EARLY_RNG | "Early Range"; how-to p13: "As far as we can tell ... not used" | source |
| SAM_RNG | Anti-air range, km (the list's "range=" for SAM items) | editor label; list misses above |
| NUKE | nuclear strength | editor label |
| VOL | volume, m3; 999 = not a vehicle; **RCSB (target size) = floor(sqrt(VOL) x 20.4125)** | list's last column 757 / 757 (Sherman VOL 31 -> 113) |
| WEIGHT | kg ("doesn't seem to be used", how-to p7); **ships: the .nqp line number** | how-to; Whatsnew App. 6 |
| SHELL_W | shell weight, kg (77mm Gun 7, 6 inch Gun 40) | list 980 / 980 |
| ARMOR | Armor (cm, editor label; "fit it relatively", how-to p7); 1 on most soft items, 0 on trucks | list 719 / 757 armoured |
| DEFENDER | **copy of flag 2 (Active Defender)**; IV-only field (absent in old files) | equal on 1,915 / 1,915 real items |
| FLAG0..FLAG7 | 64 flags as 8 bytes: flag number = 8 x j + bit in FLAGj. Names below | list flag numbers 1,777 / 1,869 exact (misses: flags added in IV, e.g. 61 Fair Geometry on SPAAGs) |

**Flags** (editor numbers): 0 Invalid (category title; 13 such rows), 1 Armored, 2 Active Defender, 3 Reconnaissance, 4 Static, 5 Engineer,
6 Horse Movement, 7 Fixed, 8 Transport, 9 Slow Movement, 10 Motorized, 11 Helicopter, 12 High Altitude AA, 13 Long Range, 14-17 Light /
Medium / Heavy / Carrier Naval, 18 Low Altitude Aircraft, 19 High Altitude Aircraft, 20 Amphibious, 21 Naval Aircraft, 22 Riverine, 23 High/Low
Altitude AA, 24 All Weather, 25 Anti-Shipping, 26 Fast Horse, 27 Major Fording Support, 28 Rail Movement, 29 Anti-Shipping Only, 30 Slow
Motorized, 31 Fast Motorized, 32 Composite Armor, 33 Laminate Armor, 34 NBC Protection, 35 Nuclear Capability, 36 Kinetic Anti-Armor,
37 Precision Guided Weapon, 38 In Flight Refueling, 39 Lightweight, 40 Airborne Movement Allowed, 41-44 Optics1-4, 45 Support, 46 Command,
47 Smoke, 48 Reactive Armor, 49 Police, 50-52 Light / Medium / Heavy Transport Helicopter, 53 Agile, 54 Roadbound, 55 Extended Range Fire,
56 Standoff Weapons, 57 Shock Cavalry, 58 Rail Repair, 59 Infantry, 60 Poor Geometry, 61 Fair Geometry, 62 Dual Purpose Missile, 63 Torpedo Bomber.
(The unit report's words come from `EnglishGameText.xml` s_129-s_142: "(Armored)", "(Active defender)", "moves slowly"...)

**Named items, database -> game** (from `toawxml.py eqp ... --find`): Rifle Squad #16 AT 1, AP 25 -> 3, AA 1, DF 10 (list: 1 / 3 / 1 / 10);
Rifle Squad (Musket) #14 AP 8 -> 1, DF 6 (list 1 / 6); 77mm Gun #131 AP 90 -> 11, range 9 km, shell 7 kg (list 11, range=9, 7kg);
M4/76 Sherman #1311 AT 16, AP 99 -> 12, DF field 26 -> game 5 (armor 9), VOL 31 -> RCSB 113 (list 16 / 12 / 5 / 9 / 113 / flags
1,2,10,36,60); Fokker D.VII #1504 AP 1 -> 1, AA 4, radius 100 km.

## 4. Per-scenario quirks (the Great War)
- **Nation tags, not weapons:** each nation's infantry is a different stock squad (RU "Rifle Squad (Musket)" #14, game AP 1 / DF 6; GE "Rifle Squad"
  #16, AP 3 / DF 10; IT "Rifle Squad (Early)" #15; FR and AH "Light Rifle Squad" #10, AP 2 / DF 10; US "Heavy Rifle Squad"). The names come
  from the stock database; the designer picked items by their numbers. Reading "Musket" as a weapon is wrong (GREAT-WAR-1914-18.md, section 2).
- **Off-era items used as stand-ins:** 1940s-1960s rows in WWI units (COUNTRY of used items: "Common equipment - 1940's" 10 items, "Germany -
  1940's" 7, "Germany - 1937" 4; e.g. "Reconnaissance Rifle Team" as a 10,000-strong replacement pool from turn 159). Judge an item by its
  numbers, not its name or date.
- **Encoding drift:** "Phönix D.I" is stored in the `.SCE` already double-encoded (bytes C3 83 C2 B6 = "Ã¶"); the `.gam` writes that string
  ("PhÃ¶nix"), the `.eqp` export encodes it once more ("PhÃƒÂ¶nix"). A plain name join misses it; `toawxml.py` undoes the layers (`demoji`).
- The Great War's database is the stock IV one; its quirks are in **which items** it uses and in the replacement windows, not in edited stats
  (not proven item by item: no vanilla .eqp file to diff against; F11 in the editor would write one).

## 5. How it breaks (the user's warning, in order of danger)
1. **Index vs name vs index+1.** XML OOB lines join by name, replacements by index + 1, the binary by position. Any tool mixing them is off by one or
   joins the wrong item (toaw1's replacement reading was off by one).
2. **Two database layouts with different orders.** Install: 27 IV-layout files (5,000 items, 25 fields, DEFENDER) and 91 old TOAW III-era files
   (2,019 items, 24 fields, no DEFENDER, a `<STATISTICS>` header). Most old files keep the IV order for 0-2,018 (20-120 names and ~200 stat
   sets differ: IV revisions); about 13 (Tarawa, Torch, Varsity, Vietnam I-III, Weserübung...) use **another base order** (ITEM_4 = "Mounted
   Rifle Squad", not "Cavalry Squad (Saber)"): an index from one is a different item in the other.
3. **Renamed or reused slots.** A scenario's own `.eqp` may rename a slot (36-306 names differ from the Great War's in the IV-layout files:
   Korea 2013 36, Ardennes 1944 306). A TO&E line saved under the old name has nothing to match in the new database; what the game does then is
   unknown (needs a test in the editor). Spares (3,072 "Spare Equipment") are where designers add items, so new items are found by name only.
4. **Duplicate names.** "Spare Equipment" x 3,072 (harmless unless a unit uses one); in edited databases a designer can give two slots one name:
   a name join then picks the first (toawxml lists duplicates).
5. **Folder priority at save time.** A stray `.eqp` in `Graphics Override`, a year folder or `Graphics` gets baked into whatever scenario is saved
   next. Re-saving a scenario on another machine can swap its database. Keep the editor's `Graphics Override` clean when saving.
6. **Edits are lost silently.** The Equipment Editor's Save button saves to memory only; Decrement / Increment / Exit drop the edit (manual p131).
   Disk save = File > Save Equipment(XML) As..., then the file must go into the scenario folder and the scenario be saved again.
7. **Scales that look like the game but aren't.** AP x8 (aircraft x2), DF of armour = weight field, ARMOR in "cm" but relative, ranges in km
   (a 15 km hex = 9 km gun reaches 1 hex at most), WEIGHT reused by ships as an .nqp line number.
8. **Encoding.** Non-ASCII names gain a layer of mojibake per export (section 4).
9. **Removing a line:** set Authorised to 0 in Available Systems; Assigned 0 leaves the line in the unit (manual p125). 24 lines per unit max.
10. **Version saves.** F8 / Shift-F8 save as TOAW III 3.4 / 3.2 format (manual p8); the old formats have no DEFENDER field and fewer items.

## 6. Open (not settled without the game)
- What the loader does with a TO&E name missing from the database (drop the line, keep a blank, or crash). Test: edit one NAME in a copied
  `.gam`, load it in the editor.
- How the dump's unit strengths are computed: they are not the raw sums (median dump/raw: AT 0.008, AP 0.002, AA 0.006, Defence 0.001 over
  3,000+ units; e.g. GE 1.SSchtz.MG raw AP about 700, dump 2). A per-unit scaling, perhaps proficiency, readiness and a display divisor.
- The binary layout of the 156-byte record after the two strings, and the binary unit's item reference.
