---
name: work-ledger
description: "Document what we build, find, break and predict in one machine-checked ledger (ledger.py): evidence pointers into code, toggle claims, measures, history; status verified, docs generated. Use whenever recording a bug, feature, finding or prediction."
keywords: "documentation, document bugs, what we built, status, stale status, ledger, ledger.py, jsonl, evidence pointer, file:line, verify, stale, moved, toggle default, single source of truth, fix status, code cards, worker chain, record findings, predictions, calibration, generated docs, alien standard"
---

# Work ledger - one record per fact, checked against the code

**Origin (the user 2026-12-06, rule):** "documenting our bugs, and what we have built, is very flawed. You guys have handled it properly
yes somewhat better than normal for AI development, but we need to create a skill for proper evaluation of performance, proper
job gap auditing, and proper documentation of what we're doing. Better than normal is not what we're building here."

## What was wrong (2026-12-06, the 4X engine)
The same fact lived in five places (the design doc entry, the code card, worker-chain.md, the questions file, fix-status.md), each
written by hand at a different time. Status lines went stale the moment code moved; a worker (fixstat1) had to re-derive 63 rows
by reading code, and found 7 docs contradicting the code. Defaults were flipped in code while docs said otherwise. Nothing checked
a claim after it was written.

## The rule
1. **One record per item, in one ledger** (`scripts/ledger.py`, JSONL): id, kind (bug, feature, finding, gap, question,
   prediction), title, claim, evidence pointers (`path:line:needle`), toggle and default, state (open, built, merged, verified,
   closed, wontfix), measures (value, seeds, run hash, switch set), source and grade, owner, links. Prose docs keep the WHY and
   the user's words; the ledger keeps the WHAT and its state. A doc cites the ledger id instead of restating status.
2. **Status is verified, not asserted:** `ledger.py verify LEDGER ROOT --toggles Bench/Program.cs` checks every evidence pointer
   (STALE, MOVED, MISSING FILE) and every toggle default against the code. Run it at every merge (with the suite) and before any
   status report; a problem is fixed in the ledger or the code the same turn.
3. **Every change goes through `set`** (the old value is kept in the record's history with its date): nothing is deleted, the
   trail of what we believed when is kept (never-throw-out).
4. **Predictions are records:** written before the run (kind=prediction, the predicted value and why), closed with verdict=hit or
   miss and miss=high/low/mechanism. `ledger.py calib` gives our calibration (performance-evaluation).
5. **Readable views are generated** (`ledger.py render`): never edit a view by hand; edit the ledger.
6. **Workers write records too:** a report's findings, bugs and predictions arrive as ledger lines (their own ids, prefixed with
   the job slug); the coordinator verifies and merges them with the code.

## Per project
- **4X engine:** ledger at `Projects/Our Games/4x Game Engine/plans/ledger.jsonl` (to seed from plans/fix-status.md's 63 rows),
  ROOT = `src`, toggles `Bench/Program.cs`. Views: plans/ledger.md. The design docs (loss-formula.md, operational-layer.md) keep
  reasoning and the user's words and point at ledger ids.

## Fails when
- A claim has no greppable needle (a behaviour, not a line): give it a check instead (a Bench group name) and verify by running it.
- Code is reformatted wholesale: many MOVED reports at once; re-point them in one pass, don't silence the check.

## Related skills
performance-evaluation (scorecard, calibration), gap-audit (gaps become records), doc-standards (one fact, one place),
doc-capture (the user's words still go to the design doc verbatim), worker-merge (verify at merge), checklists, model-building.
