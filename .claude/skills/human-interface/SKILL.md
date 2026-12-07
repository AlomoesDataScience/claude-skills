---
name: human-interface
description: "Hand work to a human without overloading either side: answer first, chunks of four, one decision per question with a default, plain words, and guards against LLM fatigue (context overload). Use when reporting, asking, or writing for the user."
keywords: "human interface, human interfacing, passing documentation to humans, report to the user, fatigue, human fatigue, LLM fatigue, context overload, decoherence, lost in the middle, context rot, cognitive load, working memory, plain language, BLUF, bottom line up front, chunking, progressive disclosure, questions with defaults, best standards research, readable reports"
---

# Human interface - hand work across without wearing out either side

**Origin (the user 2026-12-06, rule):** "skill for human interfacing best standards research. build it. A skill for developing best
standards for passing documentation to humans and interfacing with them without fatiguing either you or the human. LLM fatigue is
defined as when an LLM is overloaded with context, and starts to decohere. document it, correct the language so it's properly
understandable." Background: memory the user-is-human (one track at a time; meta-work must show its profit).

## Definitions (the user's terms, in plain words)
- **Human fatigue:** the reader's attention and working memory run out. Signs: skimming, missed questions, the same question asked
  twice, frustration. Cause: too much at once, too many decisions, text that needs re-reading.
- **LLM fatigue:** a language model given too much context starts to lose coherence. It forgets or misreads earlier instructions,
  repeats itself, mixes up facts, or follows its summary instead of the source. A model does not tire; the cause is the size and
  clutter of its context, not time. Known effects behind it (from memory, to verify before citing): models use information in the
  middle of a long context worse than at its start or end ("lost in the middle", Liu et al. 2023), and accuracy falls as context
  grows even on easy tasks ("context rot", reported 2025). Signs in me: rules I loaded early stop being applied, I re-ask settled
  questions, I act on the summary, outputs grow long and loose.

## Passing work to a human
1. **Answer first** (bottom line up front, military writing; the inverted pyramid of news writing): the first line says what
   happened or what is needed. Detail follows, for those who want it.
2. **Chunk to working-memory size:** about four items hold at once (Cowan's estimate). Group longer lists under headings; one
   screen for the main message; the rest goes in a file, linked (progressive disclosure, doc-standards).
3. **Plain language** (plain-language guidelines; ISO 24495-1): short sentences, common words, active voice, terms defined once,
   numbers with units and what they mean.
4. **Question budget** (the user 2026-12-06: "you also send me to do a lot of question answering that is really hard for me and creates a
   lot of undue fatigue"): at most 3 questions per stop, each answerable in one word, each with my default and what I do if no
   answer comes. Anything I can decide myself, I decide and log. Each question block opens with a 2-3 line context summary
   (the user 2026-12-06: "a small context summary with questions is probably a process improvement"). A default never overrides a
   standing "needs the user's go" rule (spawning workers, commits, pushes, web calls): unanswered means not yet.
8. **Open what the user must read** with `scripts/opendoc.py PATH...` (the user 2026-12-06: "Yes, but mind I can read and review multiple
   documents, and we'll test how many documents is too many"). Each open is logged (`opendoc.py --log`); the log is that test.
4a. **Decisions are separate and labelled:** one decision per question, options with a recommended default, the cost of each, and
   what I do if no answer comes (the user-review-flow: labelled blocks, critical ones in their own file).
5. **Show evidence, not volume:** a path and line, a number and its source; never a wall of logs.
6. **Say what changed for them:** what they must do, if anything, and the next command.

7. **Summarise in chat everything written to files** (the user 2026-12-06, rule: "your responses in chat include summaries of what you
   write to cut down on documentation reading, because I can write way faster than I can read"): each file written or changed
   gets one to three lines in the reply saying what it now says, so the file is for reference, not required reading.

9. **Even out the human's load** (the user 2026-12-06: monotony fatigue, and "left to sit and twiddle my thumbs while stuff builds"):
   rotate the kinds of task that reach him (decide, read, design, test; never three alike in a row), and whenever a long run
   starts, give him the next prepared item in the same reply. Open the specific docs to read, in order, with why; never just an
   index to navigate.

## Guarding against LLM fatigue (mine and workers')
1. Keep the working context small (context-hygiene): capped outputs, sections not whole files, batch calls.
2. Put the rules that matter where they are re-read: skills loaded per step, WORKING.md, the hook's reminders; never rely on an
   instruction read 100k tokens ago.
3. Hand off before overload: unload or compact at a task boundary with a hand-off file; workers get a token budget and a notes file.
4. After a compaction, trust the sources over the summary (compaction-review).
5. One job per worker, a short brief, the files named: a worker overloaded with context fails the same way.

## Researching better standards (continuous-improvement)
Treat these standards as current best guesses. When a report is missed or misread, or I lose a rule mid-session, log it as a
nonconformity, find the cause, try a fix, and check it. New outside sources go through site-rules and the user's review of web calls.

## Fails when
- The reader needs the full reasoning (a design review): give the summary first, then the full text, rather than cutting the reasoning.
- Brevity hides a risk: an important caveat always goes in the main message, even if it adds a line.

## Related skills
doc-standards, context-hygiene, unload, compaction-review, doc-capture, user-todo, agent-standards, continuous-improvement,
tradeoff-analysis.
