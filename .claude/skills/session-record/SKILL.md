---
name: session-record
description: "Keep a short, checkable session record for a human who cannot read everything: asks verbatim, my interpretation of each, changes by path, the few claims worth checking with one command each, doubts, open items. Use when a burst ends."
keywords: "session record, chat log, document the chat, summary of everything, session summary, what did you do, trust, verify, trust surface, interpretations, flawed interpretation, did you mess up, human bottleneck, reading everything, rapid prompting, brute force prompting, audit trail"
---

# Session record - what a human needs to trust a session without reading it

**Origin (the user 2026-12-06, rule):** "the part where humans bottleneck is reading everything you just wrote. Because we cannot possibly
do so, we have to trust you didn't have a flawed interpretation, and did not frick up at all during this whole thing. ... I want a
summary of everything in chat, and you should write up a skill to properly document everything here in the chat log."

## The record (one file per session or burst: `.claude/processes/sessions/<date>-<topic>.md`; the chat gets its top part)
1. **Bottom line** (three lines at most): what changed, what it means, what needs the human.
2. **Asks and interpretations:** each request in the human's words (short quote), then how I read it in one line, marked
   **[judgement]** where another reading was possible. Wrong interpretations are the costliest error and the hardest to see,
   so they come first.
3. **Changes:** what was made or changed, as paths, grouped; nothing left running (say so).
4. **Trust surface:** the 3-5 claims that would matter most if wrong, each with a one-command check (a test, a verify, a grep)
   and its result. The human checks these, not everything.
5. **Self-doubts:** where I'm least sure: rough measures, self-scored judgements, things not tested in real use.
6. **Open:** decisions waiting on the human (with defaults), and the next step.

## Rules
- The record is written from the evidence (tool results, files, the ledger), not from memory of the session.
- Write the file once at the end of a burst, and add to it later; never rewrite earlier entries.
- Under one screen in chat. Detail goes in the file and the ledger (human-interface).
- If a check in the trust surface fails, say so first.

## Fails when
- The interpretation was wrong in a way I can't see: only the human's reading of section 2 catches it, so keep it short enough
  to be read.

## Related skills
human-interface, work-ledger, doc-capture, unload (hand-off), compaction-review, chat-review (digests of old sessions),
continuous-improvement.
