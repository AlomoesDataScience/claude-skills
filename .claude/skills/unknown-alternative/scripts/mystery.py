"""mystery.py - how much better could the option we never tried be? (unknown-alternative skill)

Model: the options we could have picked are draws from one spread (normal, sd = S in the outcome's units). We tried or considered
N of them and kept the best. K more exist that we never saw. Expected best of n draws = mean + S * e(n) (order statistics).

Usage:
  python3 -I mystery.py N K [--sd S] [--gain G]
    N      options actually considered (the one we chose was the best of these)
    K      options plausibly out there that we never looked at
    --sd   spread of option outcomes in real units (default 1: answers in sd units)
    --gain the gain we measured from the chosen option over doing nothing (same units), for the effectiveness ratio
Prints: e(N), e(N+K), the expected extra gain from the unseen options, the chance at least one unseen option beats our pick
(K/(N+K) under the model), and with --gain the effectiveness = gain / (gain + expected extra).
Fails when: the options are not one population (a different kind of solution can be far outside the spread); outcomes are
lumpy or bounded (pass/fail); N and K are guesses (report them as such and try a range).
"""
import math, sys

def e_max(n, steps=4000, lo=-9.0, hi=9.0):
    """Expected maximum of n independent standard normals (Simpson's rule)."""
    if n <= 1: return 0.0
    h = (hi - lo) / steps; tot = 0.0
    for i in range(steps + 1):
        x = lo + i * h
        f = x * n * math.exp(-x * x / 2) / math.sqrt(2 * math.pi) * (0.5 * (1 + math.erf(x / math.sqrt(2)))) ** (n - 1)
        tot += f * (1 if i in (0, steps) else 4 if i % 2 else 2)
    return tot * h / 3

def main(a):
    if len(a) < 2: print(__doc__); return
    n, k = int(a[0]), int(a[1]); sd = float(a[a.index("--sd") + 1]) if "--sd" in a else 1.0
    g = float(a[a.index("--gain") + 1]) if "--gain" in a else None
    en, enk = e_max(n), e_max(n + k); extra = (enk - en) * sd
    print(f"e({n}) = {en:.3f} sd, e({n + k}) = {enk:.3f} sd")
    print(f"expected extra from {k} unseen option(s): {extra:.3f} (units of --sd), chance one beats our pick: {k / (n + k):.0%}")
    if g is not None: print(f"effectiveness vs the best we would expect to find: {g / (g + extra):.0%} (gain {g} vs gain + extra {g + extra:.3f})")

if __name__ == "__main__":
    main(sys.argv[1:])
