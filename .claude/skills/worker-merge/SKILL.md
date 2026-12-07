---
name: worker-merge
description: "Prevent and resolve merge problems when several worker agents change one codebase: file ownership, base worktrees (mkwt.sh), shared registry files, three-way merge (wmerge.py), the problems log. Use before spawning code workers and when merging their work."
keywords: "mergeflow, merge tool, settle conflicts, line fix, merge, worker merge, agent merge, worktree, mkwt, wmerge, git merge-file, union merge, conflicts, toggle files, registry files, parallel agents, integration, rebase, base snapshot, merge issues, worker problems, worker log"
---

# Worker merge - keep parallel workers' code mergeable

Status: active (2026-12-04). **Origin:** the user 2026-12-04: "we need to preempt worker product merge issues, so I'll have you write
up a solution for that as a skill." / "We also want to document any problems and fixes with the worker system, and obviously
incorporate that into our skill." Every problem met and its fix goes in `LOG.md` (this folder), and the method below changes
when a fix is general. Spawning rules (when, briefs, budgets) are in agent-standards; this skill is the code-integration part.

## 1. Before spawning (prevention)
1. **One owner per file.** Each brief lists the files the worker may write and the files other workers own ("do not touch").
   A file two workers both need: give it to one, or run them one after the other.
2. **I make the worktree, not the worker** (`scripts/mkwt.sh SLUG [COMMIT]`, 4X engine paths): a git worktree of src at the
   commit, with the main tree's uncommitted work rsynced in and STAGED. The worker's own work is then exactly the unstaged
   `git diff` plus untracked files. The brief says: never `git add/commit/stash/checkout` there. Put worktrees INSIDE the
   project folder (`<project>/.claude/worktrees/src-SLUG`) so data lookups that walk up the tree (Kursk vehicle files) work.
   Spawn without `isolation` (isolation makes a worktree of the outer repo; LOG 1-2).
3. **Shared registry files take additions only.** In the 4X engine every feature adds lines to the same six files (toggle in 4
   places: Bench/Program.cs, App/UiOptions.cs, App/OptionsMenu.cs, App/TacView.cs; one SelfTest call line; events.loc.json).
   Briefs say: add your lines after the named anchor (the last feature's lines), never edit others' lines. wmerge merges these
   files with `--union`, which keeps both sides' added lines. Long-term fix (PROPOSAL, plan item E1): toggles and check classes
   discovered by attribute/interface and per-feature loc files, so features stop sharing files at all.
4. **Every brief carries the current all-off env list** (all toggles so far + the worker's new ones) and the current known-fail
   list, so a worker can tell its own failures from the base's.
5. **Machine gate:** every build goes through `scripts/dbuild.sh` (a machine-wide lock: one build at a time; the user 2026-12-07
   "The proposal for one build is good."; measured in `.claude/processes/kaizen/2026-12-07-build-speed.md`). RAM is the limit (4X box: 7 GB). Cap at 3 heavy workers + 2 light read-only reviewers, builds ONE at a time through the lock (2026-12-07; as it was: "Cap at 3 code workers + 1 doc worker, at most 2 of them building at once (2026-12-06, worker-management)"); publish and test too: `DBUILD_VERB=publish dbuild.sh ...`, never a hand-written flock (NC-12); briefs say check `free -g` before a
   suite and wait (Monitor until-loop) under 2 GB. Build with `-p:UseSharedCompilation=false` so no worker kills a compiler
   server another is using (LOG 8).
6. **Batch merges when the check is expensive** (the user 2026-12-07: "We're also gonna slow merge tests possibly because we want to merge
   once and not 10 times if it's expensive."): `mergeflow merge` each finished worker as it lands (cheap), but run `mergeflow check`
   (build + guard hashes, ~1 min; `--suite` ~15 min) once per batch, after the last worker of the batch is in. A merge conflict or a
   worker another depends on still gets checked at once. Copy: kaizen/2026-12-07-build-speed.md.
   As it was: 6. **Merge early and often, smallest first.** New workers start from the newest merged state (mkwt.sh again). A worker already
   running is not rebased; its diff merges three-way later.

## 2. Merging a report
1. **Verify 2-4 of its claims in the code** before merging (each file:line it cites; fire.json yieldTo, etc.).
2. **Dry run:** `python3 -I scripts/wmerge.py WORKTREE MAIN` (git worktree) or `--base BASEDIR --work WORKDIR MAIN` (a worker
   that had to copy files). It prints per file: take worker / merged / union merge / CONFLICTS / already in / new file.
3. **Apply:** add `--apply --backup $CLAUDE_JOB_DIR/tmp/premerge-SLUG`. Conflicts leave markers: resolve by hand, then grep
   `<<<<<<<` = 0. "already in" = this worker was merged before (the guard stops union merge duplicating lines).
4. **Check:** build; the all-off hash (unchanged battle); the full suite; compare the fail list with the worker's.
5. **Record:** the doc section (built, merged uncommitted, numbers), the status plan line, a LOG.md entry for anything new.
6. **Commit only on the user's go** (irreversible-actions); probe strip first (engine4x-dev).

## 2a. One command: mergeflow.py (2026-12-05, the user: "build a proper merge tool? Reduces token usage.")
- `scripts/mergeflow.py merge PROFILE SLUG ... [--apply]`: wmerge `--resolve` per worktree (hunks where one side only added lines
  are settled: the other side plus those lines), backups made automatically, new default-on toggles added to the all-off list.
  Stops at an unsettled conflict.
- `scripts/mergeflow.py fix FILE --old "LINE" --new "LINE" [--apply]` (the user: "overwrite specific lines with specific lines in case of a
  conflict or an impropper merge"): the old line stays as an "as it was (merge fix)" comment in code; `--hunk N --take main|worker|both`
  settles a conflict block.
- `scripts/mergeflow.py check PROFILE [--suite]`: marker scan, build, guard hashes (all-off must match; all-on vs last run), suite
  in the background with a done file. 4X profile: `Projects/Our Games/4x Game Engine/plans/merge-profile.json`.
- First use 2026-12-05: flame2 in 2 calls with 4 output lines (the hand way: about 6 calls and a conflict read).

## Fails when
- Two workers change the same lines of a non-registry file: wmerge reports CONFLICTS; resolution needs reading both designs.
- A worker's change depends on another unmerged worker's change: merge order matters; merge the dependency first.
- Union merge on a file where a worker REPLACED a line (not only added): both versions survive. Check union files' diffs for
  removed lines (the dry run's verdict does not show that yet).

## Related skills
agent-standards (when to spawn, briefs, budgets, the defined agents), engine4x-dev (build, suite, probe strip, commit),
engine4x-tactical (the 4-place toggle recipe), counterfactual-testing, solve-once., templates (tpl tac-guard-off / tac-build / tac-suite)
checklists (after each merge: checklist.py touch the merged files and toggles, tick the rows they complete).

- Lesson (2026-12-05, op2 merge): mkwt.sh stages main's uncommitted work as the worktree base, and the merge diffs against HEAD. So anything that sat in main when the worktree was made and was later removed from main (drill4's stray tpl lines) comes back with that worker's merge. After each --apply, diff against the pre-merge backup and check that every added line belongs to the worker (premerge-mf/<slug>-<time>/).
worker-management (running workers day to day), micro-tests (workers run micro tests; the full suite is the merge run)
