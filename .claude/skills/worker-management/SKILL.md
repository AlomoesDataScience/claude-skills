---
name: worker-management
description: "Run a fleet of worker agents day to day: the queue, the machine limit, starting, mid-run rule changes, restart and duplicate-session recovery, collisions, finishing, A/B model trials. Use when starting, steering, restarting or finishing workers."
keywords: "worker management, manage workers, fleet, workers, agents, queue, capacity, RAM cap, memory, restart, duplicate session, background hotkey, ctrl+b, two writers, collision, stop worker, SendMessage, mid-run, rule change, A/B, Opus, Fable, model trial, roam, worker chain, coordinator, ListAgents"
---

# Worker management - running the workers

**Origin (the user 2026-12-06):** "we also need to set worker management as a skill". The other halves: agent-standards (when to
spawn, the brief, budgets) and worker-merge (getting code back in). This skill is the running of them. Lessons go in
worker-merge/LOG.md.

## 1. The queue
- One work log per project: `plans/worker-chain.md` (4X engine). A line for every queue, start, stop, merge, with the user's words.
- Queue order: what the user asked last, then fixes of verified findings, then the game queue. Dependencies first (dice before rec2).
- Agents only on the user's go (memory parallel-agents); a go for a batch covers that batch only.

## 2. The machine limit
- RAM decides, not CPU. Check `free -m` and the top processes (`ps --sort=-rss`) before starting a code worker.
- Each concurrent build costs ~1.0-1.3 GB (compiler) plus build nodes. 7 GB box: builds run ONE at a time (dbuild.sh lock, 2026-12-07; as it was: "at most 2 building workers at once"), plus
  read-only workers (they cost no build). Start the next code worker when one finishes, not before.
- Workers test with micro tests (micro-tests skill); the full suite is mine, once, at merge.
- **Light reviewers ride on top** (the user 2026-12-07: "get up 2 light weight documentation review workers. I suspect we can afford that
  in combination with our other workers running." / "can you write that as a rule/skill?"): up to 3 heavy workers (code, builds,
  runs) PLUS up to 2 light ones: read-only, no builds, no runs (doc-checker agent, sonnet, ~60k tokens / 25 min budget, one scope
  each, report only). Builds are what cost RAM (all through dbuild.sh, one at a time), so readers add almost nothing; check `free -m`
  > 1.5 GB available first. PROVISIONAL until the 2026-12-07 batch is scored (.claude/processes/evaluations/2026-12-07-workers.md, P6).
  Copy: memory parallel-agents.
- **Default shape: code workers come WITH doc reviewers** (the user 2026-12-07: "the new standard should be documentation reviewers as a default with our 3 code workers. Both are extremely important, and obviously document that 3/2 is just untested limits on our hardware concerns, and should be seen as a per computer thing, obviously we should check how many documentation workers we can run max alongside the 3 code workers.")
  Every batch of code workers gets light doc reviewers by default (scopes: the docs and skills that batch will touch, and the docs
  changed since the last review). The numbers are THIS PC's (7 GB RAM, 12 cores), not a universal rule: 3 heavy + 2 light is the
  first shape that worked (2026-12-07 batch: min 1.4 GB available, no new swap). On another machine, re-measure. The maximum number
  of light reviewers beside 3 heavy is still untested: job J-DOCMAX1 (ramp 2 -> 3 -> 4 -> 5; stop when available RAM < 1 GB, swap
  grows, the usage limit bites, or the findings outrun my fixing).

## 3. Starting
- I make the worktree (worker-merge, mkwt.sh); one writer per worktree and per file.
- Brief in a file for long or shared briefs (A/B pairs share one, with a WT/slug placeholder); the spawn prompt names slug,
  worktree, notes file, scratch folder and "stop at once if edits appear that aren't yours".
- Model per job: the worker-model-choice skill (job -> model table, trials).

## 4. While they run
- **Read-only readers read a pinned copy, not the live main tree** (2026-12-06: I merged dice into src while roam3a-o read it; it
  saw lines appear mid-read). Point readers at a fresh worktree or `git show HEAD:path`, or hold merges until they finish.
- Don't poll transcripts; the completion notice comes by itself. Progress = their notes file (`.claude/agent-notes/<slug>.md`).
- A rule change mid-run (the user's new rule): SendMessage each running worker the change in a few lines, and amend the brief file.
- Permission denials: a worker's denied call is surfaced to the user, never redone by me or another agent (no laundering).

## 5. After a restart (Claude Code ended, "restarted from saved transcript")
- **ListAgents first, before any worker writes on.** A peer session started at the same time is a copy of me; its workers are
  twins of mine. The user 2026-12-05: "I think if I press the background hotkey it accidentally duplicates things" (ctrl+b is now
  unbound in ~/.claude/keybindings.json). Ask the copy to stop (or the user to close it); don't kill Claude processes myself.
- Two writers in a worktree: stop both, save the worktree (diff + untracked tarball, marked "not for merge"), remove it, make a
  fresh one, restart the worker clean. Never merge a two-writer tree. Output files a twin touched: new "(run 2)" file name.

## 6. Finishing
- Verify 2-4 of the report's claims in the code before relaying (agent-standards "After").
- Merge (worker-merge), the one full suite, a log line, then tell the user: findings in plain words, what is pending his go.
- Clean up: the worker's /tmp scratch (check no code inside), its worktree after merge (patch saved first).
- **No leftover loops** (the user 2026-12-07: "there's an issue with workers leaving shells running that are just looping"): at every batch
  close-out run `scripts/leftovers.sh` (looping shells, sleeps, timeouts, compiler servers, build nodes, viewers older than 60 s);
  stop each one that is ours, by PID. Empty output = clean. My own samplers count too (2026-12-07: my RAM logger outlived the batch).
  Briefs require the same check before the final report (agent-brief-footer).

## 7. Model trials (A/B and roam)
- Same brief and same area for both arms; swap order on the next sample. Score: findings, unique findings, wrong findings
  (verify a sample), coverage, tokens, time. Record in the AI best-practices README, one sample = one line, no verdict from one.
- 2026-12-05 roam2: goal-only brief found 8 (5 unique), pathway brief 7 (1 unique) with better structure; one sample.

## Fails when
- The machine is shared with the user's apps: his use moves the RAM line; recheck `free` rather than trust the cap.
- A restart leaves no visible copy but a worker was restarted twice: only its "edits not mine" stop rule catches it.

## Related skills
agent-standards (spawn rules, briefs), worker-merge (worktrees, merging, LOG.md), micro-tests (how workers test), checklists
(tick rows after a merge), solve-once, context-hygiene.
worker-model-choice (which model and effort per job; model trials)
priority (queue order), process-evaluation., leftovers.sh in scripts/ (close-out)
