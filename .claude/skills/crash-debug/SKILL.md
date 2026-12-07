---
name: crash-debug
description: "Debug a crash or exception in our .NET programs: capture the output, read the stack trace (innermost exception, first frame of ours), reproduce small, hypothesis from the named line. Use when a build, bench or tool crashes."
keywords: "crash, exception, unhandled exception, stack trace, stacktrace, traceback, NullReferenceException, IndexOutOfRangeException, KeyNotFoundException, InvalidOperationException, OverflowException, StackOverflow, access violation, segfault, core dump, dotnet-dump, inner exception, aggregate exception, exit code, it crashed, throws"
---

# Crash debug - from a stack trace to the line, once

**Origin:** drafted by skillspam1 2026-12-07 from the user's ask to fill out obvious best practices. The method is solve-once applied to
a crash: the trace names the place, so read there before running anything again.

## The method
1. **Capture everything, once.** Rerun only if the first output was lost; pipe to a log (`q CMD` or `CMD > /tmp/<slug>/run.log 2>&1`)
   and note: exit code, command line, commit and branch (the run stamp), toggles, seed, input file. A crash you cannot rerun with
   the same inputs is not yet a crash you can fix.
2. **Read the trace bottom-up for the cause, top-down for the place.**
   - The **innermost** exception (`---> ` / `Inner exception`) is the real cause; outer ones are wrappers. `AggregateException`
     (parallel loops, tasks): read every inner one.
   - The **first frame in our code** (our namespaces, our file paths) is where to read; framework frames above it say what our
     call asked for (a `Dictionary` frame above us = a missing key).
   - Line numbers need a build with symbols (Debug, or Release with portable PDBs, which is the .NET default); no line numbers =
     rebuild that project with symbols before guessing.
3. **Know the usual meanings:** NullReference = something never set or already cleared (find where it should have been set);
   IndexOutOfRange / ArgumentOutOfRange = a count and an index from different lists, or an off-by-one; KeyNotFound = an id in data
   or state that was never registered (often json-validation); InvalidOperation "collection was modified" = a list changed
   while being enumerated; Overflow (only in `checked`) or a silent wrap = integer scale too small (engine4x-numbers);
   StackOverflow = runaway recursion (no trace in managed output: look at the last log line and recursive methods);
   a process killed with no exception (exit 137 = SIGKILL, often the out-of-memory killer): check RSS (churn-fix), not the code line.
4. **Read the named method whole** (by method, `peek FILE Method`), and its callers one level up. Write the hypothesis in solve-once
   form: text, reading, "if so then", the smallest test.
5. **Reproduce small.** Smallest world, one seed, one scenario, the named check group (micro-tests); add a guard test that fails
   now and must pass after the fix.
6. **Fix the cause, not the symptom.** A null check or `try/catch` that hides the crash is a patch; allowed only when null is a
   legal state, said in a comment. Old lines stay as comments "as it was (<feature>, <date>)".
7. **Confirm:** the guard test passes, guard hashes unchanged (unless the bug changed results, then say by how much), then one
   wider run. Record it (work-ledger `kind=bug`, evidence pointer to the line).
8. **Two surprises on one crash = stop and reread** the summary of that code; don't loop runs.

## Per project
- 4X engine: builds through `dbuild.sh` (worker-merge/scripts, the build lock); bench groups by name (micro-tests); the viewer
  (Avalonia): exceptions on the UI thread can be swallowed by the dispatcher, so check the console log and the app's own log, not
  only the window.
- A hang is not a crash: `dotnet-stack report -p PID` (if installed) shows where each thread waits; a deadlock or busy loop shows
  there. For a native crash with a core dump, `dotnet-dump analyze` then `clrstack`; ask the user before installing tools.
- Python tools: the last line of the traceback is the cause; the deepest frame in our script is the place.

## Fails when
- The crash is in a third-party or native library with no frame of ours: record versions and inputs, then ask whether to report
  it upstream or work around it (the user decides).
- The bug is non-deterministic (threads, timing): one rerun proves nothing; read the shared state and order (engine4x-tactical) first.

## Related skills
solve-once (hypotheses from named lines), summarize-logic, logic-check, micro-tests (small repro), churn-fix (memory and OOM),
engine4x-dev (builds, bench), work-ledger (record the bug), json-validation (bad data behind KeyNotFound), game-setup (game crashes, not our code).
