---
name: micro-tests
description: "Test code with micro tests, not whole builds or full suites: test runner only, the named checks a change touches, few seeds, guard hashes; the full suite once at merge. Use whenever testing a code change."
keywords: "micro test, micro tests, small test, focused check, don't build the whole build, full suite, suite, Bench, named check, check group, guard hash, all-off hash, seeds, build cost, memory, RAM, compile, csc, test runner, worker testing, quick check"
---

# Micro tests - test the change, not the world

**Origin (the user 2026-12-06, rule):** "Oh and for testing don't build the whole build, just do micro tests." Said after two workers
building at once took ~3.2 GB of a 7.1 GB machine (the C# compiler at 1.0-1.3 GB per build) and each worker also ran the
~20-minute full suite. Then: "Yep, and put this as a skill."

## The method
1. **Build the smallest project that holds the test.** The test runner only, never the whole solution or the app.
2. **Run only the named checks the change touches.** A check group by name, one scenario, one seed range. Add a new named group
   for a new feature instead of reaching for the full suite.
3. **Seeds:** as few as the check's claim allows. A determinism or "unchanged" check needs one seed; a "same odds" or
   distribution claim needs enough seeds for its noise (counterfactual-testing: >= 200 for squad duels).
4. **Guard hashes always:** the all-off hash (an unchanged default battle) and, if the feature has a toggle, the all-on hash.
   They are one short battle each, and they catch most accidental changes.
5. **The full suite runs once, at merge, by the coordinator** (worker-merge, `mergeflow check --suite`), never by each worker.
6. **Predict first** (solve-once): each micro test states what it must show before it runs. A test that surprises twice means
   reread the code, not run again.

## Per project
- **4X engine** (engine4x-dev): build `dbuild.sh Bench -c Release` (worker-merge/scripts, the build lock; plain `dotnet build Bench -c Release` as it was) (never GalaxyStress.slnx / App). Run one group with
  `dotnet run -c Release --no-build --project Bench -- <group>`: e.g. `flamechecks`, `mechchecks`, `ai2checks`, `bdchecks`,
  `aircf:cf15`, `groundcf:<id>`, `pilotskill:<id>`, `record-verify:FILE`. `tactical` = the full suite (coordinator only). Guard hashes:
  `tpl tac-guard-off`. Cheaper build settings: build1 job (queued 2026-12-06, plans/worker-chain.md).

## Fails when
- A change touches shared code (the step loop, the fire loop) whose callers no named group covers: the micro tests pass and the
  merge suite fails. Then the worker missed a group: add one, don't widen every worker to the full suite.
- Two changes interact: only the merged suite sees it. That is what the merge run is for.

## Related skills
solve-once (read first, test written hypotheses), counterfactual-testing (what a check proves, seed counts), worker-management
(workers follow this), worker-merge (the one full suite at merge), engine4x-dev (the engine's build and Bench), context-hygiene,
templates (tac-guard-off), churn-fix (its "full suite once at the end" is the same rule).
