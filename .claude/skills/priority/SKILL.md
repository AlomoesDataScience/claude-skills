---
name: priority
description: "Choose what to work on next by time-to-ship and quality: force multipliers first, then the path to a playable visible product, then depth, tuning last; state the call and what waits. Use when picking or ordering jobs."
keywords: "priority, prioritise, prioritize, what next, work on next, what to work on, next work, build time, time to build, cut time, force multiplier, cut build time, leverage, time to ship, ship yesterday, legendary quality, freeze tuning, no number fiddling, playable, unplayable, UI sucks, demo, bottleneck, critical path, queue order, minute details, bogged down"
---

# Priority - the call: what cuts time most, what waits

**Origin (the user 2026-12-06, rule):** "I want you to build a priority skill. I need you to be able to say hey, this will cut our time to
build a metric ton, I will not work on fiddling with numbers until that is complete, because I am optimizing output for time and
quality." And: "We got bogged down a lot last week working on minute details, and our UI still sucks, the game is unplayable, and
you legitimately think it will take until January or later to build this thing, and that's not alien enough." The frame: "we need
to get out product that is legendary quality out yesterday."

## The order (a job's tier decides, not its interest)
1. **Force multipliers:** work that cuts the time of every later job (a merge tool, a ledger that verifies itself, a test
   that replaces a battle run, a UI harness that shows a change in seconds, a generator instead of hand data). Ask: how many
   later hours does this save, across how many jobs?
2. **The critical path to a playable, visible product:** the thing a player touches (UI, controls, the loop from order to
   result, readable feedback). An unplayable game hides every system behind it; nobody can judge a model they can't play.
3. **Unbalanced pairs and missing causes** that bend results a lot (gap-audit's top rows).
4. **Depth and new systems.**
5. **Tuning numbers:** last. A number is not tuned while a tier 1-3 item is open on the same path, except a sourced
   correction that takes minutes.

## The call (write it in these words, every time a queue is set)
"Next: X, because it cuts about N hours from Y later jobs (or: it is on the path to playable). Not touching: Z (tier k) until X is
done." Give the hours as a band with the reason; a guess without a reason is not a call.

## Checks
- **Bog-down alarm:** more than two jobs in a row in tier 4-5, or a day with no change a player could see, means stop and re-run
  this skill. Measure with process-evaluation (share of jobs by tier over the week).
- **Forecast honesty:** when asked "how long", give the date the current plan gives, then the date it gives with the tier 1
  items done first; say which items move it.
- The user's direct order wins over the tiers; say the tier cost once, then do it.

## Fails when
- A force multiplier is built for one use: it costs more than it saves; count the uses first.
- The product path is blocked on a decision only the user can make: ask in the questions file at once, work tier 1 meanwhile.

## Related skills
process-evaluation (where the time went), gap-audit (tier 3), tradeoff-analysis (cost of a multiplier), model-building,
performance-evaluation, solutions-probe, worker-management (the queue), planning.
