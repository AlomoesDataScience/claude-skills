---
name: csharp-code-review
description: "Review checklist for C# changes in our .NET projects: correctness, no floats in sim code, determinism, step order, hot-loop allocations, toggles and guard hashes, as-it-was comments, naming. Use when reviewing a diff before merging or committing."
keywords: "code review, review the diff, review checklist, pull request review, c#, csharp, .net, dotnet, review worker code, merge review, determinism, floats, allocation, hot loop, linq, naming conventions, pascalcase, nullable, overflow, checked, threading, race, toggle, as it was"
---

# C# code review - the checklist for our diffs

**Origin:** drafted by skillspam1 2026-12-07 from the user's ask to fill out obvious best practices. The user reviews all code (memory
`the user-ai-and-design-roles.md`); this checklist is the review Claude does first, so his review finds design questions, not slips.

## The method
Read the diff by method (context-hygiene `peek`), not whole files. Go down the list once; write each finding as file:line, the line
quoted, what is wrong, a proposed fix. Severity: **block** (wrong result, crash, non-determinism, deleted code), **fix** (churn,
naming, missing check), **note** (style).

1. **Intent.** What the change claims to do (brief, plan item, ledger id). Every hunk serves it; anything else is out of scope.
2. **Never thrown out.** No deleted or overwritten code: replaced lines stay as comments `// ... as it was (<feature>, <date>)`
   with the new line under. A removed file or method is a block.
3. **Numbers** (engine4x-numbers): no `float`/`double` in sim code; integers or fixed point with the project's scale; widening
   before multiply (`(long)a * b`), rounding direction stated, division by zero guarded, overflow considered at the largest world.
4. **Determinism.** Seeded RNG only, passed in, never `new Random()` or `DateTime.Now` in sim; no iteration over `Dictionary`/
   `HashSet` where order changes a result (sort or use ordered lists); no `Parallel` writes to shared state.
5. **Step order and threading** (engine4x-tactical): decide from one snapshot, act after; effects applied at the step's end; no
   reading another side's half-updated state. Parallel loops write only to their own slot.
6. **Allocations in hot paths** (churn-fix): no LINQ, closures, `new List` or boxing inside per-step or per-element loops; kept
   buffers cleared and reused; strings built only for output.
7. **Toggles and guards.** A new behaviour sits behind a toggle (default as the plan says), registered where the project registers
   toggles; the all-off hash must not move. If it moves, the change is not behind its toggle.
8. **Correctness basics** (logic-check): units, signs, both sides of a transfer, bounds, off-by-one, copied lines with a name left
   unchanged, null and empty cases, early returns that skip bookkeeping.
9. **Errors.** No swallowed exceptions (`catch {}`); data load fails loud with the file and key (json-validation).
10. **Naming and shape** (.NET conventions): PascalCase types, methods, properties, constants; camelCase locals and parameters;
    `_camelCase` private fields if the file already uses it (follow the file over the rule); names say the unit (`rangeM`,
    `costMilli`). A method over ~80 lines or a file mixing jobs = note, not a block.
11. **Tests.** A named micro test for the new behaviour with its prediction in the message (micro-tests); counterfactual checks
    where a cause was added.
12. **Comments.** Origin of a rule (the user's words, source page) kept; no comment that contradicts the code.

## Output
A short table (severity, file:line, finding, fix), the count per severity, and one line: "safe to merge / needs fixes / needs
The user" with the reason. Model code findings from a worker go to the coordinator; Claude does not fix another writer's file.

## Fails when
- The diff is generated code or a mass rename: review the generator or the rename rule instead (safe-refactor).
- The bug is in what is NOT in the diff (a caller that now gets a new value): grep the callers of every changed signature.

## Related skills
logic-check (correctness list), summarize-logic, solve-once, engine4x-numbers (number standard), engine4x-tactical (step order,
toggles), churn-fix (allocations), micro-tests, worker-merge (where review sits in a merge), safe-refactor, critique (saying it plainly)., coding-standards (the rules), repeat-bugs (bug classes)
