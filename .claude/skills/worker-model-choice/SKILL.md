---
name: worker-model-choice
description: "Choose the model and effort for each worker agent (Fable, Opus, Sonnet, Haiku): prices, a job-to-model table, our trial results, and how to run and score a model trial. Use when spawning any worker or planning a model A/B test."
keywords: "model choice, which model, worker model, agent model, Fable, Fable 5.2, Opus, Opus 5.5, Sonnet, Sonnet 5.5, Haiku, Haiku 5.5, effort, price, cost, tokens, A/B, model trial, roam, deep read, pathway brief, goal-only brief, subagent model"
---

# Worker model choice - which model, which effort

**Origin (the user 2026-12-06):** "Also create a skill on worker model choice." Earlier (2026-12-05): "is it worth to swap to the new
more expensive claude model here?" / "we have to batch this with many tasks, which implies finding a use case for fable, and letting
it roam until we find the edges." His hypothesis: Fable as a deep reader may need detailed, focused pathways, "contrary to what
anthropic says. We'll test it." Trial log: `Projects/Other Projects/AI Use Best Practices/README.md`.

Profiles of each model (docs vs what we saw) and the light-model answer key: MODELS.md.

## Prices (claude-api skill, cached 2026-11-03; per million tokens, input / output)
| Model | Agent `model` | $ in / out | Notes |
|---|---|---|---|
| Fable 5.2 | `fable` | 8 / 40 | Most capable; long turns; thinking always on; Anthropic: start at effort high, prompts written for older models are often too prescriptive |
| Opus 5.5 | `opus` | 4 / 20 | Default; effort default medium |
| Sonnet 5.5 | `sonnet` | 2 / 10 | lite1s: 4/9 on a known area, stays inside the given files |
| Haiku 5.5 | `haiku` | 0.10 / 0.50 | lite1h: ~1.5/9, one wrong claim; 5x price past 100K prompt |
Judge by cost per finished job (rework included), not per token. A worker's tokens are mostly input (its context re-sent each call).

## Job -> model (defaults; change them when a trial says so)
| Job | Model | Why / evidence |
|---|---|---|
| Code feature or fix in a worktree, with checks | opus | Most of our merged work (air2, rec1, trig1, bg1...); dice1 A/B pending |
| Deep read / bug hunt of a bounded area (8 files, ~2.5k lines) | fable | roam2a/2b: all 8 files read whole, 7-8 real findings each, 0 wrong in the sample checked |
| Review of a finished job (cleanup, a merge, a design) | fable | cleanrev: proved 35 patches restorable in a scratch clone, caught my wrong sizes |
| Design / proposal on a hard open problem | fable | rec2 (running) is the trial |
| Investigation with runs (why X happens) | opus | spread1 (running) |
| Mechanical sweep (list, grep, count, format) | haiku or do it myself | lite1h read files fine; judgement weak |
| Cheap first pass over a bounded area, findings verified after | sonnet | lite1s: 4/9, 0 wrong, at 1/4 of Fable's per-token price |
| Bug hunt needing cross-file depth (follow calls, data, scenarios) | fable (opus on weapons code) | both light models missed the 2 cross-file findings |
| Read-only doc check | doc-checker agent (its own model setting) | |
- **Effort:** leave unset (model default) unless this table or the user says otherwise. Candidates to trial: `low` for mechanical sweeps,
  `high` for Fable deep reads (Anthropic's start point). The Agent tool's `effort` may be set only on such an explicit instruction.
- **Scope beats model for coverage:** roam1 (Fable, whole engine, small budget) read under 4 %; roam2 (Fable, 8 files, ~180k budget)
  read all of it. Give a bounded area and a budget before reaching for a bigger model.
- **Brief style (2 samples: Fable roam2, Opus roam3):** a detailed pathway (read in order, 7 checks per file) gives breadth: more low
  findings, more questions, a coverage table (roam3: 39 vs 15). A goal-only brief finds some deeper single bugs the checklist walks
  past (roam3: 3 mediums only it found; roam2: 5 unique). For a bug hunt: goal brief first, then the 7 checks as a final pass, or run
  both arms when the area matters. The user's hypothesis "pathway helps": supported for coverage, not for depth.

## Running a model trial
1. Same brief, same area, same budget for both arms; one variable only (model, or brief style, or effort).
2. Predict the result before (written in the README line).
3. Score: findings, unique findings, wrong findings (verify a sample in the code), coverage, tokens, minutes, rework needed.
4. Review blind where the output allows (call them A and B), then unmask.
5. One sample = one README line, no verdict; swap the order or area for the next sample; a verdict needs 2+ samples agreeing.
6. Update the table above when a verdict lands, with the README line as its evidence.

## Fails when
- Fable's safeguards stop the worker (2026-12-06, roam3a: "Fable 5.2's safeguards flagged this message", category general_harms,
  on a read of artillery / counter-battery / command code of our wargame; roam3b too, minutes later). The job ends; nothing to resume. Tell the user with the
  message; don't redo the job myself. Wargame code (weapons, casualties) is a known trigger area for Fable: weigh opus there.
- A trial changes two things at once (model and brief): the result says nothing about either.
- Token counts are compared across jobs of different size: compare per finding or per file read, not raw totals.

## Related skills
worker-management (running workers), agent-standards (briefs, budgets), claude-api (live model ids and prices), solve-once
(predict first), context-audit (measuring token use).
