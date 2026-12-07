# Standards for our Python and shell tools (skill scripts, generators)

Status: active (2026-12-07). Masters named per rule.
1. **Run as `python3 -I <path>`** (isolated: no stray imports from the current folder). Master: write-skill 5.
2. **Module docstring = usage**; run with no arguments = print it and exit; a script that drives a game or changes files never acts on
   zero arguments. Master: write-skill 5.
3. **Portable paths**: derive from `__file__` (walk up to `.claude`) or `$HOME`; no user names, no `~/Desktop/<workspace>` literals.
   Master: skill-portability 1.
4. **Inputs are untrusted** (downloads, dumps, game files): parse, don't execute; downloaded files in their own folder. Master: harness rules.
5. **Never delete**: `gio trash`, not rm; scripts that remove things move them to a holding folder. Master: memory never-throw-out-code, cleanup.
6. **Processes**: kill only by PID, only what we started; never `pkill -f` or `pgrep -f` in loops; every wait has a timeout and ends
   by PID or done file; no endless `while sleep` loops; check leftovers.sh at the end. Masters: worker-management, repeat-bugs P3-P4.
7. **Cap output** (head, --chars, summaries): a script's output enters my context. Master: context-hygiene.
8. **Secrets**: never print, log or commit keys; keys live in `~/.config/<tool>/` with 600 rights. Master: secrets-privacy.
9. **Re-run after every edit**: a script edited and not re-run is broken until proven otherwise (NC-13). Master: this file.
10. **Locks and servers**: a long-lived child must not inherit a lock handle (`9>&-`, never hand-written flock). Master: repeat-bugs P3.
11. **Gates are run alone and read** (export, checks): never chain a gate with commit/push. Master: skills-manager export gate.
12. **Shell**: `set -u` style care with paths that have spaces (quote everything: our workspace path has a space).
