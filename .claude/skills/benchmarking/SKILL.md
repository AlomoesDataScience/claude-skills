---
name: benchmarking
description: "Measure speed and load honestly: a prediction first, one change at a time, nothing else running, cold vs warm, repeated runs, a tool proven on a known change, time and peak memory. Use when timing builds, runs or a speed-up."
keywords: "benchmark, measure, timing, how long, how slow, speed up, faster, before and after, cold build, warm build, incremental, peak memory, RAM, /usr/bin/time, wall time, CPU ticks, proc stat, profiling build, msbuild performance summary, ReportAnalyzer, sampler, load test, is it faster"
---

# Benchmarking - measure speed and load so the number can be trusted

**Origin (the user 2026-12-07):** "building new builds and merging takes way too long ... Is there anyway to make it faster?" / "Oh it's also
compute intensive". Measuring first found the real cause (a trim analyzer: ~80 of 85 s) that guessing had missed; worked record:
`.claude/processes/kaizen/2026-12-07-build-speed.md`.

## The method
1. **Name the question and the prediction** before any run (solve-once): "a Sim change costs ~90 s; seeding worktrees halves it".
2. **One variable per run, nothing else running**: check `pgrep -a dotnet`, workers idle, the build lock free. One build at a time
   (dbuild.sh) is also the honest way to measure.
3. **Prove the tool first** (repeat-bugs P7): the timer or sampler must move on a known change. `/usr/bin/time -f "%e s %M KB"` gives
   wall time and the peak RSS of the top process only (a compiler server's memory is not in it: read `/proc/<pid>/status` VmRSS).
   CPU: `/proc/<pid>/stat` fields 14+15 (ticks), before and after. A process counter by name matches wrappers too: count by exact command.
4. **Cold vs warm vs incremental:** say which each run is; the first run after a project-file change includes restore. Repeat the
   interesting runs (2-3) and report the spread.
5. **Find where the time goes before fixing:** MSBuild `-clp:PerformanceSummary` (task times), `-p:ReportAnalyzer=true -v:d`
   (per-analyzer times: the table needs -v:d), a binlog for more; for runtime, churn-fix's probe-by-part.
6. **Change one thing, re-measure the same way,** and check the result is still right (guard hash unchanged for an engine build).
7. **Record a table:** run, what changed, cold/warm, time, peak memory, verdict; the proposals with their measured payoff. Keep the old
   value beside the new one.
8. **Sanity check the win** (sanity-check skill): a 5x speed-up gets one more clean run before it is reported.

## Fails when
- The machine is shared (the user's apps, Discord, a browser): free RAM and CPU move under you; repeat, or log `free -m` beside the runs.
- A warm server or cache hides the cost the next person will pay (state cold/warm every time).

## Related skills
churn-fix (runtime lag and memory churn), performance-evaluation (model results vs history), sanity-check, solve-once, worker-merge
(dbuild.sh, the gate), repeat-bugs (P3 lock leaks, P7 unchecked tools)
