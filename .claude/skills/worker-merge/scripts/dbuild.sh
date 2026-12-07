#!/bin/bash
# dbuild.sh - run ONE dotnet build at a time on this machine (build lock; the user 2026-12-07: "The proposal for one build is good.")
# Why: one Sim build peaks ~1.7 GB; 3 workers + Claude building together swap a 7 GB box (kaizen/2026-12-07-build-speed.md).
# Usage: dbuild.sh [dotnet build args...]   e.g. dbuild.sh Bench -c Release
#   Runs: nice -n 19 dotnet build ARGS -nodeReuse:false, holding /tmp/claude-dotnet-build.lock (every session and worker shares it).
#   Waits up to 30 min for the lock, printing who holds it. Exit code = the build's.
# Fails when: a build is started without this wrapper (it does not wait); a hung build holds the lock (kill it by PID).
#   As it was (first version, same day): the build inherited fd 9, so VBCSCompiler kept the lock after the build ended.
L=/tmp/claude-dotnet-build.lock
if [ $# -eq 0 ]; then sed -n 2,7p "$0"; exit 0; fi
exec 9>>"$L"
if ! flock -n 9; then echo "build lock busy (held by: $(cat "$L.who" 2>/dev/null)); waiting..." >&2; flock -w 1800 9 || { echo "gave up after 30 min" >&2; exit 75; }; fi
echo "pid $$ $(date +%H:%M:%S) $PWD $*" > "$L.who"
# 9>&- : the build must not inherit the lock handle, or a compiler server it starts holds the lock forever (found 2026-12-07)
nice -n 19 dotnet build "$@" -nodeReuse:false 9>&-; rc=$?
: > "$L.who"; exit $rc
