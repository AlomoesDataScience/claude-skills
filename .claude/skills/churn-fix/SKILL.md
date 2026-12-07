---
name: churn-fix
description: "Find and fix churn in .NET code: churn vs leak vs CPU hotspot, garbage per step, probe by part, kept buffers, same-run check, churnscan.py. Use when the user says lag, churn, leak or stutter."
keywords: "churn, garbage, gc, allocation, alloc, lag, stutter, leak, memory leak, sawtooth, rss, gen0, gen2, hot loop, per frame, per step, tolist, linq, lambda capture, closure, boxing, string interpolation, memprobe, memcheck, memcheck-sim, countbytes, dotnet-counters, dotnet-trace, dotnet-stack, profiler, slow, performance, perf"
---

# Churn fix - find and fix churn quickly

Status: active (2026-11-29). **Origin:** the user 2026-11-29: "Can you make a churn fix skillset to quickly identify
and fix churns?" It builds on the 4X engine's churn hunt (2026-11-22/23: `plans/churn-fixes.md`,
`Build Proposal/memcheck/2026-11-22 leak report.md`) and the user's rule (memory `leak-or-churn`): "when in doubt
if I say memory leak and there is none, it's churn". solve-once applies throughout: measure, then read, then
test one hypothesis at a time.

## 1. Triage first: which problem is it? (one run, about a minute)
| Sign | It is | Go to |
|---|---|---|
| RSS sawtooth, the floor stays flat, many gen-0/1 GCs | **CHURN** (garbage made and collected) | 2 |
| The floor (heap kept after a full GC) rises with time or cycles | **LEAK** (held) | memcheck LEAK/HELD, CollectionAudit |
| Memory flat, CPU pegged on one core, slow or hung | **CPU hotspot** (an algorithm, not garbage) | 6 |
| Memory and CPU both fine, but the frame is late | the UI thread (draw or a timer doing sim work) | 6 |

- RSS from outside: `scripts/churnscan.py rss PID --every 1 --for 60` gives min, max, drops and a reading.
- From inside: the GC counters (`GC.CollectionCount(0..2)`, `GC.GetTotalAllocatedBytes`). In the 4X engine,
  MemProbe gives the verdict (LEAK above 1 MB per checkpoint, CHURN above 1024 KB per frame).
- Also list my own leftover processes (build servers, old viewers). A "leak" can just be my processes.
- Lag is not always churn. Kursk 2026-11-29 was CPU: an O(riders x elements) scan in Riders.cs TryMount.

## 2. Measure garbage per frame or step (the baseline)
- One fixed run: the same seed, the same scenario, the same length. Write down the self-test or baseline line
  (counts, events per minute). Every fix must leave it **identical**.
- The number to cut is **KB allocated per frame or step**: `GC.GetTotalAllocatedBytes(false)` before and after
  each frame or step. Not RSS, which is too coarse.

## 3. Probe by part BEFORE reading for fixes (the lesson that saved the most)
- Split the step into named phases and count the bytes each one allocates (MemProbe.Phase, or a `CountBytes`
  probe around each part). Then split the biggest phase again, until one part holds most of the garbage.
- **Why:** on 2026-11-23 my reading guessed wrong twice (sight 3a/3b/3d saved 28 of 491 KB). The probe found
  the real causes in one run each: an empty SortedDictionary walk (444 KB) and a lambda capture (2,128 KB).
- The probe counts all threads, so wrap only parts where nothing else runs at the same time.

## 4. Find the line: read the hot part (summarize-logic) with the scanner
`scripts/churnscan.py scan FILES|DIRS --hot Step,Tick --loops --n 40` lists the allocating lines inside the
named methods, loop bodies first. Use it as a candidate list only, then confirm each line with the probe.
The usual causes, biggest first in our code:
1. **Lambda captures in a per-element body.** A `Parallel.For` body, or a loop whose inner lambda uses the
   body's locals, makes a closure object every iteration, even for elements that skip early (Fire.cs 2d:
   54k a step). Fix: move the work into a method taking parameters, or make the lambda `static`.
   **Scope error (Kursk 2026-11-29, Fire.cs FS: 2.6 MB a step):** a capturing lambda anywhere in a method makes
   its closure on entry, even when the method returns early before the lambda. Fix: move the lambda's part into
   its own method (FS / MakeFS).
2. **Copies to iterate:** `.Keys.ToList()`, `.ToList()`, `.ToArray()` only to loop safely. Fix: keep a field
   list, `Clear()` and refill it; or iterate and collect changes for later.
3. **LINQ chains per step** (`Select/Where/ToList`, `Any(e => ...)` with captures): iterator plus delegate
   objects. Fix: a plain for loop into a kept buffer.
4. **New collections per call** (`new List<>`, `new HashSet<>`, arrays sized per step). Fix: a field reused
   with `Clear()`, `ArrayPool<T>.Shared`, or `stackalloc`/`Span<T>` for small fixed sizes.
