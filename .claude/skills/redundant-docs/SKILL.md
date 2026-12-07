---
name: redundant-docs
description: "Keep answers, decisions and corrections redundant and correct across every related document: copy beside each question, name the master, link the why, check copies agree with redundancy.py. Use when the user answers or decides, or a fact changes."
keywords: "redundant, redundancy, redundant documentation, copies, copy everywhere, answers redundant, consistent, consistency, correct across documents, related documents, stale copy, master copy, sync docs, cross reference, question id, KZ, POL, VSM, answer not documented, nobody saw it, spot it, single point of failure, documentation drift"
---

# Redundant docs - every answer where its question is, and all copies agree

**Origin (the user 2026-12-07, rule):** "We need answers to be redundant to increase chance of someone spotting it and reading it." / "we
also need a skill or memory reminder or both to say hey, we need stuff to be redundant and correct across all related documents.
Skill can explain why." / "If we adopt that architecture we also need documentation on why plus a link to it."
**Why** (full reasons and costs): `Projects/Other Projects/AI Use Best Practices/redundant-documentation.md`. In short: readers read
where they are; the user's reading is the constraint; I forget between sessions; one copy is a single point of failure; more copies
mean more eyes, and disagreeing copies expose errors.

## The method
1. **When the user answers, decides or corrects:** write the master copy first (the decision record or design doc, verbatim, dated:
   doc-capture).
2. **Find every related place:** `python3 -I .claude/skills/redundant-docs/scripts/redundancy.py ID-or-phrase` (the question id,
   the topic's name). Also the index for that work (e.g. "KAIZEN BLITZ 1 - where everything is.md"), the board note, the skill or
   memory that applies it.
3. **Copy beside each:** the verbatim answer (or the decision in one line), "copy; master: <path>", and for a house rule a link to
   its why document. Short copies only: never duplicate whole sections.
4. **Correct all, master first:** a change to an answer or decision goes to the master, then every copy the script lists, in the
   same turn. Rerun the script: every hit ANSWERED, no DIFFERS that disagree in meaning.
5. **Unanswered questions say so** in each place, with any other source that answers them (e.g. KZ-2 answered by the pasted
   how-to, not by the user).
6. **Weekly review:** run the script on every open question id; fix NO ANSWER NEARBY and stale copies.

## Fails when
- A paraphrased answer reads as a different one to the script (read DIFFERS by hand).
- Copies are edited alone: drift returns; the master-first rule and the weekly run are the guard.

## Related skills
doc-capture (step 4a: answers everywhere the question is), doc-standards (rule 3's exception), human-interface (answers in chat and
in the docs), tell-where, continuous-improvement (weekly review), archive-dive
