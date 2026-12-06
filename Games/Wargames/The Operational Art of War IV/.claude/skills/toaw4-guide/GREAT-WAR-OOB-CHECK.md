# The Great War 1914-18 (TOAW IV): the August 1914 order of battle against history

Made 2026-12-05 (agent toaw2) for the user ("3. Just do it now in parallel"). Scenario side: `Dumps/Great War 1914-18.gam` through
`toawxml.py units` (on-map units at turn 1, 1 Aug 1914), corps formations located by their units' mean hex and the nearest PLACE.
History side: the **local offline Wikipedia dump only** (2026-11-01 snapshot; pulled with dumpget.py into /tmp/toaw2-wiki/): "German Army
order of battle (1914)", "Battle of the Frontiers", "Battle of Galicia", "Battle of Tannenberg", "Battle of Cer", "Royal Serbian Army",
"British Expeditionary Force (World War I)", the French 1st-5th and Austro-Hungarian 1st-6th Army articles, "Northwestern Front" and
"Southwestern Front (Russian Empire)". **Grade: Wikipedia = B-C (wiki level, secondary, unreviewed; several slips seen, e.g. Galicia lists
"14th Army Corps" under both the Russian 4th and 8th Armies).** No web. Grade marks: **M** match, **P** partly, **D** differs, **-** not in
the pulled text (not checked).

## How the scenario sets up August 1914 (read this first)
- **Turn 1 = mobilisation day, not the concentration.** Austro-Hungarian and Russian corps stand at their **peacetime garrisons** (AH VIII
  Prag, II and V Wien, III Graz, XIV Innsbruck, IV Budapest; RU Grenadier, XVII, XXV Moskva, IX and XXI Kiev, X Kharkov, VII and VIII Odessa,
  Guards Petrograd) and must rail to the front. French corps are already at or near their Plan XVII areas; the BEF is in London.
- **The Germans are pre-concentrated in the West:** every corps of the 1st-7th Armies is already in the Eifel, Rhineland, Lorraine and
  Alsace on turn 1 (x 60-75, y 78-120), while their Austrian ally is still at home. With the briefing's extra trucks and shock bonus
  (GREAT-WAR-1914-18.md, section 2), this is the designer's lever for the Schlieffen pace.
- **TOAW has no corps-to-army link.** A corps is its own formation; an "army" formation holds only the HQ, army artillery and a rail unit
  (GE 1.ARMEE: V.KLUCK HQ, 1.Armee Art, 1.Armee Bahn). Corps membership below is read from **position** (West) or **identity** (corps
  name present at all), not from data. Commanders are named on the HQ units.

## Germany (source: "German Army order of battle (1914)", "Battle of Tannenberg")
| Army | Commander (scen / wiki) | Corps (scenario near the HQ / wiki) | Start area (scen) | C | K | A |
|---|---|---|---|---|---|---|
| 1st | V.KLUCK / Kluck | II, III, IV, IX, III Res, IV Res + II Kav Korps (3 div), all at Aachen-Jülich-Köln / II, III, IV, IX, III Res, IV Res; HKK 2 (Marwitz, 3 cav div) | Jülich-Köln | M | M | M |
| 2nd | V.BULOW / Bülow | Guard, Guard Res, VII, VII Res, X, X Res + I Kav Korps / same six corps; HKK 1 (2 cav div) | Malmédy-Koblenz | M | M | M |
| 3rd | V.HAUSEN / Hausen | XI, XII, XII Res, XIX / same four | Prüm-Bitburg | M | M | - |
| 4th | "ALBRECHT" / Albrecht of Württemberg | VI, VIII, VIII Res (**4 div**), XVIII, XVIII Res / same five, 2 div each | Trier | M | P | - |
| 5th | KRONPRINZ / Crown Prince Wilhelm | V, XIII, XVI, V Res, VI Res (+ XXI nearby, 3 div) / same five + 2nd Landwehr Div | Saarbrücken-Metz | M | M | - |
| 6th | RUPPRECHT / Rupprecht | I, II, III Bav, I Bav Res, XXI / same five + 4 other div (scen: 4 Landwehr/Ersatz div under the army) | Saverne-Sarrebourg | M | M | - |
| 7th | HEERINGEN / Heeringen | XIV, XV, XIV Res + 8 Res/Landwehr/Ersatz div / XIV, XV, XIV Res + 2 other | Strassburg-Freiburg | M | P | - |
| 8th | "8.ARMEE HQ" (no name) / Prittwitz | I, XVII, XX, I Res + 3 Res Div, 1 Kav Div, 1 Landwehr Div / I, XVII, XX, I Res, Landwehr Corps, other (3 Res Div, 1 Cav Div) | East Prussia (HQ near Königsberg) | P | M | M |
Extra: **IX Reserve Corps** stands with the 1st Army on turn 1 (wiki: in the Army of the North, Schleswig, at the start); **five** cavalry
corps in the West (I-V Kav Korps) against the wiki's four (I-IV); a Marine Korps (1 div) on the North Sea coast; 10 "Decoys" divisions
near Berlin (AI bait, not troops).

