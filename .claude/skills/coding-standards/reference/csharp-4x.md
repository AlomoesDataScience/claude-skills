# C# standards for the 4X engine (and our .NET projects)

Status: active (2026-12-07). A collected copy: each rule names its MASTER skill (redundant-docs: if a master changes, change this line
the same turn). Project: `Projects/Our Games/4x Game Engine/src` (C# .NET 10; Engine, Sim, App, Bench).

## Simulation code (Sim/, Engine/)
1. **No float or double in sim state or arithmetic**: integers or fixed point with a stated scale (mm, ms, probability x 65,536, money
   in the smallest unit); widen to Int128/BigInteger rather than risk overflow; truncate toward zero; integer random rolls. Master:
   engine4x-numbers rules 1-8.
2. **Determinism**: same bits on every machine and thread count; every fast path has a scalar fallback with identical results; the
   all-off guard hash (5447A08B780A65DC on 2026-12-07) must not move unless the change is meant to. Master: engine4x-numbers 8, micro-tests.
3. **Threading**: a parallel part only reads shared state; each element writes only its own slot; effects land at the step's end.
   Master: engine4x-tactical Rules.
4. **Decide from one snapshot, act at the step end** (no mid-step writes that later deciders read). Master: counterfactual-testing 2.
5. **Decisions read the HQ's picture, never the truth** (Fog.cs). Master: engine4x-tactical Rules.
6. **Every feature is a toggle and passes the Bench**: new file `Sim/Tactical/<Feature>.cs` (partial TacBattle, header quoting the user),
   a static flag, a guarded hook in Step, the toggle in 4 places (`tpl tac-toggle`), events in events.loc.json, a SelfTest "works" and
   "off does nothing". Master: engine4x-tactical recipe.
7. **No whole-collection scans inside per-element steps or per frame**; use the kept grids and indexes. Master: churn-fix, repeat-bugs C6.
8. **Every writer of a state goes through its owning system** (damage, records): no side doors. Master: repeat-bugs C2.
9. **Every state bit has a set AND a clear site; every clock says what restarts it.** Master: repeat-bugs C4.
10. **Data values must be read**: a JSON key nothing reads is a defect; parse strictly, fail loud at load. Masters: repeat-bugs C5, json-validation.

## All code
11. **Never delete code**: comment the old line `// ... as it was (<feature>, <date>)` and put the new one under it. Comments go on
    their OWN line, never mid-statement (NC-13). Master: memory never-throw-out-code, engine4x-tactical Rules.
12. **State the scope before the change** (data / render / UI, which files) and check the diff stays inside it. Master: repeat-bugs C1.
13. **TEMP probes** are marked `// TEMP <slug>` and listed before a commit. Master: engine4x-dev.
14. **Builds** only through `.claude/skills/worker-merge/scripts/dbuild.sh` (one at a time; DBUILD_VERB=publish|test). Master: worker-merge 1.5.
15. **Test with micro tests** (named checks, few seeds, guard hashes), the full suite once per batch at merge. Masters: micro-tests,
    worker-merge 1.6.
16. **Release-only checks**: `-p:AotCheck=true` before a release (trim/AOT analyzers); notices and licences in every archive. Masters:
    kaizen/2026-12-07-build-speed.md, license-check, release-checklist.
17. **UI scaling standard** for every menu and view. Master: engine4x-dev Rules.
18. **Naming**: files and classes say what they are (PascalCase types, _camel private fields as in the codebase); feature files keep
    their feature name (Dmg3.cs, AirOps.cs). Master: csharp-code-review.

## Review
Before merge: csharp-code-review (checklist) + repeat-bugs (the classes the diff can hit) + the all-off hash.
