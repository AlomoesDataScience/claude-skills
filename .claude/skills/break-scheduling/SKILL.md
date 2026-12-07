---
name: break-scheduling
description: "Plan the user's work blocks and breaks as scheduled work: one kind per block, hard decisions early, questions queued to break points, rotation, long runs started before a break. Use when planning a session or the user tires."
keywords: "break, breaks, rest, schedule breaks, work blocks, pomodoro, fatigue, tired, long day, decision fatigue, task switching, rotation, monotony, flow, while you wait, productive drop, play a game, step away, overwork, pacing, io psychology, industrial organizational psychology"
---

# Break scheduling - blocks, breaks and rotation for a human + AI cell

**Origin (the user 2026-12-07, found verbatim in `Projects/Other Projects/AI Use Best Practices/io-psych-for-ai.md`):** "Note that breaks
as scheduled work is a good idea, like we can drop to other things or I play a game or something, but we gotta delve into industrial
organizational psychology for proper understanding of best practices here." Drafted by skillspam1 2026-12-07 from that document's
first pass (Wikipedia leads, not yet the cited studies: treat each rule as a working hypothesis).

## Terms (from io-psych-for-ai.md section 2)
- **Block:** a stretch of one kind of work (design decisions, reviewing code, playing a turn, filing).
- **Break:** a real stop. **Recovery** = away from the work (a walk, sleep, a game). **Productive drop** = a lighter, different kind
  of work while a long run goes (the user's "drop to other things").
- **Rotation:** the next block is a different kind (against monotony fatigue).

## The method
1. **Plan the session as blocks**, written in the plan file: kind, goal (a learning goal while the process is new: "find the 3
   biggest wastes", not a number), rough length, what the user's station receives in it.
2. **Hard decisions at the start of a block**, not at its end (decisions late in a block were reported worse, and recovered after
   a break). If a big decision surfaces late, offer it at the next block's start, with a default.
3. **Queue questions to break points** during a flow block (design work): collect them in labelled blocks with defaults
   (human-interface, user-todo) and hand them over together, unless one blocks the work now.
4. **Batch by kind within a block, rotate between blocks** (switch costs inside a block; monotony across many same-kind blocks).
5. **Before the user steps away, start the long work:** builds, suites, worker jobs, so the machine works through his break; give him
   the expected finish and what he will review on return.
6. **While-you-wait buffer:** when a long run starts, have the user's next item ready (a short review, a decision, a doc to read via
   opendoc.py) or say plainly "nothing needs you for ~N minutes: good time for a break".
7. **Watch for fatigue signals** (shorter replies, repeated questions, frustration, long day) and offer a break with a concrete
   stopping point and what is safe to leave running. Offer, never insist: The user decides.
8. **The AI side:** my "fatigue" is context load, not time. My break is a hand-off and a fresh context (unload), or a fresh worker
   for a separable job; schedule it at a block boundary, not mid-task.
9. **Measure, n = 1:** note blocks, breaks and errors found after long blocks in the session record; judge the rules by the user's own
   pattern, not by averages (io-psych-for-ai.md section 4).

## Fails when
- The studies behind a rule don't hold up when read (the doc's next pass): drop or change the rule and note it there.
- The user is in a deadline push and chooses to keep going: respect it; keep only steps 3 and 5 (queue questions, start long runs).

## Related skills
human-interface (chunks, one decision per question), user-todo (queued questions), planning (blocks in the plan), worker-management
(long runs through a break), unload (the AI's break), lean (mura, muri: uneven load and overburden), session-record (measure), waiting-checklist.
