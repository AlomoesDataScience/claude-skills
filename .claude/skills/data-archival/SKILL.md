---
name: data-archival
description: "Archive data so it stays findable and trusted: what to keep, where, a MANIFEST.jsonl with provenance, date, sha256 and why kept, never editing or deleting, indexed for archive-dive. Use when work produces data worth keeping or before cleanup."
keywords: "data archival, archive data, keep data, archive, manifest, provenance, checksum, sha256, retention, run outputs, probe outputs, pastes, sources, sessions archive, backups, preserve, index, catalogue, findability, never delete"
---

# Data archival - keep it findable, trustworthy and whole

**Origin (the user 2026-12-06, rule):** "Also we need a proper data archival skill, a proper archive dive skill, and such."

## What to keep
- Sources and pastes (verbatim, graded): `plans/pastes/` per project.
- Run outputs that a claim or scorecard row rests on (probe tables, measure logs), with the run hash and switch set.
- Decisions and the user's answers (the questions Archive), superseded docs, worker reports.
- Session transcripts (unload `handoff.py archive`; `Archive/sessions/`).
Not: build output, caches, temp files (cleanup skill).

## How
1. **Place:** project data in the project's `archive/` or `plans/` (next to its users); workspace-wide in `Archive/`.
2. **Manifest:** each archive folder has `MANIFEST.jsonl`: file, date, source (who or what made it, with command line or URL),
   sha256, why kept, ledger ids it supports. A file without a manifest line is not archived, just stored.
3. **Never edit an archived file;** a correction is a new file that names the old one.
4. **Never delete** (never-throw-out); moving out of the way goes through cleanup's holding folder.
5. **Index:** add the folder to archive-dive's search list; summaries go in the manifest's why field so a search finds them.

## Fails when
- A run output's code is gone: keep the commit or diff hash with it, or the number can't be re-made.

## Related skills
archive-dive, archive-curator (sessions into knowledge), unload (session archive, recall), cleanup, work-ledger, doc-standards,
library-intake.
