#!/usr/bin/env python3
"""cert_inflection.py -- CERTIFIED: Kneser's tet has exactly one inflection point on (-2, oo).  2026-12-08.
Run:  ~/book/numerics/.venv/bin/python code/cert_inflection.py      (python-flint/Arb; about 3 min)
Output: code/cert_inflection.out.   Consumed by h15.tex, Lemma `lem:inflection` (H_n(2,2) = 4 only at n = 1, 2).

Input: CE at interface H = 2 (~/book/numerics, C0-SPEC.md sections 19-20), through c0_kappa_taylor.enclosure():
    |tet - u0| <= E on R'' = [-0.58, 0.58] x [-2.3, 2.3]    (u0 the explicit rational approximant of c0_u0.json).
Cauchy on discs of radius RC = 0.08 about real s in [-1/2, 1/2]:  |(tet - u0)^(j)(s)| <= j! E / RC^j,  j <= 3.
Elsewhere by the functional equation: tet(s) = log tet(s+1) on [-3/2, -1/2], tet(s) = exp tet(s-1) on [1/2, 3/2],
with derivatives by the chain rule in interval arithmetic.

Claims certified:
 (C1) on [-1, 1], cut into cells, every cell has tet'' < 0, or tet'' > 0, or tet''' > 0, in the pattern
      [tet''<0 cells] [tet'''>0 cells] [tet''>0 cells], and the cells covering [0, 1] have tet'' > 0;
 (C2) Lc(w) = tet''(w) tet(w) - tet'(w)^2 < 0 on [-1, 0].
Then (proof in h15.tex): tet'' < 0 on (-2, c), tet''(c) = 0, tet'' > 0 on (c, oo), for one c in [-1, 1]:
   (-2, -1]: tet''(s) = Lc(s+1)/tet(s+1)^2 < 0 by (C2);   [1, oo): tet''(s+1) = e^{tet s}(tet''(s) + tet'(s)^2) > 0 from [0, 1].
Conditional, as every CE consequence is, on the status of the CE lemma (C0-SPEC sections 15, 18: machine-read) and of the
H = 2 transfer (section 19.4: unread).
"""
import os, sys, time, math
HERE = os.path.dirname(os.path.abspath(__file__))
NUM = os.path.expanduser("~/book/numerics")
sys.path.insert(0, NUM)
os.chdir(NUM)
from flint import arb, acb, ctx
import c0_kappa_taylor as KT

ctx.prec = 128
RC = arb(8) / 100
OUT = []


def say(s):
    print(s, flush=True); OUT.append(s)


def core_jet(sc, h, E):
    """real enclosures of tet^(j), j = 0..3, on [sc - h, sc + h] inside [-1/2, 1/2]."""
    assert sc - h >= -0.5 and sc + h <= 0.5
    U = KT.u0_ball(acb(sc), h, 3)
    err = [E, E / RC, 2 * E / RC ** 2, 6 * E / RC ** 3]
    return [arb(b.real.mid(), b.real.rad() + e.upper()) for b, e in zip(U, err)]


def jet(sc, h, E):
    if sc - h >= -0.5 and sc + h <= 0.5:
        return core_jet(sc, h, E)
    if sc + h <= -0.5:                                   # tet = log U, U = tet(. + 1)
        U, U1, U2, U3 = jet(sc + 1, h, E)
        assert U > 0
        p = U1 / U
        return [U.log(), p, U2 / U - p ** 2, U3 / U - 3 * U1 * U2 / U ** 2 + 2 * p ** 3]
    if sc - h >= 0.5:                                    # tet = exp u, u = tet(. - 1)
        u, u1, u2, u3 = jet(sc - 1, h, E)
        F = u.exp()
        return [F, u1 * F, (u2 + u1 ** 2) * F, (u3 + 3 * u1 * u2 + u1 ** 3) * F]
    raise AssertionError(f"cell crosses +-1/2: {sc}")


def cells(a, b, n):
    """n cells of [a, b] (a, b, the junctions -1/2, 1/2 must be cell edges)."""
    h = (arb(b) - arb(a)) / (2 * n)
    return [(arb(a) + h * (2 * i + 1), h) for i in range(n)]


def main():
    t0 = time.time()
    E, lb = KT.enclosure()
    say(f"(0) CE: sup|tet - u0| <= E = {E.str(3, radius=False)} on R'' (left branch Re tet(w+1) >= {float(lb):.3f}); {time.time()-t0:.0f} s")
    # (C1) on [-1, 1]: 4 x 128 cells, edges at -1, -1/2, 0, 1/2, 1
    cl = []
    for a, b in [(-1, -0.5), (-0.5, 0), (0, 0.5), (0.5, 1)]:
        cl += cells(a, b, 128)
    tags = []
    for sc, h in cl:
        T, T1, T2, T3 = jet(sc, h, E)
        assert T1 > 0
        tags.append("-" if T2 < 0 else ("+" if T2 > 0 else ("^" if T3 > 0 else "?")))
    s = "".join(tags)
    assert "?" not in s, f"undecided cell at index {s.index('?')}"
    k1 = s.index("^") if "^" in s else s.index("+")
    k2 = s.rindex("^") if "^" in s else k1 - 1
    assert set(s[:k1]) <= {"-"} and set(s[k1:k2 + 1]) <= {"^"} and set(s[k2 + 1:]) <= {"+"}, "pattern fails"
    assert s[:k1] and s[k2 + 1:], "no sign change"
    lo, hi = cl[k1][0] - cl[k1][1], cl[k2][0] + cl[k2][1]
    assert hi <= 0, "cells over [0, 1] not all tet'' > 0"
    say(f"(C1) [-1, 1] in {len(cl)} cells: {k1} cells tet''<0, {k2 - k1 + 1} cells tet'''>0 on [{lo.str(4, radius=False)}, "
        f"{hi.str(4, radius=False)}], {len(cl) - k2 - 1} cells tet''>0 (all of [0, 1] among them)")
    # locate the zero for the record (not part of the proof)
    say(f"     the inflection point c lies in [{lo.str(4, radius=False)}, {hi.str(4, radius=False)}]")
    # (C2) Lc < 0 on [-1, 0]
    worst = None
    for a, b in [(-1, -0.5), (-0.5, 0)]:
        for sc, h in cells(a, b, 128):
            T, T1, T2, T3 = jet(sc, h, E)
            Lc = T2 * T - T1 ** 2
            assert Lc < 0, f"Lc not < 0 at {sc}"
            worst = Lc.upper() if worst is None or Lc.upper() > worst else worst
    say(f"(C2) tet'' tet - tet'^2 <= {float(arb(worst)):.4f} < 0 on [-1, 0] (256 cells)")
    say(f"CERTIFIED: tet'' < 0 on (-2, c), > 0 on (c, oo), c in [{lo.str(4, radius=False)}, {hi.str(4, radius=False)}].  {time.time()-t0:.0f} s")
    open(os.path.join(HERE, "cert_inflection.out"), "w").write("\n".join(OUT) + "\n")


if __name__ == "__main__":
    main()
