---
name: engine4x-numbers
description: "Project standard for numbers in the 4X engine and our games: integers and fixed point, no floats in sim code, scales, widening, truncation, IntMath roots and division, converting old double code. Use when writing or changing sim code."
keywords: "no floats, fixed point, float, double, int, Int128, BigNat, big int, IntMath, ISqrt, square root, division, truncation, floor, scale, overflow, determinism, FX-1, FX-2, FX-3, FX-4, fx conversion, hash re-baseline"
---

# Engine numbers - integers and fixed point, the project standard

**Origin (rule).** the user 2026-12-05: "I absolutely personally detest floats, and would rather everything be run by using ints or fixed
points with a decimal point dropped where needed unless we explicitly need floats." 2026-12-06, answering block FX: "FX3 I have no idea,
but we have big int now and such. Use that. FX-4 I forget what is most efficient, use that. FX-2 convert now, yes. FX-1 Yes. Set this as a
skill/memory/thing you automatically load as project standard". Background and every measurement: `plans/fixed-point.md`.

## The rules (every piece of sim code, every worker)
1. **No float or double in simulation state or simulation arithmetic.** Integers or fixed point (an integer with a stated scale). A
   float only where explicitly needed, with the reason in a comment next to it. Drawing and UI are that case (pixels are not the sim).
2. **New code is fixed point from day one** (FX-1). Old double code is being converted now, system by system (FX-2; section 4).
3. **Scales per quantity** (FX-3 start): metres x 1000 (mm), seconds x 1000 (ms), probabilities x 65,536 (2^16), money in the smallest
   coin, angles in a fixed unit (state it). Write the scale in the field's name or doc comment (`long PosMm`, `int PHit16`).
4. **Overflow: widen, don't hope** (FX-3: "we have big int now and such. Use that."). A product that can pass 2^63 (squared distances
   over ~3,000 km in mm, a * scale / b) is done in `Int128`, or in our BigNat (IntMath, binary 64-bit limbs) when even that can overflow.
   Division by a fixed-point value widens the dividend first: (a * scale) / b. State the overflow rule per operation (throw, saturate,
   widen).
5. **Rounding: truncation toward zero** is the default, the same everywhere. Where negatives matter (coordinates left of the origin,
   times before zero) use floor explicitly and say why; "round the meeting minute earlier" is floor.
6. **Roots and division: the most efficient exact method** (FX-4: "use that"). From opt1/opt2 (IntMath, measured on this machine):
   - square root: `IntMath.ISqrt` (table seed, multiply-only Newton, exact +-1 fix): no float, as fast as the float route;
   - divide by a constant: write the literal (the JIT uses a reciprocal); a divisor reused many times: the prepared divisor (Div.cs,
     7x); a new divisor each time: plain hardware division; ratio compares: cross-multiply widened (a/b < c/d as a*d < c*b), no division;
   - batches: the AVX2 versions, always with the scalar fallback giving identical bits.
7. **Random numbers stay integer**: no `NextDouble() < p`; compare an integer roll with a scaled probability.
8. **Determinism**: same bits on every machine and thread count. Every SIMD or fast path has a scalar fallback with identical results;
   battles run single-threaded with the same hash. Label speed numbers with the machine.

## Converting old code (FX-2: "convert now, yes")
- Survey first (read-only): every double by file and kind (position, time, probability, rate, money, physics, drawing).
- One system at a time (positions, then times, then probabilities...), never overlapping a feature merge in the same files.
- A conversion changes the guard hashes. Prove it before re-baselining: the old and new runs over >= 30 seeds give the same outcomes
  within a stated tolerance (counts, losses, times), plus the system's own checks; then record the new hashes in merge-profile.json
  with the reason and the date.
- Old lines stay as comments ("... as it was (fx, date)"); never delete code.

## Fails when
- A scale is too coarse for the quantity (mm for an aircraft's per-step drift is fine; per-mille probabilities lose rare events): pick
  the scale from the smallest change that matters and say so.
- A long sum (money, fatigue) accumulates truncation error with no stated rule: carry the remainder or use a finer scale.

## Related skills
engine4x-dev (build, bench, commit), engine4x-tactical (the sim's step and toggles), micro-tests, solve-once, logic-check (units and
scales), license-check (IntMath is ours, MIT: Projects/Optimizations/review-2026-12-05/publish).
