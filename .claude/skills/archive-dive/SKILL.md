---
name: archive-dive
description: "Find what we had before, with proof: state the question, search archives in trust order (ledger, docs, the user's words, session recall, pastes, git), read narrow, cite, check it still holds. Use when asked what we decided, did or said earlier."
keywords: "archive dive, search the archive, find old, what did we decide, what did the user say, earlier session, recall, handoff.py recall, userwords, chatreview, git log, grep, pastes, manifest, transcripts, old findings, history of a decision"
---

# Archive dive - find it, cite it, check it still holds

**Origin (the user 2026-12-06, rule):** "Also we need a proper data archival skill, a proper archive dive skill, and such."

## Where to look, in order (cheapest and most trusted first)
1. **The ledger** (work-ledger) and process cards: status, evidence, dates.
2. **Project docs** for the topic (design doc sections, plans/), grep for the term.
3. **The user's own words:** `compaction-review/scripts/userwords.py SESSION --since HH:MM` (this session); the questions Archive.
4. **Session archive:** `unload/scripts/handoff.py recall WORD ...` (all archived sessions), `chat-review` digests.
5. **Pastes and manifests:** `plans/pastes/`, `MANIFEST.jsonl` why fields.
6. **Code history:** `git log -S'needle'`, `git log --grep`, the merge backups (premerge-*).

## Method
1. Write the question in one line and the words a record would use (synonyms, ids, toggle names).
2. Search with capped output (`| head`, `--chars`); read only the matching section.
3. Cite: file:line or session+time, and the date it was true.
4. **Check it still holds:** grep the code or current doc; an archived answer is a lead, not a fact (order of truth).
5. If found only in a transcript, write it into its proper home now (doc-capture or the ledger) so the next dive is step 1.

## Fails when
- The record never existed (only said, never written): say so; ask the user rather than reconstruct.

## Related skills
data-archival, archive-curator, unload, compaction-review, chat-review, work-ledger, doc-capture.
