---
name: drift-check
description: "Periodic drift check: re-read the user's latest words and WORKING.md, list each ask, compare with what I am doing, fix or raise missed and misread asks. Use when ~15 prompts have passed, after long runs, or when unsure."
keywords: "periodic check, drift, drift check, am I on track, did I miss something, missed ask, misread, what did the user ask, re-read his words, working.md, userwords, queued message, check in, course correction, off track, scope creep, lost the thread"
---

# Drift check - am I still doing what the user asked?

**Origin (the user 2026-11-24, found verbatim in BACKLOG.md "Periodic check skill"):** "It might be good to make a periodic check skill,
cause if I did not catch anything you said, we're toast." The BACKLOG proposal: every N turns, re-read WORKING.md and the user's last
words, and compare them with what I'm doing; fails when the check costs more context than it saves. Drafted by skillspam1 2026-12-07.

## Why
Long tool runs pull attention to the work in hand; the user's mid-turn messages arrive as queued lines that are easy to miss; and an AI
misreads an ask plausibly, then builds polished work on it (human-vs-ai.md row 9). The user cannot catch every slip either (his words
above), so the check has to be mine, on a schedule, not on memory.

## The method (aim: 2-3 tool calls, a few lines of output)
1. **Pull the asks:** the user's own words since the last check (`userwords.py SESSION --since HH:MM --chars 300`; it includes queued
   mid-turn messages), plus `.claude/handoff/WORKING.md` (the current task and its documents) and the plan file's open items.
2. **List each ask in one line:** his short quote, my reading, state (done / doing / not started / dropped). A message that might be
   a question is a question; a correction counts as an ask.
3. **Compare with what I am doing now.** For each gap, one of:
   - **Missed** (an ask with no work): add it to the plan now, tell the user in one line which it was.
   - **Misread** (work that does not match his words): stop that thread, say plainly what I built and how I read him (critique,
     memory `mutual-mistakes.md`), ask with a default.
   - **Scope creep** (work no ask covers): stop it unless it is a needed step for an ask; say so.
   - **Waiting on the user**: the question is in his to-do doc (user-todo) with a default.
4. **Update the records:** WORKING.md current, plan ticks, the user's design words captured (doc-capture) if any were left out.
5. **Report one line** when all is on track ("Drift check: 6 asks, all on track"); otherwise the gaps first, answer first
   (human-interface).

## When
- With the skill-adherence audit (every 15 real prompts, the same hook) - the two checks share step 1.
- After any tool run or worker wait longer than ~20 minutes, and before reporting a task done.
- After a compaction (compaction-review already reads his words; add steps 2-3).
- Whenever the user sounds surprised or repeats himself: that is a drift signal; check before replying.

## Fails when
- The check costs more context than it saves (the BACKLOG's own clause): cap userwords output, skip when nothing came from the user
  since the last check.
- The asks themselves conflict: list both, name the conflict, ask which wins (default: the later one).

## Related skills
skill-adherence (the shared timer; skills followed), session-record (asks and interpretations at a burst's end), compaction-review
(userwords.py, WORKING.md), doc-capture, user-todo (questions with defaults), human-interface, critique, planning (plan ticks).
