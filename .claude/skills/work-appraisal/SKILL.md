---
name: work-appraisal
description: "Appraise work on four axes scored 1-5 against fixed anchors with evidence: difficulty, skill (how well done), value (time and quality gained), wonder (would an expert ask 'how?'). Use when reviewing finished work, a week, or a release."
keywords: "appraisal, evaluate work, difficulty, skill, value, wonder, alien, wow, magic, how good was it, scorecard of work, self assessment, calibration, anchors, rubric, state of the art, compared with normal practice, transferable"
---

# Work appraisal - difficulty, skill, value, wonder

**Origin (the user 2026-12-06, rule):** "Construct a skill to evaluate the difficulty, the skill, the value, and the wonder of what you just
did, and then implement it on everything we did. Mind, I intend for this skills list to be entirely transferable to any LLM of
sufficient intelligence and capacity. We're building something very important for the future."

## The axes (score 1-5; every score cites evidence; no evidence = no score)
| Axis | Question | 1 | 3 | 5 |
|---|---|---|---|---|
| **Difficulty** | How hard was it to do at all? (novelty, length of the reasoning chain, uncertainty, constraints) | routine, known recipe | several unknowns, some design needed | no known recipe; many interacting constraints |
| **Skill** | How well was it done? (verified correct, method followed, rework, simplicity) | wrong or reworked | correct, some rework or loose ends | correct first time, verified, minimal, nothing left running |
| **Value** | What did it buy? (hours saved x uses, quality lifted, risk removed; measured or banded) | nothing measurable | saves hours on a few jobs, or fixes a real defect | changes the speed or quality of everything after it |
| **Wonder** | Would an expert in the field look and ask "how?" (beyond state of practice, a lot from a little, a new capability, generality) | normal practice | better than normal practice | not seen elsewhere, or done far faster or more simply than known |

## Rules (calibration against self-flattery)
1. **Baseline first:** write what a competent normal team would have done and how long it would take. Difficulty and wonder are
   scored against that, not against our own past.
2. **Evidence per score:** a file, a number, a measure, a test. Value without a measure is a band with its reason.
3. **Wonder needs a comparison:** name the nearest known work (archive or web, with the user's review). "I don't know of any" is
   allowed only with the search scope stated.
4. **Low scores are useful:** a 1 on value says stop doing that kind of work; a 5 on difficulty with a 2 on skill says slow down.
5. **Combine nothing into one number:** the four axes answer different questions; the priority skill uses value, process
   evaluation uses skill, the alien bar uses wonder.
6. **Re-appraise value later:** value is a prediction at first; check it after real use (work-ledger prediction records).

## Output
A table: work, baseline, D, S, V, W, each with its evidence in a few words; then the two or three conclusions it supports.

## Transferability
Written in model-neutral terms: any capable model or person can apply it with a record of the work. Tool names appear only as
examples of evidence.

## Fails when
- The appraiser did the work: self-scores drift up. Have a fresh reader (a worker or the user) score a sample, and compare.

## Related skills
performance-evaluation, process-evaluation, priority, tradeoff-analysis, counterfactual-testing (baselines), continuous-improvement.