5. **Enumerating empty or sorted collections:** a SortedDictionary/SortedSet enumerator allocates a stack
   even when empty (Fog LostSight 3e). Fix: check `Count == 0` first.
   Walked per element (every squad walking its picture's contacts): keep a list beside it, rebuilt only when a
   version counter says the set changed (Fog Picture.All(), 2026-11-29: riders 237 -> 2 KB a step).
9. **Rebuilding a whole index for one new item** (a spatial grid cleared and refilled when one trench is added).
   Fix: add only the new items when the source only grows (Works.cs trench grid, 2026-11-29).
6. **Strings in hot paths:** `$"..."`, `ToString()`, concatenation for log lines or keys. Fix: build only when
   the log is on; use int or struct keys.
7. **Boxing and interface enumeration:** a struct passed as object, `foreach` over `IEnumerable<T>` or
   `IList<T>` (boxes the enumerator). Fix: concrete types (`List<T>`, arrays).
8. **Snapshots rebuilt each tick** (viewer timelines, draw lists): "handled leaks that come out as churn"
   (the user 2026-11-22). Fix: keep and update in place, or snapshot less often.

## 5. Fix, one at a time, and check
- **One fix, one run.** Measure KB per step before and after each fix, so each saving is its own number.
- **Old code kept as a comment** ("... as it was (<feature>, <date>)"), with the new line under it (memory
  `never-throw-out-code`).
- The baseline line, the events per minute and the checks must be **identical**. Different means the fix
  changed behaviour: revert it and reread.
- Keep a toggle when the fix changes logic, not only allocations. Run the project's full test suite once at
  the end (4X: `Bench -- tactical`).
- Stop when the verdict is OK (under the limit), or when the top part is real new data each step. Reuse
  then only moves the cost: report it and let the user rule.
- Write the result in the project's churn plan with before/after KB and the results file.

## 6. When it's CPU, not garbage
- Phase timers first (ms per phase, as the Bench "step phases" line), then split the top phase.
- **A hang** = a loop that grew with N², or a retry that never ends. Grab the thread stacks of the live process
  (`dotnet-stack report -p PID`) and the top frame names the loop. Without the tool, a probe at each phase
  boundary shows the last phase entered.
- **A slow step** = `dotnet-trace collect -p PID --duration 00:00:30`, then
  `dotnet-trace report FILE topN -n 25` for the busiest methods as text.
- Typical fixes: build a lookup once per step (spatial grid, per-side lists) in place of every-vs-every scans;
  throttle work that doesn't need every step; keep sim work off the UI thread.

## Tools
| Tool | Status | Use |
|---|---|---|
| `scripts/churnscan.py scan` | here | allocating lines in hot methods and loops |
| `scripts/churnscan.py rss PID` | here | sawtooth vs rising floor from outside |
| dotnet-counters | **not installed** (the user's install) | `dotnet-counters monitor -p PID --counters System.Runtime`: alloc rate, gen-0/1/2 GCs, heap, live |
| dotnet-trace | **not installed** | CPU sampling (above); `--profile gc-verbose` adds allocation ticks by type |
| dotnet-stack | **not installed** | thread stacks of a hung process |
| dotnet-gcdump | not needed yet | heap snapshot, for a LEAK, not churn |
Install line, when the user agrees: `dotnet tool install --global dotnet-trace` (and the same for counters and stack).

## Per project: 4X engine (engine4x-dev)
- Sim only: `dotnet run -c Release --no-build --project Bench -- memcheck-sim:whole:10` gives the MemProbe
  verdict, KB per frame and garbage per phase. The fire and sight part probes print under "Inside the battle
  step" when CountBytes is on.
- Viewer: `GalaxyViewer --memcheck drag|zoom|zoom-fast|play|reopen [--kursk whole]`, run on bgplay :5 only.
  Reports go to `Build Proposal/results/`.
- History and open items: `plans/churn-fixes.md` (B done: 4,306 -> 297 KB/frame; D, the Kursk view, and E,
  the galaxy, are open).
- Speed (CPU): `Bench -- kursk:whole:2` prints ms per game minute and the step phases. The user's target is 2 game
  minutes of the whole Kursk OOB in 0.5 s or less.

## Fails when
- The probe's own logging allocates enough to hide small churn. Sample less often.
- The garbage is real new data each step. Reuse only moves the cost; report it instead.
- Kept buffers keep the old capacity after a peak (a slow held growth that looks like a leak). Trim on a phase
  change if the peak was rare.
- Parallel code shares a reused buffer. That breaks the threading rule (parallel parts only read): use one
  buffer per thread, or keep that part serial.

## Related skills
solve-once (hypotheses, one per run), summarize-logic (read the hot part), logic-check, engine4x-dev (Bench,
memcheck, build rules), context-hygiene (cap probe output), game-setup (lag in other people's games: settings,
GPU, not code).
map-rendering (drawing maps in OUR engines: data geographic, display projection separate, layers in the drawing plane), benchmarking (measuring builds and speed-ups)
