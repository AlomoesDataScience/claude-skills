---
name: sanity-check
description: "Quick sanity check of any result, number, claim or plan: magnitude, units, bounds, conservation, a known reference, the opposite case, and whether it matches what we saw. Use before reporting a result or trusting a tool's output."
keywords: "sanity check, sanity, smell test, does this make sense, plausible, order of magnitude, back of envelope, units, bounds, too good to be true, reference value, cross check, double check, verify result, before reporting, result looks odd, fermi estimate, check the output, gut check"
---

# Sanity check - would this survive a skeptic's first glance?

**Origin (the user 2026-12-07):** "Sanity check skill too." He checks work by habit ("I have strong sanity checking habits", 2026-12-07);
this makes it mine too, before he has to. logic-check is the deep, line-by-line version for code and papers; this is the 1-minute pass
on any result.

## The method (stop at the first failure and look closer)
1. **Magnitude:** a back-of-envelope estimate first, then compare. Off by 10x or more = something is wrong (units, a loop counted
   twice, the wrong file). Example: 63k lines compiling in 82 s was 10x too slow -> the trim analyzer (2026-12-07).
2. **Units and signs:** metres vs km, seconds vs ms, MB vs KB (`/usr/bin/time %M` is KB), gains vs losses, per-turn vs per-day.
3. **Bounds:** probabilities in 0-1, counts not negative, a part not bigger than its whole, nothing faster than its physical limit.
4. **Conservation:** what goes in comes out (men, money, supply, tokens); both sides of every transfer.
5. **A known reference:** a historical figure, the previous run, the same measure yesterday, the manual's number. No reference ->
   say the result is unchecked.
6. **The opposite case:** if the cause is removed, does the result go away? If the result is "no change", was the change applied
   at all (the build used the new file; the toggle was on)?
7. **Matches what we saw:** the screen, the log, the user's report. A number that contradicts the screen loses (order of truth).
8. **Too good to be true:** a 10x speed-up or a zero-failure run gets one more check before it is reported (measure twice, from a
   clean state).
Report: the result, which checks it passed, and any it could not get (no reference).

## Fails when
- Two errors cancel (wrong unit and wrong count) and the magnitude looks right: the reference check (5) catches it only if one exists.
- The reference itself is wrong (a bad manual figure): order of truth, critique the source.

## Related skills
logic-check (the deep line-by-line check), counterfactual-testing (the opposite case at scale), performance-evaluation (bands and
references), solve-once (hypotheses before runs), skill-sanity (the same idea for a skill), pure-math-model, critique
