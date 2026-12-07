---
name: codebase-orientation
description: "Get oriented in unfamiliar code cheaply: map folders, build files and entry points, follow one path end to end, note conventions on a code card, then read only what the task needs. Use when starting on unread code."
keywords: "unfamiliar code, new codebase, orient, orientation, where is, how is this organised, code map, architecture, entry point, main, program.cs, csproj, solution, call graph, data flow, onboarding, explore repo, read a repo, third-party code, code sources, first look"
---

# Codebase orientation - a map first, then narrow reads

**Origin:** drafted by skillspam1 2026-12-07 from the user's ask to fill out obvious best practices. Builds on context-hygiene's reading
rules (the user 2026-12-01: "compaction is thrashing ... ideally we have a way to make that cheaper") and the code card practice.

## The method
1. **The question first.** What must I be able to do or answer in this code? Orientation stops when that is possible, not when
   the code is understood whole.
2. **Read what the authors wrote for readers:** README, docs folder, CONTRIBUTING, the project's skill if we have one, plans and
   design docs. Note the claimed architecture; the code may disagree (order of truth: code > comment > doc).
3. **Map the shape without reading bodies:** folder tree two levels deep with file counts and line counts per folder; build files
   (`*.sln/*.slnx`, `*.csproj` references, `Directory.Build.props`, `package.json`, `pyproject.toml`) give the modules and which
   depends on which; tests folder gives what the authors cared to check.
4. **Find the entry points:** `Main`/`Program.cs`, app startup, CLI argument parsing, test runner groups, scheduled jobs. For a
   library, the public types.
5. **Follow one path end to end** that matters to the question (one command, one turn, one request): entry -> the calls it makes ->
   where state lives -> where output goes. Outline files (`peek FILE.cs`) and read named methods, not whole files.
6. **Note conventions:** naming, error handling, how config and data load, number types, threading, logging, where toggles live.
   New code follows the file's conventions (csharp-code-review).
7. **Write a code card** (`plans/code-cards/<task>.md`): the map (modules, entry points, the path followed with file:method),
   conventions, open questions, the snippets the task will change. After a compaction read the card, not the code again.
8. **Then switch to the task's method:** summarize-logic for the parts to be judged, solve-once for a bug, safe-refactor for a change.

## Per project
- Our C# projects: the 4X engine (engine4x-dev has the layout: App, Bench, Engine, Sim, IntMath, TacticsLab), Heresiarch C#BandProject.
- Outside code we read (Code Sources/, game source like Cataclysm forks): licence first (license-check), read only, never run its
  build scripts from inside the download folder; scratch copies in `/tmp/<slug>-scratch/`.
- Tools: `peek` (outline or methods, comments dropped), `g PATTERN PATH` (capped grep), `q CMD` (long output to a log).

## Fails when
- The code is generated, minified or heavily reflective: the map from files misleads; run one traced path instead (a debugger or
  log lines) and say so.
- The question needs the whole system (a full audit): this skill is the start; summarize-logic file by file is the method.

## Related skills
context-hygiene (peek, g, q, code cards), summarize-logic (line by line after the map), solve-once, engine4x-dev (4X layout),
license-check (outside code), safe-refactor, csharp-code-review (conventions), gap-audit (sources against code).
