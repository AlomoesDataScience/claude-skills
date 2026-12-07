---
name: task-estimation
description: "Estimate how long a task will take (wall time, tokens, the user's minutes) as a range from past similar jobs, record it as a prediction, score it after. Use when asked how long, planning, or budgeting a worker."
keywords: "estimate, estimation, how long, how long will it take, take, takes, job, duration, minutes, hours, days, time left, time estimate, how many hours, effort, budget, token budget, forecast, deadline, eta, reference class, planning fallacy, calibration, sizing, t-shirt size, will it fit, when will it be done"
---

# Task estimation - a range from past jobs, recorded and scored

**Origin:** drafted by skillspam1 2026-12-07 from the user's ask to fill out obvious best practices. Builds on the ledger's prediction
calibration (`ledger.py calib`) and the standing worker budget (about 150k tokens or 45 minutes per brief).

## The method
1. **Name the unit of work and the done test.** "Draft 10 skills into drafts/, routing file, README" is estimable; "improve the
   skills" is not. Split until each part has a done test.
2. **Reference class first, inside view second** (the planning-fallacy fix): find 2-5 past jobs of the same kind and their real
   cost (ledger records, worker notes in `.claude/agent-notes/`, process-evaluation's lead times, git timestamps). Start from
   their median; only then adjust for what is different this time, and say why.
3. **Give a range, not a point:** likely and a pessimistic bound (roughly the 50th and 90th percentile). Name the biggest
   unknown that sets the upper bound (a build that may fail, data not yet seen, a decision only the user can make).
4. **Estimate three currencies separately:**
   - **Wall time** (includes builds behind the build lock and waits for the user).
   - **Tokens / context** (reading big files, compactions: a job that will need a compaction costs a re-read).
   - **The user's minutes** (reviews, decisions): the scarcest; say how many decisions and documents reach him (human-interface).
5. **Add known overheads explicitly:** build lock waits (one build at a time on this PC), the full suite once at merge, review
   and fix rounds (past rework rate), hand-off writing.
6. **Record it as a prediction** before starting: ledger record `kind=prediction` with the range and the done test (or a line in
   the plan file). Workers: a line in the notes file.
7. **Score it at the end:** actual vs range; hit, miss low, miss high; one line on why. `ledger.py calib` shows the running
   calibration; if most misses are low, widen future ranges by that factor rather than promising to be faster.
8. **Re-estimate at the half-way mark** and tell the user at once if the pessimistic bound will be passed (andon), with the choice:
   cut scope, more time, or stop.

## Rules of thumb (replace with our own numbers as calib fills)
- Reading code costs more than writing it in this workspace; a "small fix" in unread code includes the read.
- A job that waits on the user has no wall-time estimate without his availability: say "N minutes of work + his review".
- Parallel workers cut wall time, not tokens; the merge adds a step (worker-merge).

## Fails when
- The task is novel with no reference class: give the range as wide as it honestly is, and set a checkpoint to re-estimate
  after the first step instead of a final number.
- The estimate becomes a target that changes the work (cutting checks to hit it): quality comes first; report the overrun.

## Related skills
planning (the plan the estimate belongs to), work-ledger (prediction records, calib), process-evaluation (lead times, rework),
priority (time-to-ship drives order), worker-management (budgets in briefs), human-interface (the user's minutes), performance-evaluation (prediction calibration).
