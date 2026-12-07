# Where these skills came from, and how they were made

Author: **Ryan Hofmann**, with Claude (Anthropic's Claude Code) writing most of the text and code under his direction.
Written 2026-12-07. This file is hand-kept; the skills themselves are exported from a private workspace by a script.

## Why the skills say "the user"
Most skills carry an **Origin** line: the words that started them, quoted and dated. In the private workspace those quotes name
Ryan, because he said them. In this shared copy his name is replaced by "the user", for a practical reason: whoever runs a skill
is its user. A rule like "the user's screen wins" or "ask the user before any irreversible step" must address *you* when you use
it, not point at someone else. His contact details are kept out entirely. This file and the README are the only places that
name him, as the author.

## How the decisions were made
Ryan built this collection over months of daily work with Claude: learning and playing strategy games, building his own 4X game
engine, and studying how a human and an AI work best together. Almost every rule here started as one of four things:
1. **A correction.** Claude did something wrong (deleted a file, guessed a game rule, polled a log a dozen times, kept context
   it didn't need) and Ryan named it. The fix became a rule in a skill, with his words as the Origin, so it holds in the next
   session too. An AI does not learn from practice between sessions; what is written down and re-read is all it keeps.
2. **A method he asked for.** "Make a skill for counterfactual testing", "write a licence check skill": he names a recurring job,
   and the method is written once, tested on a real case, then improved each time it is used.
3. **A lesson lifted from a game.** Something learned in one game (how to scout, how to read a map, how to wait for a loading
   screen) is moved into a generic skill when it holds in general, and the game skill keeps only the game's facts.
4. **A practice from another field.** Lean manufacturing (kaizen, the eight wastes, andon, WIP limits), theory of constraints,
   ISO 9001-style corrective action, industrial and organisational psychology, military planning doctrine: applied to the
   human + AI work cell, and kept only where they paid off.

## The process, in short
- **Order of truth:** the game (or the running code) beats its files, which beat the manual, then videos, wikis, a person's
  memory, and last a hypothesis. Claims are checked against the highest source available.
- **Every theory names how it fails** ("Fails when"), and sources are graded, ours included.
- **Write it down the same turn:** design words go into the design document when they are said; answers are copied beside every
  place their question appears, so whoever reads any related document sees them (redundant on purpose; copies must agree).
- **Fix the source once:** read the logic, write a hypothesis, then test it; no run-and-patch loops.
- **Measure before claiming:** improvements are timed or counted before and after (the build-speed work cut a 90-second build to
  under 20 seconds, found by measuring, not by guessing).
- **Never throw work away:** old code lines are commented "as it was", files go to the trash, never deleted.
- **The human is the constraint:** reports lead with the answer, questions come with defaults, and rest is scheduled as part of
  the work rather than squeezed out of it.
- **Skills are tested too:** a routing test checks the right skill is found for a task, a checker enforces the format, and an
  adherence audit counts how often a relevant skill was skipped.

## Licence and use
Ask the author before reusing these skills beyond personal use, unless a licence file in this repository says otherwise.
