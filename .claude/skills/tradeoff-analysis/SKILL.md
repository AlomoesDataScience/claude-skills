---
name: tradeoff-analysis
description: "Judge whether a change is worth it: what it saves against what it costs (context per turn, upkeep, routing noise, conflicts, attention), both measured; keep, shrink or drop. Use when making or reviewing big process or skill changes."
keywords: "tradeoff, trade-off, logical tradeoff, cost benefit, is it worth it, skills blow up, skill boom, context cost, listing tokens, maintenance, upkeep, routing noise, overhead, net time saved, quality gain, measure the change, keep or drop"
---

# Tradeoff analysis - does this change save time and raise quality, measured?

**Origin (the user 2026-12-06, rule):** "The thing I need you to currently evaluate is what is the logical tradeoff for this skills blow up,
and is it useful in terms to save on time and improve on quality. That should also be a skill. I also need you to test it."

## The method
1. **Name the change and the result it is for** (one line each).
2. **Gains:** each with its mechanism: a mistake class it prevents (how often it happened, what it cost: from the ledger and
   LOG files), time saved per use x uses, a quality bar it lifts (which scorecard row or review finding).
3. **Costs:** context per turn (bytes added to what loads every turn: skill listing lines, hook text), context per use (the
   skill body), upkeep (files that go stale, checks to run), routing noise (more candidates, more wrong hints), conflicts with
   existing rules, attention (another step to remember).
4. **Measure both, before and after** (a test, not an opinion): listing size, hook text size, route test pass rate, skilluse
   honour rate, the count of a prevented mistake class over the next N sessions. Write the prediction first (work-ledger).
5. **Decide:** keep (gains > costs, measured), shrink (merge into an existing skill, move text out of the per-turn listing),
   or drop (archive, never delete). Re-measure at the next adherence audit.

## Fails when
- Gains arrive later than costs (a prevented mistake class is rare): measure over enough sessions before dropping.
- The cost is attention, which no counter sees: watch the follow rate (skill-evaluation check 3).

## Related skills
priority, skill-evaluation, process-evaluation, solutions-probe, context-audit (token measures), continuous-improvement.
