# Worker system: problems and fixes

Status: active (2026-12-04). One entry per problem: what happened, the fix, where the fix now lives. Newest at the bottom.

1. **isolation: worktree gave the wrong repo** (2026-12-04, suppression-fire, defensive-fire, rear-gunners): the harness made a
   worktree of the OUTER workspace repo (old snapshot f0805a7 / bd441b2), with no current src. Fix: I make src worktrees with
   mkwt.sh before spawning and spawn without isolation. Lives in: SKILL.md 1.2, agent-standards lesson.
2. **Workers may not run `git worktree add` on src** (same day, all three): the harness's isolation guard refused git aimed at the
   shared checkout. Workers worked around it by copying src/.git (34 MB) or rsyncing a copy. Fix: as 1.
3. **Copies without git leave no diff** (defensive-fire): only a base copy to diff against. Fix: wmerge.py --base/--work mode.
4. **Worktrees under /tmp broke data lookups** (all three): TacScenario.VehicleFiles walks up for "Build Proposal/..."; the
   vehicle checks failed, G5/G6 were skipped; a bin symlink did not help (the host resolves it). Fix: worktrees inside the
   project folder. Lives in: SKILL.md 1.2.
5. **`git apply --3way` refused files with local edits** (merging 3a): the main tree's TEMP probes made Fire.cs and
   Program.cs "not match index"; the whole apply aborted. Workaround that day: plain apply per file + --reject + hand-applied
   hunks. Fix: wmerge.py merges each file three-way with git merge-file against the base blob.
6. **Adjacent additions conflicted in the toggle files** (merging 2b and 7b after 3a): every worker added its toggle lines after
   the same anchor; 5 files rejected per merge, hand-inserted. Fix: union merge for registry files (wmerge UNION set); long-term
   E1 (discovery, no shared files).
7. **Merging the same worker twice would duplicate lines** (found testing wmerge on the merged 2b copy): union merge re-adds
   lines already there. Fix: wmerge's "already in" guard.
8. **Workers killed the shared compiler server** (defensive-fire: "may have stopped another session's compiler server"): all
   builds share one VBCSCompiler by pipe name. Fix: build with -p:UseSharedCompilation=false; don't kill VBCSCompiler.
9. **`pkill -f` used once against the rule** (rear-gunners): it matched only its own runner. Fix: rule repeated in briefs; it is
   in the worker definition.
10. **RAM: 7 GB with 2 GB free** (2026-12-04, 4 workers + a whole-day run): suites risk OOM. Fix: cap 3 code + 1 doc worker,
    free -g gate in briefs. The user cleared RAM (closed apps) the same day.
11. **Worker spent 227k tokens in 30 min with no document written** (2026-12-03, a general-purpose agent): no notes file, no
    budget. Fix: the worker agent definition (notes file, budget, no polling). Lives in: .claude/agents/worker.md.
12. **A brief named a folder that is a file** ("Basic Screen and Modular UI Work", ui gatherer): harmless, but a brief's paths are
    facts. Fix: ls the paths I name before sending a brief.
13. **Interim "waiting on its own background work" notifications** (rear-gunners): not a report; no action until the hand-back.
14. **A worker's check failed on staging, not the model** (3a whole fight 1; 2b D2 first run; 7b RG7 first bar): workers wrote
    predictions first and stopped after two surprises, as the brief said. Keep: predictions-first and the two-surprise stop.
15. **A read-only worker made one web call its brief forbade** (5x-survey, 2026-12-04: `gh release list` on the user's own repo, to check
    which release folders are published; it said so in its report). Harmless, but briefs are rules. Fix: briefs that forbid web
    say "no network, including gh"; when a worker needs outside facts, it lists them as questions instead.
16. **Too many workers for the user's review speed** (2026-12-04: ~14 workers in an afternoon, ~40 questions; the user: "you're pushing a massive amount of workers"). Fix: no new worker while REVIEW PLEASE HERE has >10 open questions; max 3 questions per worker report; build answered items before new proposals.
17. **My brief told a worker to kill VBCSCompiler** (gunfix, 2026-12-04: the brief's build line ended in a kill loop; it ran before my no-kill message and may have killed other workers' compiler server). Fix: briefs carry the build line `-nodeReuse:false -p:UseSharedCompilation=false` and NO kill commands, ever; check the brief template before sending.
18. **Workers' wait loops that never end** (found 2026-12-04 by the user in Task Manager: `sleep 5`/`sleep 10` forever). A worker's
    Monitor/Bash loop `until ! pgrep -f "PATTERN"; do sleep 5; done` matches ITS OWN wrapper shell (the pattern is in its command
    line), so it waits forever, even after the worker finished (rear-gunners, lendlease-oob). Fix: briefs say wait on a PID
    (`while kill -0 $PID`), a done-file, or `pgrep -f "[P]ATTERN"` (the bracket stops the self-match); after a worker reports,
    list its leftover loops (`pgrep -x sleep` -> parent cmdline) and stop them by PID.
19. **Question caps lifted** (the user 2026-12-04 evening: "you can uncap the questions, actually, I can answer a lot of questions."). The bottleneck was documents to read, not questions. Keep: labelled blocks with defaults, in REVIEW PLEASE HERE; no doc reading for him.
