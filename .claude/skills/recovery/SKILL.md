---
name: recovery
description: "Backups and restores for the workspace: what git remotes and releases cover and what they miss, the 3-2-1 rule, test restores, recovery from Trash or git. Use when something is lost, before risky changes, or reviewing backups."
keywords: "backup, back up, restore, recover, lost file, deleted by mistake, trash, gio trash, undo, snapshot, 3-2-1, offsite, git remote, recovery, disk failure, rsync, archive copy, data loss, restore test, reflog"
---

# Recovery (backups and restores) - know what is covered, test the restore

**Origin:** drafted by skillspam1 2026-12-07 from the user's ask to fill out obvious best practices. House rules it rests on: never
throw out code (memory `never-throw-out-code.md`, the user 2026-11-17: "We do not throw out code. EVER"), `gio trash` not `rm`.

## The method
1. **Know the coverage map** (keep it current in this skill's Per project section). For each kind of material: where the master
   is, where the copies are, and when a copy was last checked. Typical gaps: things not in any git repo (memory, `.claude/`
   skills until exported, large data, game saves, downloads), and uncommitted work in worktrees.
2. **3-2-1 as the target:** three copies, on two kinds of storage, one away from this PC. A git repo pushed to GitHub covers
   committed code; it does not cover what is gitignored or uncommitted. The Trash is on the same disk: it guards against a
   wrong delete, not against a disk failure (memory `bulk-download-cleanup.md`).
3. **Before a risky change** (mass move, cleanup, re-sort, migration, script that writes many files): make a dated copy or
   a commit on a wip branch first, list what will change, and show the user the concrete tree for layout changes. Prefer moves into
   a holding folder (cleanup skill) over deletes.
4. **Restore, in order of cheapness:**
   - Editor or tool's own undo; the file's "as it was" comment lines.
   - Trash: `gio trash --list`, then `gio trash --restore trash:///NAME` (or move it back from `~/.local/share/Trash/files/`).
   - Git: `git log --all -- PATH`, `git show <commit>:PATH > PATH.restored` (never overwrite the current file blind),
     `git reflog` for lost commits or branches, `git stash list`.
   - Remote copies: the GitHub repo or its releases; the claude-skills export for skills.
   - Session archives and transcripts for text that was only in a conversation (archive-dive).
5. **Restore beside, then swap:** restore into `NAME.restored`, diff against the current one, then let the user choose; never
   overwrite newer work with an older copy.
6. **Test a restore** now and then (continuous-improvement schedule): pick one file from each kind, restore it from its backup,
   compare checksums. A backup never restored is a hope, not a backup.
7. **Record** a real loss and its recovery as a nonconformity (continuous-improvement) with the gap it showed.

## Per project
- Code repos and remotes: memory `github-repos.md`. Builds live as GitHub releases.
- Skills: the public claude-skills export (skill-portability gate) is the off-PC copy of exported skills.
- Data worth keeping: data-archival (MANIFEST.jsonl with sha256) makes restores checkable.
- Unknown (ask the user): whether a whole-disk or home-folder backup exists (external drive, cloud), and where memory and
  `.claude/` are copied off this PC.

## Fails when
- The loss is in a game save or a client's system: their own backup rules apply; never touch ongoing games (memory `dominions-work.md`).
- A restore needs credentials or a service only the user has: hand over the exact steps, don't work around it.

## Related skills
data-archival (manifests, sha256), cleanup (holding folder, reversible), git-hygiene (commits as restore points), archive-dive
(finding old text), library-intake (where things belong), continuous-improvement (scheduled restore tests, NCs).
