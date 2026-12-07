---
name: lean
description: "Lean thinking for AI work: the eight wastes in AI terms, mura and muri, and the tools (kaizen, five whys, poka-yoke, andon, kanban, value stream). Use when looking for fat in a process or running a kaizen push."
keywords: "lean, lean manufacturing, toyota production system, TPS, muda, mura, muri, waste, seven wastes, eight wastes, TIMWOODS, kaizen, kaizen event, kaizen blitz, five whys, 5 whys, six whys, poka-yoke, jidoka, andon, kanban, heijunka, takt, value stream map, SMED, 5S, gemba, standard work, A3, theory of constraints, fat"
---

# Lean - find the fat, fix the flow

**Origin (the user 2026-12-06, rule):** "Consider this a Kaizen event. I am literally trained in lean, and you can ask me about that, and
yeah, we're very thick with the fat." Full write-up with sources: `Projects/Other Projects/AI Use Best Practices/lean-for-ai.md`.
The user is trained in lean: ask him when a lean question comes up.

## The method (one pass, any process)
1. **Observe first** (gemba, OPDCA's O): read the real record (transcripts, git, ledger), not the summary.
2. **Walk the eight wastes** and write one line per waste found, with evidence:
   overproduction (made before needed), inventory (half-done work), waiting, handoffs (context moved or copied), task switching,
   over-processing (work the result didn't need), defects (rework), unused talent (skills, hints, people not used).
3. **Look for mura (uneven flow: bursts) and muri (overload: too much at once):** they cause most muda.
4. **Find the constraint** (theory of constraints): improve only that first.
5. **Countermeasure per waste**, preferring a poka-yoke (a check that makes the error impossible) over a rule; one A3 line each
   (problem, cause by five whys, countermeasure, check).
6. **Standardize** what worked (the skill or process card is the new standard work), and re-check at the weekly review.

## Scales of improvement: kaizen, kaizen event, kaizen blitz, kaikaku
The user 2026-12-07: "Main thing in your lean documents, kaizen blitz is not there, but kaizen and kaizen event is."
- **Kaizen:** small improvements by everyone, all the time. Ours: the weekly performance review and every NC fixed at its cause.
- **Kaizen event:** a planned, scoped improvement on one process, by a set team over days to a week; findings feed later work.
- **Kaizen blitz:** a kaizen event run at full speed: a fixed short window (often 3-5 days), people dedicated to it, and the changes
  made during the event, not just proposed. Ours: Kaizen blitz 1 (2026-12-06/07) on the work cell (charter in
  .claude/processes/kaizen/). Not weekly (the user: "we don't need to do a kaizen blitz every week").
- **Kaikaku:** radical redesign instead of steps. Blitz 1 is both (the user: "it is both kaizen blitz and kaikaku").
- A blitz can pause for a production emergency and resume (2026-12-07: the Kursk map bug: fix, commit, release, back to the blitz).

## Fails when
- Waste is cut where it's protective (a check that looks slow but catches defects): judge by the defect it prevents.
- Factory terms are applied literally: AI work has no physical stock; inventory = unfinished work and unread output.

## Related skills
continuous-improvement, process-evaluation, priority, critique (andon), solutions-probe (A3), skill-debugging (five whys),
human-interface (heijunka for prompts), cleanup (5S), worker-management (kanban).
