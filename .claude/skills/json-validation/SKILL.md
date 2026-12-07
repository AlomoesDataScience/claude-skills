---
name: json-validation
description: "Validate JSON data files before the engine trusts them: parse, duplicate keys, required fields, integer-only sim values, ranges, ids that resolve, with jsoncheck.py and loud load errors. Use when adding, editing or loading data."
keywords: "json, data file, data files, validate, validation, schema, json schema, duplicate key, missing field, reference, id, foreign key, dangling reference, range check, units, floats in data, equipment.json, weapons.json, goods.json, recipes.json, mod data, data error, load error, jsoncheck"
---

# Data file validation - check data before the model believes it

**Origin:** drafted by skillspam1 2026-12-07 from the user's ask to fill out obvious best practices. Fits the order of truth (data files
sit above manuals and guesses, so a wrong data row is a wrong fact everywhere) and the no-floats standard (engine4x-numbers).

## The method
1. **Parse strictly.** Valid JSON, UTF-8, no trailing commas or comments unless the loader allows them. **Duplicate keys** are an
   error: most parsers keep the last one silently (`jsoncheck.py` reports them).
2. **Shape:** every record has the required fields with the right types; no unknown fields (often a typo of a real one:
   `armor` vs `armour`). Write the expected shape once (a JSON Schema file or the loader's record type) and check against it.
3. **Numbers:** sim values are integers or fixed point at the scale the project defines (engine4x-numbers); a float in a sim data
   file is a finding (`jsoncheck.py --no-floats`). The unit is in the field name or the schema (`rangeM`, `massKg`, `costMilli`).
4. **Ranges and sanity** (sanity-check): non-negative counts, chances within 0..scale, min <= max, totals that must add up
   (shares to 100 %), magnitudes against a known reference (a tank gun's range in metres, not km).
5. **References resolve:** every id a record points at exists in its target file (`jsoncheck.py --ref FIELD=OTHERFILE:IDFIELD`);
   no two records share an id; nothing defined is never used (report, don't delete).
6. **Source per row** where the project wants it (ww2 data: source tag and grade); an unsourced value is marked as a band or a
   placeholder, never passed off as a fact (model-building).
7. **Fail loud at load time** in the engine: the loader names the file, record id and field; no default silently filling a missing
   value in sim data. A test that loads every data file is part of the micro-test set.
8. **Edit safely:** change data with a script or a precise edit, keep the old value in a comment field or the commit message
   (JSON has no comments: use the project's `_note`/`_was` convention if it has one, else the ledger), re-run the checks, and
   check the guard hashes when the data feeds a scenario.

## Per project
- `scripts/jsoncheck.py` - parse with duplicate-key detection, `--no-floats`, `--require FIELD,...`, `--ref` cross-file id checks,
  `--unique FIELD`, `--jsonc` (comments and trailing commas, for loaders that skip them). Usage in its docstring.
- First run, 2026-12-07 (skillspam1): all 102 files under the 4X `src/Data/` parse with `--jsonc` (the combat files start with
  `//` lines, so plain JSON fails), no duplicate keys; `--no-floats` reports 86,163 floats, most in the earth map layers (display
  coordinates, map-rendering: not sim data), but also in sim files (combat/elements.json 55+, recipes.json, resources.json,
  combat/weapons.json, orgtypes.json, species.json). Those sim floats are the engine4x-numbers conversion's to judge, not a bug list.
- 4X engine data: `src/Data/*.json` (goods, recipes, species, logistics, orgtypes ...), `src/Data/combat/weapons.json`, earth layers;
  the tactical layer's map checks live in `Sim/Tactical/MapChecks.cs`. Load paths: `Sim/Combat/CombatDefs.cs` and the Engine loaders.
- Game mod data (Dominions .dm, SE4 text tables) is not JSON: mod-diff and the game's modding skill hold their checks.

## Fails when
- The schema is wrong (a check passes bad data because the rule was too loose): review the schema with the data's source.
- The data is right but the model reads it in the wrong unit: the bug is in the loader or model (logic-check), not the file.

## Related skills
engine4x-numbers (integer scales), sanity-check (magnitudes), model-building (sourced or banded values), ww2 and ww2-armour
(equipment data and source grades), crash-debug (KeyNotFound from bad ids), micro-tests (load-all-data check), mod-diff (game tables).
