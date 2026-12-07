---
name: tell-where
description: "Tell the human exactly where every written or changed file lives: each reply that wrote files ends with a 'Where it is' block of clickable paths with one-line summaries, and each multi-file effort gets one visible index file. Use whenever files were written."
keywords: "where did you write it, where is it, file locations, paths, where are the docs, index file, location map, find the docs, clickable paths, deliberately tell me where"
---

# Tell where - every file you write, say where it is

**Origin (the user 2026-12-06, rule):** "Now, next thing for process improvement, I have no idea where you wrote your docs on this." /
"you need to deliberately tell me where, and that should be a skill."

## The rule
1. **Every reply that wrote or changed files ends with a "Where it is" block:** one line per file, the path from the workspace root
   (clickable), and a one-line summary of what it now says (human-interface step 7). Group by place: skills, project docs,
   records. No file written means no block.
2. **One visible index per multi-file effort** (an event, a feature, a research burst): a file in the project folder the user opens
   (not hidden under `.claude/`), named for what it is, listing every file of the effort with its summary. Link it in the reply.
3. **Hidden places get named as hidden:** say when a file is under `.claude/` (skills, processes, handoff) or in memory, since the user
   doesn't browse those.
4. **Moves and renames say old -> new.**

## Fails when
- The list is too long to read: list the index and the 3-5 files that matter, and put the rest in the index.

## Related skills
human-interface, session-record, doc-standards, user-todo (Review copies), library-intake (where things go).
