---
name: process-documentation
description: "Document how we work as process cards: trigger, inputs, steps, outputs, owner, records, checks and measures, with dated changes, in .claude/processes/. Use when a process is created, changed or found undocumented."
keywords: "process documentation, documented procedure, process map, process card, how we work, workflow, SOP, standard operating procedure, ISO 9001, documented information, inputs outputs, owner, trigger, records, process register, pipeline"
---

# Process documentation - every process on one card

**Origin (the user 2026-12-06, rule):** "build a process documentation skill AND seperately a process evaluation skill, then evaluate our
process". And: "we're trying to pretend we're an ISO certified company." (ISO 9001:2015 4.4 asks for the processes, their inputs,
outputs, sequence, owners, criteria and measures; 7.5 for documented information kept current.)

## The card (one file per process in `.claude/processes/<name>.md`, listed in `.claude/processes/REGISTER.md`)
1. **Purpose:** the result it exists for.
2. **Trigger:** what starts it (the user's message, a merge, a timer, a compaction).
3. **Inputs** and where they come from; **outputs** and who reads them.
4. **Steps:** numbered, each naming the tool or skill that does it (mergeflow.py, ledger.py, a skill).
5. **Owner:** who does it (me, a worker, the user) and who decides.
6. **Records:** what evidence each run leaves (ledger lines, LOG entries, files).
7. **Checks and measures:** how we know it worked (a check that runs itself where possible) and the number we watch
   (process-evaluation).
8. **Changes:** dated lines, why, which miss caused it. Never rewrite history; add.

## Rules
- A process lives in exactly one card; skills hold the method, the card holds the flow and links to the skills.
- A process that exists only in my habits is undocumented: write its card the first time it is noticed.
- Cards are checked at each continuous-improvement review against what the transcripts show we actually did.

## Fails when
- The card describes the ideal, not the practice: compare with a real run (process-evaluation) before trusting it.

## Related skills
process-evaluation, continuous-improvement, work-ledger, doc-standards, worker-management, worker-merge, skill-adherence.
