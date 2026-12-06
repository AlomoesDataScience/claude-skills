---
name: agent-standards
description: "Standards for running Claude subagents with Claude as coordinator: when to spawn, briefs, isolation, one writer per file, shared-machine etiquette, reviewing reports, the defined agents (doc-checker). Use before spawning any agent or when the user asks about agents."
keywords: "subagent, sub-agent, agents, parallel agents, coordinator, worktree, delegate to agent, doc-checker, stale documentation, documentation checker, background agent, agent brief, agent best practices"
---

# Agent standards - Claude as coordinator

**Origin (the user 2026-12-04):** "we might want to set up parallel claude agents with a coordinator ... an agent can run the ground
counterfactuals, an agent can do bug checking ... for now, I'd use it sparingly until I find out the best practices for doing so."
Then: "Maybe make a documentation checker subagent, which checks for and notifies of stale documentation?" and "we probably also
want to skill out standards for managing this". Rule (memory `parallel-agents`): no agent without the user's go.

## When an agent is worth it
- The job is **separable**: its own files, its own question, a clear finished state (a set of checks, a read-only audit, a search).
- It would **flood my context** (many files read, long logs) and only the conclusion matters.
- Not for: one-liners, anything needing the user's live decisions, work on files I am editing, or anything irreversible (commits,
  pushes, deletes, settings). Each agent starts cold and re-reads context, so a small job costs more as an agent.

## The brief (the agent knows nothing I don't write down)
1. The goal and the finished state, in a few lines; the method to follow (name the skill files by absolute path).
2. **Where it may write**: a new file plus at most one hook line in a shared file; model code read-only unless agreed.
   Isolation: `worktree` for any writer (its own git copy); read-only checkers need none.
3. The house rules that apply: never delete or overwrite code (comment old lines), `gio trash` not rm, no commits or pushes,
   build with `nice -n 19 ... -nodeReuse:false`, kill VBCSCompiler by pid (never `pkill -f`), no GUI, nothing left running.
4. **Proposals too** (the user 2026-12-04: "coming up with an idea/proposal should be their task somewhat as well"): a worker may be
   asked for 2-3 alternatives with a recommendation, each marked PROPOSAL with the requirements it serves, its cost and a Fails
   when, kept in its own section apart from the gathered facts. The user and I decide.
5. **What to report** and in what shape (numbers, file:line, pass/fail, which failures were already there). The report is all I see.

## Skills and agents (the user 2026-12-04: "I'm pretty sure the skills don't apply to the subagents, should they?")
- They don't by themselves: the check-skills hook runs on the user's prompts, which an agent never gets, and an agent starts with none
  of my loaded skills. Yes, they should, but only the ones its job needs (each costs its context).
- Two ways: the agent file's `skills:` list (preloaded at start; the CLI's agent schema: "Array of skill names to preload into the
  agent context"), for the skills every job of that agent needs; and the brief, naming task skills by absolute SKILL.md path
  (folder skills such as engine4x-dev live under the project, so give their path).
- `maxTurns:` in the agent file is the hard budget.

## While it runs
- One writer per file across me and all agents. Don't edit what an agent is working on.
- Shared machine: at most one heavy run (the Bench suite, a long battle) at a time per agent; agents use `nice -n 19`.
- Don't kill compiler servers while an agent may be building (its build uses them).
- Don't poll or read its transcript file; the completion notice comes by itself. Never report its results before it arrives.

## After
- Review before relaying: check its claims against the code (read the lines it names), rerun one key number if cheap.
- Merge its worktree changes myself (copy the new file, add the hook line), build, run the suite once, then report to the user.
- Write what worked and what didn't into **Lessons** below (the user is learning the best practice from these trials).

## Defined agents (`.claude/agents/`)
| Agent | Does | Use when |
|---|---|---|
| worker | general delegated job (checks, a feature in its own file, an investigation), usually in a worktree; notes file in `.claude/agent-notes/`, no polling, ~150k budget, maxTurns 150; preloads context-hygiene, solve-once, counterfactual-testing | instead of general-purpose for build or test work |
| doc-checker | read-only stale-documentation audit: status lines vs code, dead references, handoff vs git log, Review copies vs originals, one fact in two places, memory index, docs.py check; reports, never edits | before a compaction or a commit of docs, weekly, or when the user says docs may be stale |

