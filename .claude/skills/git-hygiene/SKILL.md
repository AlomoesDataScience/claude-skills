---
name: git-hygiene
description: "Git hygiene for our repos: branch rules (wip/<date>-<topic>, version lines like 5.X, never main unreviewed), what to stage, commit message shape, the conditional commit go, pushes and tags. Use when committing, branching or pushing."
keywords: "git, commit, commit message, branch, wip branch, main, push, pull, stage, git add, gitignore, tag, version branch, 4.X, rebase, amend, reset, stash, worktree, attribution, co-authored-by, git hygiene, never main, repo"
---

# Git hygiene - branches, commits and pushes the house way

**Origin:** drafted by skillspam1 2026-12-07 from the user's ask to fill out obvious best practices. The rules it gathers are the user's,
found verbatim in memory `github-repos.md`: "When you make a mistake, DO NOT PUT IT ON MAIN." (2026-11-17, rule) and "put it in a
branch called 4.X, when we get to 5.X we're going to go through and archive or depricate all the old stuff." (2026-12-04); and in
memory `irreversible-actions.md`: "the commit I ok'd assumes it works properly, obviously wait for comfirmation." (2026-12-04).

## The method
1. **Commit only on the user's go**, and a go is conditional: it covers work that passes its checks (no new suite failures, guard
   hashes unchanged). New failures = hold, find the cause, fix, re-check, then commit under the same go. A fix that changes the
   design needs a new ask. Workers never commit, push or move branches unless their brief says so.
2. **Never main unreviewed.** Unreviewed or suspect work goes on `wip/<YYYY-MM-DD>-<topic>`; a project's current line of work may
   live on a version branch (4X engine: `5.X` since early December 2026; `4.X` before; always check `git branch --show-current`). Main only after the user's review. Check `git branch --show-current` before every
   commit; on main = branch first.
3. **Look before staging.** `git status --short` and `git diff --stat`; stage named files, never `git add -A` blind. Check the
   list for: build output (bin/, obj/, release/), saves, logs, large data, files holding someone else's game assets (those repos
   stay private), and secrets (secrets-privacy: run its scan on the staged diff).
4. **One purpose per commit.** A refactor and a behaviour change go in separate commits (safe-refactor), so a guard-hash change
   points at one commit.
5. **Message shape:**
   - First line under ~70 characters: what changed, in the project's prefix style (4X engine: the milestone, `M3a: ...`).
   - Body: why, what was checked (suite line, hashes, run stamp), what is NOT done; refer to the ledger id or plan item.
   - End with the attribution lines the session gives (Co-Authored-By), nothing else invented.
6. **Never rewrite shared history.** No `push --force`, no rebase or amend of pushed commits, no `reset --hard` over uncommitted
   work (house rule: never throw out code). To undo, make a new commit that reverts. A stash is a hiding place: name it
   (`git stash push -m "..."`) and say so in the hand-off.
7. **Push** only to the remote the repo map names, only the branch you mean (`git push origin <branch>`), and only when the user asked
   for a push. Local-only branches stay local until he asks.
8. **Tags and releases** come from the release-checklist, never ad hoc.
9. **Worktrees** for parallel workers come from `mkwt.sh` (worker-merge); a worker detaches at the named commit, never moves a branch.

## Per project
- Repo map (which folder is which GitHub repo, private or public): memory `github-repos.md`.
- 4X engine: commit from `src/`, milestone prefix, run stamp in every run file (`Bench/RunStamp.cs`) records commit, branch and
  uncommitted files: quote it in the commit body (engine4x-dev).
- Skills repo (claude-skills, public): export only through skill-portability's gate, push main only with the user's OK.

## Fails when
- A repo has its own CONTRIBUTING or branch rules (a client repo such as the Political Wiki): those win; ask if they clash.
- The user asks for a direct main commit himself: do it, and note in the message that it was his call.

## Related skills
engine4x-dev (4X commit and release recipe), worker-merge (worktrees, merges, mergeflow.py), safe-refactor (one purpose per
commit), secrets-privacy (scan before staging), release-checklist (tags, releases), license-check, delegate (irreversible steps).
