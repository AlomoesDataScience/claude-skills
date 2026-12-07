---
name: continuous-improvement
description: "Continual improvement the ISO 9001 way: plan-do-check-act, nonconformities with corrective action and verification, scheduled reviews, and re-checking old fixes when conditions change. Use when a review is due, after any miss, or when conditions change."
keywords: "continuous improvement, continual improvement, ISO 9001, ISO, PDCA, plan do check act, kaizen, nonconformity, corrective action, root cause, management review, internal audit, risk-based thinking, changing conditions, regression, best practices evolve, never know best practice, re-validate"
---

# Continuous improvement - we never know best practice; we keep checking

**Origin (the user 2026-12-06, rule):** "we're trying to pretend we're an ISO certified company. ... one of them is continuous
improvement, we gotta recognize we will never know best practices, and that we should always be evaluating and improving them, and
checking if something broke because of a changing condition. Continuous improvement skill."
(ISO 9001:2015 calls it continual improvement, clause 10.3; nonconformity and corrective action 10.2; monitoring and evaluation
9.1; internal audit 9.2; management review 9.3; risks and opportunities 6.1.)

## The loop (PDCA)
1. **Plan:** a change with its expected effect and how it will be measured (work-ledger prediction).
2. **Do:** make it, small.
3. **Check:** measure against the prediction (performance-evaluation, skill-evaluation, process-evaluation).
4. **Act:** keep and document (process card, skill), or undo and record why.

## Nonconformity -> corrective action (every miss)
A rule broken, a skill not followed, a bug that a process should have caught: record it (ledger kind=finding, NC-<n>), contain
it (fix the instance), find the root cause (skill-debugging), act on the cause (solutions-probe), and later verify the action
worked (the miss class does not recur). Closing without the verification is not closing.

## Look around: "why does that exist?" (the user 2026-12-06)
"Easy improvements are made by looking around you and saying wow, why does that exist. I know it is hard for an LLM to do that, but
the point is, you're in plato's cave." At every review and whenever a tool, file, step, wait, warning or habit is met, ask: why does
this exist, what would happen without it, is the reason still true? Examples found that way 2026-12-06: a wait loop running 4 h for
nothing; hints on every background notification; 247 hints from a stale worktree's duplicate skills; status written in five places.
The user carries one track at a time (memory the user-is-human): finding these is my job, not his.

## Changing conditions (re-validate)
A fix holds only under the conditions it was made in. On each review list what changed (new model version, new tools, new
skills, code moved, hook changes, machine, the user's rules) and re-run the checks of the fixes that depend on it: ledger verify,
route tests, skilluse, the merge guards. A check that used to pass and now fails is a nonconformity, even if nobody noticed.

## The review (scheduled: the hook's adherence audit every 15 prompts is the short form; a full review weekly)
Inputs: skill adherence rate, open nonconformities, process evaluation, scorecard moves, prediction calibration, the user's
complaints verbatim. Outputs: actions with owners in the ledger, card and skill changes, one paragraph to the user.

## Weekly performance review and kaizen event (the user 2026-12-06)
"every week I'm going to have a performance review, and we're going to do a process improvement push. Continuous improvement means
this is not the only time we process improve. Consider this a Kaizen event." Each week: the review (inputs above), then one scoped
improvement push on the process the review ranks worst (lean skill: observe, eight wastes, constraint, countermeasures, standardize).
Scope it to one process with a goal and an end, like a kaizen event (a focused week on one issue), so the push doesn't sprawl.

## Fails when
- Reviews produce documents and no changed behaviour: count actions verified, not reviews held.
- Every small miss triggers a heavy process: contain trivial ones in a line; the full loop is for repeat or costly misses.

## Related skills
skill-adherence, skill-evaluation, skill-debugging, solutions-probe, process-evaluation, process-documentation, work-ledger,
tradeoff-analysis, performance-evaluation., standard-failures (when a standard breaks)
