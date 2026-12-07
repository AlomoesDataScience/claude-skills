---
name: coding-standards
description: "Coding standards in one place: C# for the 4X engine (no floats, determinism, threading, toggles, no side doors) and Python/shell tools (python3 -I, usage docstrings, portable paths, re-run after edit), each with its master. Use before writing or reviewing code."
keywords: "coding standards, code standards, style guide, best practices code, C#, csharp, .NET, python script standard, shell script, conventions, standard code, code rules, how we write code, template, code template, new feature file, new script, review checklist, house rules code"
---

# Coding standards - how we write code here

**Origin (the user 2026-12-07):** "things like templating solid coding standards is also a good idea, and building reference files for good
coding standards, and common repeat bugs is a good idea." The rules already lived in many skills; this collects them, each naming its
master (redundant-docs: change the master first, then this copy, the same turn).

## The method
1. **Before writing code:** read the reference for the language: `reference/csharp-4x.md` (18 rules) or `reference/python-tools.md`
   (12 rules), and the repeat-bugs class names. State the change's scope (data / render / UI, files) in one line.
2. **Start from a template, not a blank file:** `python3 -I .claude/skills/templates/scripts/tpl.py list`. 4X tactical feature toggle:
   `tpl tac-toggle` (4 places); new Python tool: `tpl py-tool name=... purpose=...` (docstring usage, no-arg = usage, portable root).
3. **While writing:** old lines commented "as it was" on their own line; TEMP probes marked; builds through dbuild.sh; micro tests.
4. **Before merge or commit:** csharp-code-review checklist, repeat-bugs checks for the classes the diff can hit, guard hashes,
   re-run every edited script once.
5. **When a standard turns out wrong or is broken:** standard-failures (contain, fix the instance, fix the standard, verify).
6. **New rule from the user or a repeat bug:** write it in its master skill, then add the line here naming that master.

## Fails when
- A master skill changes and this copy is not updated: the copies disagree (run redundancy.py on the rule's key words weekly).
- A project with other conventions (Godot, Lua mods, Dominions .dm): these references are for our .NET engine and our tools only.

## Related skills
csharp-code-review (review checklist), repeat-bugs (bug classes and checks), engine4x-numbers, engine4x-tactical, engine4x-dev (the
4X masters), write-skill (script rules), skill-portability, templates (tpl.py), safe-refactor, json-validation, standard-failures
