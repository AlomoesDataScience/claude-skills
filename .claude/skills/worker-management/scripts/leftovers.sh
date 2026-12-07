#!/bin/bash
# leftovers.sh - list processes Claude or its workers may have left running: looping shells, sleeps, compiler servers, build
# nodes, game viewers, timeouts (worker-management "Finishing"; the user 2026-12-07: "there's an issue with workers leaving shells
# running that are just looping").
# Usage: leftovers.sh [MIN_AGE_SECONDS]   (default 60: ignore anything younger). Prints PID, parent, age, command; nothing = clean.
# It never kills: stop each by PID after checking it is ours (never pkill -f).
# Fails when: a loop is written in a language other than shell (a python while-loop shows as python3 only: check those by hand).
A=${1:-60}
ps -eo pid=,ppid=,etimes=,args= | while read -r pid ppid age args; do
  [ "$pid" = "$$" ] || [ "$ppid" = "$$" ] && continue
  [ "$age" -lt "$A" ] && continue
  case "$args" in
    *leftovers.sh*|*"ps -eo"*) continue;;
    *"bash -c while"*|*"bash -c until"*|*"sh -c while"*|*"; do "*sleep*|"sleep "*|"timeout "*|*VBCSCompiler*|*MSBuild.dll*nodemode*|*GalaxyViewer*|*Xephyr*|*"dotnet build"*|*"dotnet publish"*|*"dotnet run"*)
      printf "%-8s %-8s %6ss  %s\n" "$pid" "$ppid" "$age" "${args:0:150}";;
  esac
done
