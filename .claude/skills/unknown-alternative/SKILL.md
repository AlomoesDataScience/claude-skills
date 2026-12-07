---
name: unknown-alternative
description: "Judge how effective something that worked really was: against doing nothing, the known options, and an unknown better option never tried; mystery.py estimates the unseen option's likely edge and whether searching pays. Use after a success."
keywords: "unknown alternative, mystery option, mystery positive option, effectiveness, it worked, success, compared to what, opportunity cost, outcome bias, resulting, counterfactual baseline, best of n, order statistics, expected maximum, explore exploit, value of information, satisficing, regret, unseen option, untried option, better option, how effective was it, did it really work, regression to the mean, placebo, hawthorne"
---

# Unknown alternative - "it worked" is not "it was the best we could do"

**Origin (the user 2026-12-07):** "we're going to estimate here effectiveness in cases where things work out compared to an unknown mystery
positive option, write up a new skill for that." My reading (OPEN until he confirms): when something works, score it against
three baselines, the last being an option we never found, and estimate how much better that unknown could plausibly be, so we
know whether to keep searching. First case: his "deliberate enforced rest helped" (2026-12-07).

## The method
1. **Name the result and its measure.** What worked, by how much, measured how (counted after practice, not estimated: The user's
   rule). One event is one sample: say so.
2. **Baseline 1, doing nothing.** Would it have improved anyway? Regression to the mean (a bad day is followed by a better one),
   natural recovery, the Hawthorne effect (being watched changes behaviour; note the original study's own reliability is disputed),
   placebo. Subtract what doing nothing would have given.
3. **Baseline 2, the known options.** What else was on the table, and what would each have given (counterfactual-testing,
   thought-experiment)? Our pick's edge over the next best known option.
4. **Baseline 3, the unknown option.** How many options did we actually consider (N), and how many plausibly exist that we never
   saw (K)? Run `python3 -I scripts/mystery.py N K --sd S --gain G` (S = how much the options' outcomes typically differ, G = our
   measured gain). It gives the expected extra from the unseen options, the chance one beats our pick (K/(N+K)), and an
   effectiveness ratio. Worked example: considered 2, about 8 more exist, options differ by ~30 min, we gained 52 min: the best
   we would expect to find gains ~81 min, so we got ~64% of it, and there is an 80% chance something better exists.
5. **Is searching worth it?** Value of information: expected extra x how often the choice recurs, against the cost of a search or
   a trial. Recurring choices (daily schedule, every build) justify search; one-off choices rarely do. Cheap trials first.
6. **Report:** the gain over each baseline, the guessed N, K, S marked as guesses, the ratio as a range (try K low and high), and
   the call: keep it, keep it and probe one alternative, or replace it.

## Traps
- **Outcome bias ("resulting"):** a good result from a bad decision, or the reverse. Judge the choice by what was knowable then.
- **Survivorship (Wald) and the helmet trap** (counterfactual-testing): the success may change what gets counted.
- **The unknown option of a different kind** (not a better version of ours, a different approach) lies outside the spread: the
  model then understates it. Ask "what would someone from another field do?" (orthogonal transfer).

## Fails when
- N, K or S cannot be estimated even roughly: then report baselines 1-2 only and say the unknown is unbounded.
- Outcomes are pass/fail or capped: the normal spread does not fit; count successes over trials instead.
- The result is a single noisy event: one good night of rest is a hypothesis, not a measured effect; repeat before scoring.

## Related skills
counterfactual-testing (change one cause), thought-experiment, tradeoff-analysis, priority (what to work on), work-appraisal,
performance-evaluation (prediction calibration), solutions-probe (search for the unknown option), critique