## Lessons (trials)
- 2026-12-04, ground counterfactuals (general-purpose, worktree, background; result pending). The user: "why the gp agent hasn't
  built any documents? It's at 227k tokens spent over 30 mins". Found: (1) the brief never asked for a document (report only, as
  the final message), so nothing on disk showed progress; (2) about 150 calls: ~45 reading model code to trace a G1 symmetry
  result, its own scratch harness in /tmp to run probes fast (outside the brief), and ~12 polls of a long probe ("check flip
  results"), each poll re-sending its whole context. **Fixes for the next brief:** ask for a findings file written as it
  goes (plans/<task>-agent-notes.md; it is the only writer of that file) so the user and I can see progress; say "wait on long
  runs with one blocking call, never poll"; give a budget (e.g. stop and report at ~150k tokens or 45 min); say whether
  scratch projects outside the worktree are allowed.
  Result (2026-12-04): 8 checks (G1 x4 scales, G2, G3, G5, G6) pass, merged into the main tree (suite 3/325, the known air ones);
  no order bug; one design finding (G6: charging T-34s hardly fire on the move). Also: its worktree was made from an old
  snapshot (bd441b2) and it had to detach to the right commit; now in the worker agent's start step. 237k tokens, 34 min.
  The worker agent (`.claude/agents/worker.md`) carries all of these fixes.
  Result (2026-12-04): 8 checks (G1 at squad, platoon, tank scale with a mirror test; G2, G3, G5, G6), all pass; one file + one
  hook line as briefed; model code untouched; no order bug found (named the three mid-step writes in Fire.cs, verified by me);
  a design finding (G6: charging T-34s barely fire on the move, so the Prokhorovka charge never pays). ~242k tokens. Worked: the
  write limits (merge was a copy + one line), "report, don't fix", the known-failures list (it could tell old fails from new).
  Didn't: the worktree came from an old commit (bd441b2, no DogFight.cs); it had to check out a75654c itself. **Next brief: name
  the commit to start from** (or tell it to run `git checkout --detach <sha>` first). Small-fight noise (bimodal squad duels:
  30 seeds = luck) cost it most of its calls: put a seed count rule (>= 200 for squad duels) in counterfactual-testing.
- 2026-12-04, air counterfactuals (worker agent, worktree, background): 10 of 11 items built, 4 model findings (cruise at full
  throttle with no target, raid exposure by time not distance, one battle rng shared by ground and air, gunners that save
  nothing), each with file:line I verified; ~175k tokens, 27 min, notes file kept as it went (worked: the brief's notes file,
  budget, "wait, don't poll", predictions written before runs). **Didn't:** `isolation: worktree` makes a worktree of the repo
  at MY cwd: I launched it from `4x Game Engine/` (an outer repo that ignores src/), so its worktree had no src history, and the
  permission hook refused git on src; it fell back to a file copy in /tmp. **Next brief: launch from src/ (the git root of the
  code), and name the files it must find in the worktree so it can stop at once if they are missing.**

## Related skills
doc-standards (docs.py, labels, one fact one place), doc-capture (how fixes to docs are made), counterfactual-testing (the first
agent job), delegate (acting on the user's behalf), context-hygiene (why agents save context), engine4x-dev (build rules)., templates (tpl agent-brief-footer: the standard rules in one call)

## Lesson 2026-12-04 (suppression-fire worker): isolation gives the wrong repo for src/ work
- `isolation: worktree` makes a worktree of the repo the session starts in (the workspace repo, old snapshot f0805a7), not of the
  nested src/ repo; and the harness's isolation guard blocks the agent's own `git -C src worktree add`. The worker copied src/.git
  (34 MB) to /tmp to make its own worktree. Fix: **for src/ work, create the worktree myself before spawning**
  (`git -C src worktree add --detach /tmp/<slug>-wt <commit>`), name it in the brief, and spawn without isolation.
- A worktree under /tmp lacks the "Build Proposal" folder that TacScenario.VehicleFiles looks for above Bench/bin: add a symlink
  `<wt>/Bench/bin/Release/Build Proposal` -> the real folder after the first build (bin is gitignored), or vehicle checks throw.
- Merging onto the main tree: `git apply --3way` refuses files with local edits (the TEMP probes); use plain `git apply
  --exclude=<clashing file>`, then `--include=<file> --reject` and hand-apply the .rej hunk.

Code integration (worktrees, ownership, three-way merge, the problems log): **worker-merge** skill (2026-12-04).
worker-management (running the fleet: queue, RAM limit, restarts, duplicates, A/B trials), micro-tests (how workers test)
worker-model-choice (which model and effort per job; model trials)
