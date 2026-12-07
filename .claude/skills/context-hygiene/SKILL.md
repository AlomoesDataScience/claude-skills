---
name: context-hygiene
description: "Working rules that keep context small: OCR over screenshots, crops, batched calls, capped outputs, sections not whole files. Use in every task, especially screens, shell work and long sessions."
keywords: "without, losing, quality, text, full, shots, tool, scripts, pasted, file, contents, load, step, needs, unload, ends, doing, check-skills, hook, points, message, commands"
---

# Context hygiene

The user (2026-11-09): "the full size screens are not necessary, OCR is better, we do need to set up proper rules"
... "I'm afraid this will impact performance if we do it wrong." Measured basis: `Proposals/Done/Context cost/Context cost
review.md` (screenshots 17%, Bash output 27%, inline scripts and file contents 21%, average context 240k).
Everything that enters the context is re-sent on every later request until a clear - so each rule saves many
times its size. **Quality first**: when a rule would make me guess, take the bigger look and say why.

## Screens (games, apps)
1. **Text first**: `bgplay.py text [box] [--find WORD]` gives each text line with its centre (click targets);
   `bgplay.py read REGION` for known panels; `dom6bg.py read ...` in Dominions. Most "what's on screen" and
   "where is the button" questions end here.
2. **Picture only when the picture is the point** (unit positions, map geometry, colours, layouts, a screen
   seen for the first time) - and then **a crop** (`shot --box X0 Y0 X1 Y1`) or the half-size default `shot`.
   `--full` only when small detail across the whole screen is needed (first map of a battle board).
3. **Never re-read** an image already seen; after an action, check the change by text (or a crop of the
   changed area).
4. Waits and checks report in one line (`act`, `isloading`) - don't follow them with a screenshot unless the
   one line says something unexpected.

## Tool calls
- **Batch**: one script per step; independent calls in parallel; no one-line probes (each call re-sends the
  whole context).
- **Cap output**: `| head -n`, `grep -c`, `--n`; scripts print summaries, not dumps. Never `cat` a big file.
- **Read sections**: grep for the heading or line, then `Read` with offset/limit. Skills: read the section
  needed, load a whole skill only when its method is being used.
- **Write big files with a script or a template on disk**, not pasted through Write when avoidable; never
  read a file back just to check a write.

## Reading code (the user 2026-12-01: "compaction is thrashing ... ideally we have a way to make that cheaper")
Measured that day: file reads were 94 % of tool result text, 59 % of it from files read again after a compaction.
1. **By method, not by line range**: `peek FOLDER Method1 Method2` (several per call). Comments are dropped (36 % of
   Sim/Tactical, 52 % of Riders.cs); `--comments` when the old code or the user's quote is the point.
2. **Read once, keep a card**: the snippets to change and the design go to `plans/code-cards/<task>.md`, named in
   WORKING.md. After a compaction read the card, not the code.
3. **Write in the stretch that read it.** Reading again without having written = stop, make the card, write.
4. A result over ~150 lines needs a reason. Fails when the bug is in a comment or between methods: read the raw range.

## When a call errors (failure protocol, the user 2026-11-16)
Origin: the Skill tool said "Unknown skill: engine4x-dev" and Claude retried the same call six times over the
session, with two spellings. The user: "consider failure protocols for if there's an error."
1. **Never resend the same failing call.** One error = stop that path. Change something real (the input, the
   tool, the fallback) before the next try. The one exception is a transient error (timeout, "no verdict"),
   which may be tried once more, unchanged.
2. **Read the error, then look for a known answer**: grep the skills and memory for the error text
   (`grep -rn "<text>" .claude/skills`). Example: check-skills already says to Read a folder skill's SKILL.md
   on "Unknown skill".
3. **Use the fallback and carry on**: Read in place of Skill, Read and Edit in place of Bash, another source in
   place of a site that refuses. Never work around a permission denial or a site's block. Those go to the user.
4. **Fix it at the source if it cost a wasted call**: a hint in the hook, a line in the skill. Then say so to
   the user in one line.
5. **Twice on the same wall = stop and report** what failed, what was tried and what is needed. Don't loop.

## Shell commands (short commands in ~/.local/bin, scripts in this skill's bin/)
| Command | Instead of |
|---|---|
| `q CMD` | any command with unknown or long output: full output to ~/.cache/q/*.log, prints exit code, line count, first 12 + last 8 lines (`-n/-t/-w` to change); then `grep PAT LOG` / `sed -n A,Bp LOG` |
| `g PATTERN [PATH] [-m 3] [-T 40] [-i]` | `grep -rn`: matches per file, then capped lines |
| `peek FILE` / `peek FILE HEADING words` / `peek FILE 120:160` | `cat` or reading a whole file: outline, one section, or a range |
| `peek FILE.cs` / `peek FILE.cs\|FOLDER METHOD ...` | `sed -n A,Bp File.cs`: outline, or those methods without comments |
| `tpl NAME var=value ...` | typing the same long text again (a 60-name env list, 4-file toggle wiring, brief rules): a saved template, run / printed / inserted at anchors, logged (templates skill) |
| `bgp ...` `ho ...` `ctxa` `skl ...` | `python3 -I "/home/.../game-ui/scripts/bgplay.py" ...` etc. (handoff, context-audit, skills-manager) |
- **Commands short**: a reusable analysis goes into a script on disk ONCE (in the skill it belongs to), then
  is called with arguments - no 60-line heredoc Python per question (inline scripts were 2.5 M tokens).
- One `cd` + several steps joined with `;` in one call beats several calls.

## Skills and memory
- Load every skill the step needs (check-skills; light mode ended 2026-11-17, the user: "put them back on"); already
  loaded in this context = don't reload. Skills are not where context should be saved.
- Durable facts go to their home (skill, memory, plan file) at once - then they don't need to stay in context.

## Task ends
- Switching projects, near the compaction point, or the user asks: **unload** (hand-off file, then the user clears).
  autoCompactWindow is "auto" (seen 2026-12-02 in ~/.claude/settings.json), so there is no fixed 250k or 150k
  limit to count from; the old "~100k" rule was for the 150k limit. Don't ask for a clear at every task end: The user
  2026-12-02, after two early asks in a fresh session: "didn't we just clear? I think you have a stale in your documentation."

## Measure
`python3 -I .claude/skills/context-hygiene/scripts/verify.py` - checks the whole context system (settings, hooks,
routing, budgets, archive, review and cleanup tools); run after changing any of it.
`context-audit` after a change; compare req, avg ctx and the source table with the 2026-11-09 baseline.

## Related skills
unload, context-audit, check-skills, game-ui (`text`, `read`, `shot --box`), loading-screens, templates (`tpl`: repeated text as one call).
micro-tests (small named checks keep test output small)
human-interface (LLM fatigue: context overload).
