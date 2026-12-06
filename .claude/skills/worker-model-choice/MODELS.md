# Model profiles (the user 2026-12-06: "We also might want to document fable and opus, and consider looking at ligher models and
# documenting use case.")

Facts from the claude-api skill (cached 2026-11-03) are marked [doc]; what we saw ourselves is marked [ours] with the job.
All four have a 1M-token context and 128K output [doc]. Prices per million tokens, input / output.

## Fable 5.2 (`fable`) - $8 / $40, cache reads $0.20
- [doc] Anthropic's most capable widely released model; for the hardest reasoning and long agentic work. Thinking always on;
  effort low..max (start at high; xhigh only where a gain is measured). Turns can run many minutes. Prompts written for older
  models are often too prescriptive and lower its quality. Safety classifiers can stop a request (refusal).
- [ours] Strong: cleanrev (proved 35 patches restorable, caught my wrong sizes); roam2a/2b (all 8 files whole, 7-8 real findings,
  0 wrong in the checked sample); dice1b (5 proofs, honest about an unexplained result).
- [ours] Weak: roam1 (whole engine, small budget: under 4 % read); a write in a read-only job (cleanrev's lost-found); skipped the
  dated notes once (roam2b). roam3a STOPPED by safeguards (general_harms) reading artillery/command code of our wargame.
- Use for: deep reads and bug hunts of a bounded area, reviews, hard design problems. Cost: 2x Opus.

## Opus 5.5 (`opus`) - $4 / $20, cache reads $0.20 (the coordinator, me)
- [doc] The default model. Thinking cannot be turned off; effort default medium (one below Opus 5's high). Fast mode exists
  ($8 / $40) but not for subagents here.
- [ours] Most merged code work (air2, rec1, trig1, bg1, ai2, ai3, perf2...): reliable with a tight brief, merges cleanly,
  stops when it finds foreign edits (dice1a run 1).
- Use for: code features and fixes with checks, investigations with runs, anything that merges.

## Sonnet 5.5 (`sonnet`) - $2 / $10, cache reads $0.10
- [doc] "Speed and capability for everyday coding, agent, and enterprise work"; effort default high (levels recalibrated: start
  at medium for agentic coding and multi-step tool use, low for chat). Five refusal categories incl. general_harms.
- [ours] lite1s (2026-12-06, roam2 area, blind): 4 of 9 key findings + the convoy question, 0 wrong among them, 3 new small ones
  (one verified: Soft/MudCut). Missed the cross-file findings (AroundInto radius, wrong crew). ~110k context, 5 min.
- Candidate use: small fixes from a verified finding, check-writing, doc checks, routine reads.

## Haiku 5.5 (`haiku`) - $0.10 / $0.50 up to 100K-token prompts ($0.50 / $2.50 beyond)
- [doc] The current Haiku; effort default medium. 1/40 of Opus per token. No server-side refusal fallback.
- [ours] lite1h (2026-12-06, same read): ~1.5 of 9 + the convoy question (overrated as a certain bug), one claim wrong (fuel pump),
  one real new one (Soft/MudCut, same as Sonnet). ~140k context, 4 min. Note the price step at 100K: a worker's context passes
  100K fast, so long jobs cost 5x the headline rate.
- Candidate use: mechanical sweeps (list callers, count, grep-and-summarise, format), first-pass triage before a stronger reader.

## The answer key for light-model trials
roam2 area (Stores, Transport, Recovery, Breakdowns, Flame, RifleGrenades, Rout3, DrillR4; ~2,450 lines): union of roam2a + roam2b
= 9 distinct real findings (AroundInto radius [several sites], recJobs never cleared [2 effects], wrong crew, Repaired++ early,
burnt vehicle returns, bound turn numbers, dead members cap speed, withdrawer halt, rifle-grenade shared objects) + the convoy
pace question. Score a new reader by how many it finds, how many wrong, tokens, minutes.
