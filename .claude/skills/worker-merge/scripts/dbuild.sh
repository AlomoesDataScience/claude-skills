#!/bin/bash
# dbuild.sh - run ONE dotnet build at a time on this machine (build lock; the user 2026-12-07: "The proposal for one build is good.")
# Why: one Sim build peaks ~1.7 GB; 3 workers + Claude building together swap a 7 GB box (kaizen/2026-12-07-build-speed.md).
# Usage: dbuild.sh [dotnet build args...]   e.g. dbuild.sh Bench -c Release   (DBUILD_VERB=publish|test for those; never hand-write flock)
#   Runs: nice -n 19 dotnet build ARGS -nodeReuse:false, holding /tmp/claude-dotnet-build.lock (every session and worker shares it).
#   Waits up to 30 min for the lock, printing who holds it. Exit code = the build's.
# Fails when: a build is started without this wrapper (it does not wait); a hung build holds the lock (kill it by PID).
#   As it was (first version, same day): the build inherited fd 9, so VBCSCompiler kept the lock after the build ended.
L=/tmp/claude-dotnet-build.lock
if [ $# -eq 0 ]; then sed -n 2,7p "$0"; exit 0; fi
exec 9>>"$L"
holders(){ for d in /proc/[0-9]*; do ls -l "$d/fd" 2>/dev/null | grep -q "claude-dotnet-build.lock$" && [ "${d#/proc/}" != "$$" ] && echo -n "${d#/proc/}:$(cat "$d/comm" 2>/dev/null) "; done; }
# as it was: if ! flock -n 9; then echo "build lock busy (held by: $(cat "$L.who" 2>/dev/null)); waiting..." >&2;
if ! flock -n 9; then echo "build lock busy (held by: $(cat "$L.who" 2>/dev/null); processes with the lock open: $(holders)); waiting..." >&2; flock -w 1800 9 || { echo "gave up after 30 min" >&2; exit 75; }; fi
echo "pid $$ $(date +%H:%M:%S) $PWD $*" > "$L.who"
# 9>&- : the build must not inherit the lock handle, or a compiler server it starts holds the lock forever (found 2026-12-07)
# publish too (2026-12-07, NC-12: my app1 brief hand-wrote "flock FILE sh -c 'exec 9>&-; ...'", which leaks flock's own fd 3 to the
# compiler server; aot1 waited 461 s). Usage: DBUILD_VERB=publish dbuild.sh App -c Release -o DIR
VERB="${DBUILD_VERB:-build}"; case "$VERB" in build|publish|test) ;; *) echo "DBUILD_VERB must be build, publish or test" >&2; exit 64;; esac
# nice -n 19 dotnet build "$@" -nodeReuse:false 9>&-; rc=$?   # as it was (build only)
nice -n 19 dotnet "$VERB" "$@" -nodeReuse:false 9>&-; rc=$?
: > "$L.who"; exit $rc
