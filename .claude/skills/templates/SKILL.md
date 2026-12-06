---
name: templates
description: "Saved text templates as one short command (tpl): run a long shell command, print a text block, or insert lines at anchors in several files, {{var}} filled per call, every expansion logged. Use when typing the same long text twice."
keywords: "tpl, template, templates, tpl.py, placeholder, var, variable, snippet, boilerplate, repeated text, repeated command, toggle wiring, guard run, all-off, env list, brief footer, insert at anchor, multi-file insert, code block, tool call, save tokens, macro"
---

# Templates - long repeated text as one short call

**Origin (the user, 2026-12-05):** "Eventually I want to make a coding block based toolcall thing, so you can save template blocks
of text as toolcallable commands for repeated stuff, and just have the specific variable names changed." ... "I'm pretty sure
that a human would find that painful to work with but you'd find it useful right?" Why: every tool call re-sends the whole
context, and long text typed again (a 66-name env list, the 4-file toggle wiring) is paid each time. A template makes it one
short line; its output is short and model-facing; every expansion is logged, so nothing runs unseen.

## The commands (`tpl` in ~/.local/bin, script scripts/tpl.py)
| Command | Does |
|---|---|
| `tpl list [--all]` | templates found from the cwd up (project-local), then the skill's; `--all` adds other projects' |
| `tpl show NAME` | the template file, and how long each @file/@json value is |
| `tpl NAME var=value ...` | expand and act by kind (below); a missing var with no default stops and lists what is missing |
| `tpl NAME ... --dry` | run kind: print the expansion (20 lines, 300 chars each; `--full` for all), run nothing |
| `tpl NAME ... --apply` | insert / multi: write (the default is a dry run with a preview) |
| `tpl new NAME --kind K [--local]` | a skeleton in the skill's templates/ (or the nearest project's .claude/templates/); never overwrites |
| `tpl log [N]` | the last N expansions (~/.cache/tpl/log: time, template, mode, vars, first 20 lines) |
Other options: `--root DIR` (base for insert files, e.g. a /tmp copy), `-C DIR` (look up templates from DIR), `--head/--tail N`,
`--out FILE` (text kind: write to a new file instead of printing).

## Kinds
- **run**: bash runs the body in `cwd:`; prints exit code, line count, first 12 and last 8 lines (like `q`), the lines matching
  `show:` (up to 10) and whether `expect:` was found; full output in ~/.cache/tpl/run/. `background: yes` detaches it: output to
  `log:`, and `done:` gets `exit N` at the end (wait on that file in one blocking call, no polling). A done file left from an
  earlier run stops the start.
- **text**: prints the expansion. For a brief, write the call into the brief (`run: tpl agent-brief-footer slug=x write=...`)
  rather than pasting the printed text: printing and retyping costs more than it saves.
- **insert**: header `file:` and `after:` or `before:`; the anchor text must occur in exactly ONE line. Lines get the anchor
  line's indentation (`indent: none` to keep the body's). Dry run by default: the anchor line and a 3-line preview.
  `--apply` copies each file to ~/.cache/tpl/backup/<time>-<name>/ first.
- **multi**: steps `@@ file: PATH` / `@@ after:` or `@@ before: TEXT` / lines. All anchors are matched on the original files
  before anything is written; any failure (file missing, anchor 0 or 2+ times, block already there) = nothing written.
- Inserts never delete or replace a line (the user's rule: never throw out code); a second `--apply` of the same block is refused.

## Template file (NAME.tpl)
```
name: tac-guard-off
kind: run
description: one line, shown by tpl list
cwd: src
expect: {{hash}}
var: out = /tmp/tpl-guard-off                       # a default
var: alloff = @json:plans/merge-profile.json#alloff.off each="{}=0" join=" "
var: hash = @json:plans/merge-profile.json#guards.0.expect
---
env {{alloff}} nice -n 19 dotnet run ... --out {{out}}
```
- `var: NAME` with no `=` is required. `{{var|default}}` in the body; filters `{{var:upper}}`, `:lower`, `:cap`; built-ins
  `{{date}}`, `{{project}}`, `{{tpl_dir}}`. A default may name other vars (`var: tag = {{date}}`).
- `@file:PATH` = the file's text; `@json:PATH#a.b.0` = a value from a JSON file (lists: `each=` format with `{}`, `join=`).
  Lists stay in ONE place this way. The same forms work on the command line (`out=@file:x`).
- Relative paths (cwd, root, file, @file/@json) start at the project folder that holds `.claude/templates/`; for the skill's
  own templates, at the current directory. A local template wins over the skill's on a name clash; a name not found from the cwd
  is looked up in other projects (`Projects/*/.../.claude/templates`) and says so.
- When to make one: the same text typed a second time, over ~200 characters or across several files. Not for one-offs.

## Per project
- 4X engine (`Projects/Our Games/4x Game Engine/.claude/templates/`): `tac-guard-off` (all-off kursk:whole:2 guard, list and hash
  from plans/merge-profile.json; `extra=TAC_NEW=0` for a toggle not yet in the list), `tac-suite` (Bench tactical in the
  background, `out=`), `tac-build`, `tac-toggle` (`Feature=FlameVeh "label=..." [tag=...]`: the 4-place toggle wiring of
  engine4x-tactical, 6 lines above the H85 BaseFire lines; if those lines ever move, change the anchors).
- Skill templates (templates/): `agent-brief-footer` (`slug=`, `write=`, `budget=`): the standard worker rules lines.

## Status
Built and tested 2026-12-05 (scratch copies only; no guard, suite or build run through it yet). Fails when: an anchor line is
edited (the step fails loudly, nothing written); a label holds a double quote (breaks the C# string); merge-profile.json moves.

## Related skills
context-hygiene (the short commands `q`, `g`, `peek`, `tpl`; why repeated text costs), agent-standards (briefs: put the tpl call
in the brief), engine4x-tactical (the toggle recipe tac-toggle follows), engine4x-dev (build and Bench), worker-merge
(merge-profile.json).

- Lesson (2026-12-05): a template with a fixed cwd/root runs in that tree even when called from a worktree. Make the tree a required var (`var: src`, `cwd: {{src}}`), never a default; the 4X tac-* templates are fixed this way.
micro-tests (tac-guard-off is its guard-hash step)
