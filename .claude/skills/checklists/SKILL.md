---
name: checklists
description: "Build checklists kept current: after a task or worker merge, find rows the change completes (files, toggles, features), tick them with date and evidence, list newly unblocked rows; checklist.py scan/touch/tick. Use after finishing a task or merging a worker."
keywords: "build checklist, unit type checklist, formation checklist, tick checklist, update checklist, complete checklist, checklist rows, built partly missing documented-only, evidence, file:line, touch, unblocked, after merge, mergeflow, worker report, kursk checklists, plans/checklists, checklist.py, scan, matrix, progress table"
---

# Checklists - tick build rows when work lands

**Origin (the user 2026-12-05, rule):** "We probably have to remake a new build checklist list for all formation and unit types to
complete, with a skill to update and complete checklists after you complete a task." First set: the 4X engine's Kursk unit
types (`Projects/Our Games/4x Game Engine/plans/checklists/`, 35 files, 420 rows, README.md there).

## What a build checklist is
- A folder of markdown files, one per thing to complete (a unit type, a system), each with one table:
  `| # | Part | State | Evidence | Touches |`. Rows are fixed parts, numbered, the same in every file of the set.
- States: `built`, `partly`, `missing`, `documented-only`, `n/a`. Evidence = file:line, a doc line, or "searched: terms".
  Touches = the files, toggles and feature or worker slugs a change would hit; `after:REL.md#N` = waits on that row.
- Not a waiting checklist (waiting-checklist: parked work behind a gate) and not a plan (planning: what and why). A plan
  points at its build checklist set and carries the summary counts.

## After a task or a worker merge (the method)
1. **List what changed**: the files (`git diff --name-only BASE`), new or changed toggles (TAC_...), the feature words in the
   report, the worker slug (eq2, rout3 ...).
2. **Find candidates**: `scripts/checklist.py touch FILE... TOGGLE... SLUG --dir FOLDER`. It lists the not-built rows whose
   evidence or touches mention any of them. A new file no row names yet: also touch the feature words.
3. **Read each candidate row against the change** (solve-once: the code as written, not the report's claim). Decide the new
   state: `built` only when the part is in the code, on in the battle, and nothing the row lists as missing remains;
   otherwise `partly` with what is still missing.
4. **Tick**: `scripts/checklist.py tick FILE ROW --evidence "File.cs:LINE what, TOGGLE, suite N/M" [--state partly]`. The old
   state stays struck through, the evidence is appended, a dated line goes under "## Changes". Never edit a row by hand to
   remove text (never throw out: strike, don't delete).
5. **Follow the echoes** the tick prints: rows that copy the ticked one ("As FILE row N") to re-check, and rows now
   UNBLOCKED (all their `after:` rows built). Name the unblocked rows in the report to the user or the coordinator.
6. **Update the plan's summary**: `scripts/checklist.py scan --dir FOLDER` (counts per file, per subfolder, total) or
   `--matrix` (letter grid); paste the new counts into the plan's summary table with the date.
7. **New work found** (a part nobody listed): add a row at the end of the file with the next number and say so; don't renumber.

## Commands
```
python3 -I .claude/skills/checklists/scripts/checklist.py scan [--dir F] [--state S] [--matrix] [--rows]
python3 -I .claude/skills/checklists/scripts/checklist.py touch TOKEN... [--dir F] [--all]
python3 -I .claude/skills/checklists/scripts/checklist.py tick FILE ROW --evidence "..." [--state S] [--date D] [--dry]
```
No arguments = help. Box lines (`- [ ]`, `- [~]`, `- [x]`) in plan files are read and ticked too.

## Fails when
- The evidence is a report's claim, not a line read in the merged tree (tick only from the code as merged).
- A row is too broad to ever be `built` (split it: add rows, strike the broad one with a reason).
- Touches go stale when files are renamed: `touch` then misses rows; grep the evidence for the old name.

## Per project
- 4X engine (Kursk): `plans/checklists/` (german, soviet, air; README.md has the abbreviations Missing, KBC, WC, doc NN) and
  the plan `plans/unit-type-checklist.md` with the summary table. After each mergeflow apply: steps 1-6 with the worker's
  files and toggles.

## Related skills
planning (the plan holds the summary table), waiting-checklist (parked work, a different kind of checklist), worker-merge
(run this after each merge), engine4x-tactical (where most Kursk rows land).
