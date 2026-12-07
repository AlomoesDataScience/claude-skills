---
name: repeat-bugs
description: "Our catalogue of repeat bugs (code and process): scope leaks, bypass paths, never-reset state, dead values, hot-loop scans, union-merge resurrection, lock leaks, fixed-but-not-in-effect; each with the check that catches it. Use before coding, reviewing or merging, and after any fix."
keywords: "repeat bugs, recurring bugs, common bugs, bug history, bug catalogue, same mistake again, poka-yoke, scope leak, data only, render only, bypass, side door, lifecycle, never cleared, dead value, double draw, union merge, resurrected line, lock leak, wait loop, fixed but not merged, stale doc, unchecked tool, regression, known bug class"
---

# Repeat bugs - the mistakes we keep making, and the check for each

**Origin (the user 2026-12-07):** "building reference files for good coding standards, and common repeat bugs is a good idea." / "You also
should check our history of making and fixing bugs. A good one fresh in mind is when we changed how mapping works, we changed how
rendering works for some reason, probably because I didn't specify this was a data only thing to change. No problems."
The catalogue: `reference/catalogue.md` (10 code classes C1-C10, 11 process classes P1-P11, each with cases and a check).

## The method
1. **Before writing code:** skim the class names (C1-C10). State the change's scope in one line (C1: data / render / UI, which files).
2. **Before reviewing or merging:** run the checks for the classes the diff can hit: new state bit -> C4; new pipeline -> C2 (every writer
   of that state); new type path -> C3; loop inside a per-element step -> C6; a union merge -> P1 and P2.
3. **After a bug is fixed:** does it fit a class? Add a case line (date, file, one line). If it's the second case of a new kind, add a
   class with its check. If a class gets a third case, its check isn't working: make it automatic (a SelfTest, a script check, a
   mergeflow step), not just a line here (standard-failures).
4. **When reporting a fix:** use the status words of P5 (merged / unmerged / behind a switch / doc only), never just "fixed".
5. **Weekly:** count cases per class since last week (continuous-improvement); the top class gets a poka-yoke job on the board.

## Fails when
- A bug is new in kind: no class matches; the solve-once read finds it, and it enters here only on its second case.
- The catalogue grows past use: keep classes broad; cases are one line each.

## Related skills
coding-standards (the rules that prevent these), csharp-code-review (review checklist), solve-once (how to fix), worker-merge (P1-P2),
counterfactual-testing (C3, C7, C10), churn-fix (C6), logic-check (C8), redundant-docs (P6), standard-failures (when a check fails)
