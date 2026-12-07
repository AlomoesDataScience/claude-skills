---
name: safe-refactor
description: "Refactor without changing behaviour: guard hashes before and after, small steps, every caller found, old lines kept as 'as it was' comments, refactor and behaviour change in separate commits. Use when restructuring or renaming code."
keywords: "refactor, refactoring, restructure, rename, extract method, move code, split file, clean up code, tidy code, convert to int, float to fixed point, dedupe, reuse existing code, behaviour preserving, no behaviour change, guard hash, all-off hash, golden master, characterization test, as it was"
---

# Safe refactor - same behaviour, proven by hashes, step by step

**Origin:** drafted by skillspam1 2026-12-07 from the user's ask to fill out obvious best practices. Rests on the user's rule (memory
`never-throw-out-code.md`, 2026-11-17): "We do not throw out code. EVER", and on the guard-hash practice in micro-tests.

## The method
1. **State the refactor and its promise:** "move X into Y, results identical" (a pure refactor) or "convert X to fixed point, results
   within N" (a behaviour change dressed as a refactor: treat it as a change, with a prediction, solve-once).
2. **Pin behaviour first** (a golden master / characterization test): record the guard hashes (all-off, and all-on if toggles are
   touched) and the outputs of the named checks that exercise the code, on the unchanged code, same seeds. No pin = no refactor:
   write the micro test first.
3. **Find every use** before changing a name or signature: grep the symbol across the solution (and data files, reflection,
   string names, tests, docs, skills that quote it). A miss shows as a build error at best and a silent wrong path at worst.
4. **Small steps, each one green:** one move, rename or extraction; build (`dbuild.sh`, the build lock); run the pinned checks;
   hashes identical. A hash moved = undo that step's reasoning, not the next step's.
5. **Never throw out code.** Replaced lines stay as comments `// ... as it was (<refactor name>, <date>)` with the new line under;
   a superseded method or file stays in place, marked, until the user says it can go to an attic folder. Reuse existing code before
   writing a parallel version (the TacFigures lesson in the same memory).
6. **One purpose per commit** (git-hygiene): the refactor commit has identical hashes; any behaviour change is its own later
   commit with its own prediction and numbers.
7. **Float to integer conversions** (engine4x-numbers): pick the scale, widen before multiply, state the rounding; expect small
   result changes, so predict their size and direction, show before/after per end point, and get the user's go on the difference.
8. **Stop** when a step needs a design decision (which of two copies is right): that goes to the user with both readings.

## Per project
- 4X engine: guard hashes `tpl tac-guard-off` (templates), named groups through `dotnet run -c Release --no-build --project Bench --
  <group>` (micro-tests); the full suite once at merge by the coordinator. Workers refactor only files they own (worker-merge).
- Line-level replacements with the old line kept as a comment: `mergeflow.py fix FILE --old ... --new ...` (worker-merge/scripts).

## Fails when
- The code has no test reach (the hashes don't touch it): the pin proves nothing there; write a check that reaches it first.
- Behaviour depends on order or timing (threads, dictionary order): identical hashes on one seed are weak; use several seeds and
  read the order rules (engine4x-tactical).

## Related skills
micro-tests (guard hashes, named checks), engine4x-numbers (int conversions), csharp-code-review (the review after), git-hygiene
(one purpose per commit), worker-merge (ownership, mergeflow fix), solve-once (predict first), summarize-logic (read before moving).
