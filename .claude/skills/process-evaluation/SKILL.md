---
name: process-evaluation
description: "Evaluate how a process turns time into shipped quality: work by priority tier, visible-product rate, lead time, rework, waiting, the bottleneck, from transcripts, git and ledger. Use when reviewing a week or asked where time went."
keywords: "process evaluation, evaluate our process, where did time go, lead time, cycle time, rework, waiting, bottleneck, theory of constraints, value stream, throughput, work in progress, bogged down, time on details, visible progress, retro, retrospective, efficiency"
---

# Process evaluation - where the time went, and what it bought

**Origin (the user 2026-12-06, rule):** "build a process documentation skill AND seperately a process evaluation skill, then evaluate our
process ... We got bogged down a lot last week working on minute details, and our UI still sucks, the game is unplayable".

## Measures (from evidence, never memory)
1. **Work by tier** (priority skill): jobs and hours in each tier over the period (worker-chain.md, git log, the ledger).
2. **Visible-product rate:** changes a player could see or touch per day.
3. **Lead time:** request to verified result, per job; split into working, waiting (on the user, on a run, on a merge) and rework.
4. **Rework:** jobs or merges fixed after (resurrected lines, wrong defaults, crashes), with causes.
5. **Bottleneck:** the step with the longest queue (the user's answers, the suite, my merge reviews, machine RAM). Improving any
   other step does not speed the whole (theory of constraints).
6. **Prediction calibration and skill adherence** (performance-evaluation, skill-evaluation): our process quality signals.

## Method
1. Pull the numbers (cheap: grep and counts, capped output). 2. Name the top three losses with evidence. 3. For each, the cause
(skill-debugging style "why" until changeable) and a fix through solutions-probe. 4. Write the evaluation to
`.claude/processes/evaluations/<date>.md`, the fixes to the ledger. 5. Re-measure next period.

## Fails when
- The records don't hold the measure (hours per job were never logged): log it from now on, estimate the past and say so.

## Related skills
process-documentation, priority, continuous-improvement, performance-evaluation, context-audit, worker-management, work-ledger.
