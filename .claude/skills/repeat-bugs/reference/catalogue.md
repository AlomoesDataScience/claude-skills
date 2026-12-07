# Repeat-bug catalogue (classes we have hit more than once)

Status: active (2026-12-07). Built from: 4X `plans/fix-status.md` (63 rows, 2026-12-05/06), `src` git log (141 commits), the ledger
(`.claude/processes/ledger.jsonl` NC-1..12, BUG-*), `worker-merge/LOG.md` (19 numbered + 7 dated entries), the kaizen charter's
repeat-mistake row. Each class: what it looks like, why it happens, the check that catches it (poka-yoke), cases. Add a case line
every time a class recurs; a new class needs two cases.

## Code and model bugs

### C1. Scope leak: a change meant for one layer lands in another
- Looks like: a data/sim change shows up on screen (or a UI change moves sim numbers).
- Why: the request didn't name the layer, and I didn't ask or state it; shared helpers serve both layers.
- Check: before the change, write one line "scope: data only / render only / UI only, files: ...", and after it, check the diff touches only
  that layer (Sim/ vs App/) and the guard hash moves only if the sim was in scope.
- Cases: 2026-12-07 Earth curvature (asked "only for data stuff") also bent the Kursk view (BUG-MAP1; the user: "I said go, I ment only for
  data stuff"; "probably because I didn't specify"). Fix: view1 (Equal Earth view, data plane kept). Rule: map-rendering skill.

### C2. New system, old side doors (bypass paths)
- Looks like: a new pipeline (damage states, records) works for most events but some losses skip it; counts and repairs stay wrong.
- Why: the new system hooked the main path; older writers of the same state (mines, breakdowns, lab hits) still write directly.
- Check: list EVERY writer of the state the new system owns (`grep -n "\.Tracks\b\|Killed\s*=\|\.Dead\s*="`-style for the field) and
  route each through it, or mark the exception. A SelfTest that each cause produces a record.
- Cases: fix-status rows 9-12, 42 (mines on modelled vehicles, strip minefields, breakdowns, HitVehicle lab path bypass dmg1/dmg3).

### C3. Wrong category path
- Looks like: a thing takes the code path of a different kind (indirect HE treated as direct HEAT; own-side fire hitting friends).
- Why: a type switch defaults to the common case; a filter (side, kind) is missing on a new path.
- Check: for each new path, name the kinds it must accept and refuse; a counterfactual per refused kind (counterfactual-testing).
- Cases: row 41 (M-30 indirect shells as direct HEAT, 166 German tanks), row 16 (168 German vehicles touched by German planned fire).

### C4. State that is never reset (lifecycle)
- Looks like: a flag or clock outlives its cause (a repaired vehicle stays immobile; a re-call restarts the guns' arrival clock).
- Why: set and clear live in different files; the clear path was never written, or a restart path reuses the init path.
- Check: for every new state bit, find its set AND clear sites; for every clock, what restarts it and should that event restart it.
- Cases: row 44 (dmg1 Immobile never cleared after repair), row 13 (observer re-call restarts the arrival clock: 70 % of calls never land).

### C5. Dead values (data or code that cannot change anything)
- Looks like: a tuning value or data field that changes nothing when edited.
- Why: the code path was replaced or never read it; a literal shadows the data value.
- Check: sensitivity sweep (sens1-style): change the value, the result must move; grep the data key in code.
- Cases: row 1 (fire.json mgPractice/hitTables read by nothing), row 19 (round4.boundS can't change advance speed), row 62 (heAreaScale vs literal 0.25).

### C6. Whole-collection scans in hot loops
- Looks like: lag or a slow battle that grows with unit count; a click that rebuilds a whole tree.
- Why: a new rule scans all elements per element or per frame.
- Check: churn-fix / measure by part; any loop over all elements inside a per-element step is a review flag (csharp-code-review).
- Cases: rows 20, 61 (DrillCoBoundStep walked 55k elements), 59 (click rebuilt the tree), 2026-12-06 drag lag.

### C7. Order of processing (first-listed side wins)
- Looks like: mirrored equal sides do not come out even.
- Why: decisions read state already changed this step; effects applied mid-step.
- Check: symmetry test first (counterfactual-testing): two passes, decide from one snapshot, act at step end.
- Cases: dogfight symmetry bug (git: "dogfight symmetry bug fixed"), Fire.cs mid-step writes named by the ground worker.

### C8. Conservation broken (things made or lost from nothing)
- Looks like: money, fuel, men or stock appear or vanish; negative stock.
- Why: one side of a transfer written; a cap not checked.
- Check: logic-check both sides of every transfer; MCHECK-style asserts (negative stock); totals before = after + flows.
- Cases: git "fetched fuel taking more than the store held", "household purse fix", "three money bugs", market clearing K1-K3.

### C9. Double draw / both versions alive
- Looks like: something drawn or applied twice; a switch can't turn it off.
- Why: a replaced line kept beside its replacement (usually by a union merge, see P1).
- Cases: 2026-12-06 DrawTokens/DrawAir twice; 2026-12-07 grid, rivers, towns twice (NC-8).

### C10. Misread counts (helmet / Wald)
- Looks like: a fix that keeps men alive "raises casualties"; a sample that only holds survivors.
- Check: count per exposure, split killed/wounded/missing (counterfactual-testing traps section).
- Cases: 2026-12-04 rallies and healing raised casualties.

## Process and tool bugs

### P1. Union merge resurrects a replaced line (3 cases: the top repeat)
- Check: after every union merge, grep the merged file for BOTH the old and new version of each line the worker replaced; the
  foreign-lines diff against the pre-merge backup (worker-merge section 2 lesson).
- Cases: 2026-12-06 DrawTokens/DrawAir; 2026-12-06 lethal2 default resurrected; 2026-12-07 map4 grid/rivers/towns (NC-8).
### P2. Stale base content returns with a worker's merge
- Cases: 2026-12-05 drill4's stray tpl lines came back with op2. Check: diff vs the pre-merge backup, every added line is the worker's.
### P3. A lock or server handle leaks to a long-lived child (2 cases)
- Cases: NC-10 dbuild.sh v1 (fd 9 to VBCSCompiler), NC-12 my brief's hand-written flock (fd 3). Check: `ls -l /proc/<pid>/fd | grep lock`;
  use only dbuild.sh (DBUILD_VERB for publish/test).
### P4. Wait loops that never end or match themselves
- Cases: LOG 18 (workers' sleep loops), 2026-12-06 my 4 h loop, pgrep -f matching its own loop. Check: wait by PID or done file with a
  timeout; never pgrep -f in a loop.
### P5. Fixed but not in effect
- Looks like: "fixed" in a report, but the bug is still there for the user.
- Why: the fix lives in an unmerged worktree, behind a switch that is off, or in a doc only.
- Check: status words per fix (FIXED-MERGED / FIXED-UNMERGED / BEHIND-SWITCH-OFF / DOC-ONLY), never just "fixed"; docrev2 found a doc
  claiming App/WorldTiles.cs was built (only in worktree src-world1).
- Cases: fix-status rows 41-53 (13 rows), 2026-12-07 WorldTiles claim.
### P6. Stale status docs and copies that disagree (most common doc fault)
- Cases: fix-status DOC-STALE rows 1-7; docrev1 (10 findings) and docrev2 (9) on 2026-12-07; NC-9 answers in one place only.
- Check: redundant-docs (redundancy.py), doc-checker workers after a busy day.
### P7. Measuring with an unchecked tool
- Cases: NC-6 (bgplay drag under the idle guard measured nothing; xdotool missing), top under the idle guard. Check: prove the tool
  moves on a known change before trusting a "no change".
### P8. A required item missed in a release
- Cases: NC-7 (ANGLE and MicroCom notices missing since v0.2; single-file publish hides natives). Check: release-checklist, scan the
  published output, not the project file.
### P9. A gate's warning not read (chained commands)
- Cases: NC-11 (pushed despite PERSONAL DETAILS LEFT). Check: run the gate alone, read it, then act.
### P10. Reused names and duplicate writers
- Cases: worker slug reuse (air1 notes overwritten, ui1 caught), duplicate session after a restart (two writers in one worktree).
  Check: slug unused before every spawn; ListAgents after any restart.
### P11. Briefs or docs with stale facts
- Cases: git-hygiene draft's branch "4.X" from a stale memory line (now 5.X); brief naming a folder that is a file (LOG 12). Check: verify
  any fact copied from memory against the live system (`git branch --show-current`, `ls`).