## France (source: French 1st-5th Army articles, "Battle of the Frontiers")
| Army | Commander (scen / wiki) | Corps (scenario / wiki) | Start area | C | K | A |
|---|---|---|---|---|---|---|
| 1st | DUBAIL / Dubail | VII, VIII (Belfort), XIII, XIV (Gérardmer), XXI (St-Dié) + 6 div under the army / wiki: attacks "with four corps" | Luxeuil-Vosges | M | P | M |
| 2nd | CASTELNEAU (sic) / Castelnau | XV (Lunéville), XVI, XVIII (Nancy), XX (Pont-à-Mousson); IX at Besançon / wiki: five corps ("two ... and three") | Nancy | M | P | M |
| 3rd | RUFFEY / Ruffey | IV, V (Jarny), VI (near Thionville) + 4 div / wiki text: XVIII left the 3rd for the 5th (wiki slip or detail) | Verdun | M | P | M |
| 4th | DE CARY / de Langle de Cary | XII (Verdun), XVII (Bourg-en-Bresse), Colonial (Mâcon), still in the interior / wiki: II and XVII Corps, XI added | Attigny (reserve) | M | P | M |
| 5th | LANZERAC (sic) / Lanrezac | I (Attigny), II (Sedan), III (Verdun), X (St-Mihiel) + 7 div; no XI on the map / wiki: XI went to the 4th, XVIII came from the 3rd | Charleville-Mézières | M | P | M |

## Britain (source: "British Expeditionary Force (World War I)")
| Army | Commander | Composition (scen / wiki) | Start area | C | K | A |
|---|---|---|---|---|---|---|
| BEF | FRENCH HQ / Sir John French | I Corps (2 div) + 1 div under the BEF + Cav Corps (1 div) = 3 inf + 1 cav / "six divisions" in its original form (4 inf + 1 cav first, then 2 more) | London (not yet shipped, right for 1 Aug) | M | P | M |

## Russia (source: "Battle of Tannenberg", "Battle of Galicia", front articles)
| Army | Commander (scen / wiki) | Corps (scenario location / wiki) | Start area | C | K | A |
|---|---|---|---|---|---|---|
| NW Front | ZHILINSKI / Zhilinsky | HQ at Petrograd with Guards I-II, XVIII, XXII corps / front of the 1st and 2nd Armies | Petrograd | M | - | D? |
| 1st | RENNENKMPF / Rennenkampf | III, XX (Kovno, Gumbinnen border), IV (Grodno), XXVI (Schaulen) + III Cav (3 div), Guard Cav (2 div) / "four infantry corps, five cavalry divisions and an independent cavalry brigade" | Kovno | M | M | M |
| 2nd | SAMSONOV / Samsonov | I (Mlawa), II (Bialystok), VI (Lomza), XIII (Pultusk), XV, XXIII (Brest) + II Cav (3 div) / I, II, VI, XIII, XV, XXIII (II later to the 1st) | Pultusk-Narew | M | M | M |
| SW Front | IVANOV / Ivanov | HQ Kiev / Ivanov, chief of staff Alekseyev | Kiev | M | - | M |
| 3rd | RUZSKI / Ruzsky | IX, XXI (Kiev), X (Kharkov), XI (Proskurov) / IX, X, XI, XXI | Proskurov | M | M | M |
| 4th | EWARTH / Saltza (Evert after Kraśnik) | Grenadier (Moskva), XIV (Lublin); XVI not on the map / Grenadier, XIV, XVI | Nowo-Aleksandria-Lublin | D | P | M |
| 5th | PLEHVE / Plehve | V (Roslavl), XVII, XXV (Moskva), XIX (Brest) + VI Cav / V, XVII, XIX, XXV | HQ Piotrkow; wiki fights toward Cholm (Komarów) | M | M | D |
| 8th | BRUSSILOV / Brusilov | VII, VIII (Odessa); XII under a "9.ARMY" HQ at Vinnitsa; XXIV not on the map / VII, VIII, XIV (sic), XXIV | Uman | M | P | P |
Extra: a **9th Army** HQ (LETSCHIZKI = Lechitsky) on the map on turn 1 (the 9th formed in the course of August; not settled in the pulled text).

