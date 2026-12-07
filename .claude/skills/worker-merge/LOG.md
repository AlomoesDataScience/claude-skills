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

## 2026-12-05: a duplicate session after a restart made two writers in one worktree
- Seen: after "the previous session ended", the running workers were auto-restarted from their transcripts, and a second copy of the
  coordinator session ran in the background ("Session handoff continuation (4)"). A second writer edited dice1a's worktree while the
  restarted dice1a did too: Dice.cs overwritten, ~36 files edited with the same naming. dice1a saw foreign edits, stopped, reported.
- The user's reading (verbatim): "Oh yeah, so uh, I think if I press the background hotkey it accidentally duplicates things."
- Fix / rule: after any restart or "restarted from saved transcript" notice, run ListAgents FIRST; a peer session started at the same
  time = a copy: ask it (or the user) to stop before any worker writes on. Briefs already say "stop if edits appear that aren't yours" -
  keep that line: it caught this. A worktree with two writers is restarted clean (save its patch first), never merged.

## 2026-12-06: a reused slug overwrote a finished job's notes and card (air1)
- What: I briefed a new job "air1" on 2026-12-06 though "air1" had run on 2026-12-05 (pilot-skill fixes). Same notes path
  (.claude/agent-notes/air1.md) and card (plans/code-cards/air1.md); the new worker's first command `printf > notes` and a card
  `cat >` replaced both. It reported the notes loss; not the card.
- Recovered: both rebuilt from the old worker's transcript (subagents/agent-ac5c2424...jsonl: its Write + every append, replayed in
  order; 6,431 bytes = the size it had) -> agent-notes/air1-2026-12-05.md, code-cards/air1-2026-12-05.md.
- Fixes: mkwt.sh refuses a slug whose worktree, notes or card exists (FORCE=1 to reuse on purpose); the brief footer says notes and
  card are APPEND ONLY and an existing file at start = stop and report a slug clash. Also: mkwt.sh hid `git worktree add` errors, so
  an existing worktree would have been silently reused (not what happened this time: src-air1 was fresh at 6b4c753).
- Rule: new slugs per job, never per topic: air3, forces5... check `ls .claude/agent-notes plans/code-cards` before naming.

## 2026-12-06: union merge kept a replaced line (TacView.cs DrawTokens/DrawAir drawn twice)
- map4 replaced `DrawTokens(ctx); DrawAir(ctx);` with `if (LayerOn(..))` versions (old lines commented). A later union merge
  kept the old live lines too, so tokens and air drew twice every frame (double alpha; the V panel couldn't hide them). Found by map6.
- Fix: commented the duplicates. Lesson (the "Fails when" in SKILL.md, seen for real): after a union merge, grep each union file for
  a live line that also appears as a "... as it was" comment: `grep -n "as it was" FILE` then check its live twin is gone.
- 2026-12-06 ~15:53 CST: a worker's kill/pgrep command raised a prompt the user had to see ("bash block" / "yeah it's a worker using kill
  commands or something"). geo1 had earlier used `pgrep -f`, which matched and killed its own shell. Rule sent to every running
  worker: no kill, pkill, killall or pgrep -f at all; to stop your OWN run, `kill PID` only for a PID your own command started
  (from `$!` or a `ps` line you read), never a process of another worker or the coordinator. Put it in common-footer.txt.

## 2026-12-06: re-merging a worker that was resumed after its first merge (lag1 -> lag1b)
- Problem: the resumed worker's worktree still had its first round's lines as the base, so mergeflow saw (a) NEW-CLASH on its own new file
  (main held round 1, the worktree round 2) and (b) a union merge in TacView.cs that kept round 1's live line in front of round 2's
  replacement (two live unfold loops).
- Fix used: main's Lag1Tree.cs was an exact prefix of the worker's, so the worker's file was taken whole; for TacView.cs the worker's whole
  method was taken after a script checked every line of main's method appears in it (live or commented). Backups in premerge-mf/lag1b-manual.
- Rule: when resuming a merged worker, make a fresh worktree (mkwt.sh SLUGb) from main instead, or expect this and check the union files'
  methods for twins.

## 2026-12-06: a union merge resurrected a replaced default (lethal2 after the mem1 flip)
- What: lethal2's worktree was made before TAC_MEM1's default was flipped on (a line REPLACED in Program.cs and UiOptions.cs). Its
  union merge of those registry files re-added the old "default off" lines next to the new ones. UiOptions failed to build (duplicate
  field); Program.cs built fine and would have silently set Mem1On back to OFF (the later assignment wins).
- Fix: diff each union file against the premerge backup and look for added lines not belonging to the worker
  (diff BACKUP/FILE FILE | grep '^>' | grep -v SLUG); comment them out. Rule: after flipping any default (mergeflow fix), every
  worker whose worktree predates the flip needs this check at merge. PROPOSAL: mergeflow merge prints "foreign added lines" per
  union file automatically.

## 2026-12-06: my own wait loop ran 4 h for nothing (the user: "You have a shell running. Why?")
- What: a background wait `until [ -s FILE ] && ! pgrep -f "mergeflow.py check"; do sleep 15; done`. pgrep -f matches its OWN
  bash command line (which contains "mergeflow.py check"), so the loop could never end. It ran from ~17:50 to ~22:00 until the user
  asked. I had forbidden pgrep -f to workers and used it myself.
- Fix: stopped by its task id. Rule (for me too, not only workers): never pgrep -f in a wait; wait on a done file or a PID
  (`while kill -0 PID`), and give every wait a timeout. Every background wait I start gets checked at the end of the turn.

## 2026-12-06: reused job slug (ui1) caught by the slug-clash stop
- What: I briefed a UI audit as "ui1"; ui1 was yesterday's UI rebuild job. The worker found agent-notes/ui1.md, stopped as briefed,
  wrote nothing. The poka-yoke worked; the cause was mine (no slug check before spawning).
- Fix: before any spawn, `ls .claude/agent-notes/SLUG.md` must fail (slug unused). Restarted as uiaudit1.

## 2026-12-07: my brief's hand-written flock leaked the build lock (NC-12)
app1's brief told it to publish with `flock LOCK sh -c 'exec 9>&-; dotnet publish ...'`. flock holds the lock on its own fd (3), not 9, so the compiler server the publish started inherited it and held the lock until it idled out; aot1's build waited 461 s (aot1 traced it: VBCSCompiler pid with fd 3 on the lock, parent 1). Fix: dbuild.sh takes DBUILD_VERB=publish|test; the footer template says never write flock. Same class as NC-10 (a lock handle leaking to a long-lived child): the check is `ls -l /proc/<server pid>/fd | grep lock` when a build waits with an empty .who file.

## 2026-12-07: looping shells left behind (the user)
The user: "there's an issue with workers leaving shells running that are just looping." At the check, the only loop alive was MY RAM logger (bounded by timeout 3600 but still running after the batch). Fix: worker-management/scripts/leftovers.sh at every close-out and in the brief footer ("leftovers: clean" in each report). Class: repeat-bugs P4.