## Austria-Hungary (source: "Battle of Galicia", AH 1st-6th Army articles)
| Army | Commander (scen / wiki) | Corps (scenario location / wiki) | Start area | C | K | A |
|---|---|---|---|---|---|---|
| 1st | V.STRAUSNB / **Dankl** (Arz von Straussenburg = later commander) | I (4 div, near Kraków), V (Wien), X (Przemyśl) / I (2), V (3), X (3) + 12 ID, 2 cav div | Bielsko-Kraków | D | P | P |
| 2nd | B.ERMOLLI / Böhm-Ermolli | HQ Grosswardein, between the Serbian and Galician fronts / formed for the Balkans, moved to Galicia ("it left Potiorek before it could win him a victory") | Hungary | M | - | P |
| 3rd | LAUTERBACH / **Brudermann** | XI (Stryj), XIV (Innsbruck) / XI (1), XIV (3) + 23, 41 ID, 2 cav div | Dukla-Lemberg | D | P | M |
| 4th | V.KOMAROW / Auffenberg (named by his later title "von Komarów") | II (Wien), VI (Tarnów), IX (Győr), XVII (Brzeszów) / II (3), VI (3), IX (2), XVII (1) + 2 cav div | Tarnów-Kraków | M | M | P |
| 5th | V.FRANCK / Frank | XIII (Agram), VIII (Prag) / HQ Brčko (wiki) | Fünfkirchen | M | - | P |
| 6th | POTIOREK / Potiorek (also commander of the Balkan front) | XVI (Sarajevo), XV (Kecskemét, 5 div) | Tuzla-Sarajevo | M | - | M |
Extra on turn 1: **7. ARMEE** HQ (V.KÖVESAZA = Kövess, i.e. the wiki's "Army group Kövess", III and XII Corps, which is right in substance,
wrong in name), **10. and 11. ARMEE** and an **ISONZO ARMEE** HQ (Tyrol, Isonzo: commands of 1915-17, here as frontier garrison HQs).
Army Group Kummer (wiki) has no separate HQ.

## Serbia (source: "Royal Serbian Army", "Battle of Cer")
| Army | Commander (scen / wiki) | Divisions (scen) | Start area | C | K | A |
|---|---|---|---|---|---|---|
| Supreme Command | PUTNIK / Putnik | - | Beograd | M | - | - |
| 1st | BOJOVIC / Bojović | 5 div + 1 bde | Kruševac | M | - | - |
| 2nd | STEPANOVC / Stepanović (promoted for Cer) | 4 div | Priština | M | - | - |
| 3rd | STURM / Jurišić Šturm | 2 div + 6 bde | Semlin (Zemun) | M | - | - |
| Užice | BOZANOVIC (sic) / Boljanović (not in the pulled article) | 1 div + 2 bde | Čačak | P | - | - |

## Score (Wikipedia grade B-C)
| Check | M | P | D | not checkable here |
|---|---|---|---|---|
| Army list (armies and fronts the wiki names) | 33 of 33 present | - | 6 extras (GE V Kav Korps, IX Res with the 1st; RU 9th; AH 7th, 10th, 11th, Isonzo) | - |
| Commanders (33 rows) | 28 | 2 (GE 8th unnamed, Užice misspelt) | 3 (AH 1st Arz for Dankl, AH 3rd "Lauterbach" for Brudermann, RU 4th Evert for Saltza: later or other commanders) | 0 |
| Corps sets (33 rows) | 11 | 12 | 0 | 10 |
| Start areas (33 rows) | 16 | 5 | 2 (RU 5th Piotrkow, NW Front Petrograd) | 10 |
| **All graded cells (79)** | **55 (70 %)** | **19 (24 %)** | **5 (6 %)** | 20 not checkable |
(Counted from the tables above, 2026-12-05.) The order of battle is **historical in identity** (every army, nearly every corps and
commander is there, almost all named right) and **designed in placement and size**. Fails when: the wiki itself is wrong (grade B-C; one
slip found), or when a corps' army is read from its position (West) where two armies stand close together.

## What the designer fudged (the user: designers "fudge numbers to get appropriate results"; relative, for effect)
1. **Time zero chosen per side:** Germans pre-concentrated in the West, AH and Russia at home garrisons. Plus extra German trucks, shock and
   supply 150 for German units (briefing): together they buy the Schlieffen tempo and the Austro-Russian slowness of August 1914.
2. **Division counts as weights, not history:** GE VIII Res Korps 4 divisions, XXI Korps 3, AH I Korps 4 and XV Korps 5 (wiki 2-3);
   French and Russian armies get "army-direct" divisions (5th Army 7) where history had reserve groups. Formation sizes tune combat weight.
3. **HQs as tools:** later army HQs (AH 7, 10, 11, Isonzo; RU 9th) exist on turn 1 to command garrisons and absorb later reinforcements;
   10 German and RU "Decoys" divisions exist for the AI.
4. **Names from later fame:** Auffenberg as "V.KOMAROW", Arz for the 1st Army, Evert for the 4th: the designer reached for the best-known
   commander of each army over the war (one HQ serves 1914-18), not the August 1914 holder.
5. **Cavalry and reserve corps nudged West:** a fifth German cavalry corps and IX Reserve Corps placed with Kluck strengthen the right wing
   the plan needed (historically IX Res came in September).
6. Infantry quality by item, not by number of men (EQUIPMENT-FORMAT.md section 4: RU "Musket" squads AP 1 / DF 6 against German AP 3 / DF 10).

## Not done (no local source or no budget)
Per-division counts for France, Serbia and the AH 2nd, 5th, 6th Armies (articles too thin); Belgian army (on map: ARMEE BELGE, 5 div near
Bruxelles); the Ottoman, Italian and Rumanian starts (neutral in August 1914); objective tracks (where the AI sends each corps) as a second
way to read army membership.
