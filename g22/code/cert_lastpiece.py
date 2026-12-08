#!/usr/bin/env python3
"""cert_lastpiece.py -- CERTIFIED: on [-1, 0],  max beta < 2 min beta,  beta(s) = 1 - tet(s) tet''(s) / tet'(s)^2.  2026-12-08.
Run:  ~/book/numerics/.venv/bin/python code/cert_lastpiece.py      (python-flint/Arb; about 4-5 min, mostly the CE enclosure)
Output: code/cert_lastpiece.out.   Consumed by g22.tex, Theorem `thm:min` (G has exactly one critical point on [2+sigma, 3+sigma)).

beta(s) is the elasticity v B'(v)/B(v) of B(v) = v slog'(v) at v = tet(s); s in [-1, 0] <=> v in [0, 1].
Input and evaluator: exactly those of papers/h15/code/cert_inflection.py (CE at interface H = 2, Cauchy on discs of radius
0.08, functional equation outside [-1/2, 1/2]); this script imports its jet().  beta = -Lc / tet'^2 with Lc = tet'' tet - tet'^2.
Conditional, as every CE consequence is, on the CE lemma (C0-SPEC 15, 18: machine-read) and the H = 2 transfer (19.4: unread).
"""
import os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(HERE)), "h15", "code"))
import cert_inflection as CI                      # chdirs to ~/book/numerics, sets ctx.prec = 128
from flint import arb
OUT = []


def say(s):
    print(s, flush=True); OUT.append(s)


def main():
    t0 = time.time()
    E, lb = CI.KT.enclosure()
    say(f"(0) CE: sup|tet - u0| <= E = {E.str(3, radius=False)} on R''; {time.time()-t0:.0f} s")
    n = 512
    lo = hi = None
    for a, b in [(-1, -0.5), (-0.5, 0)]:
        for sc, h in CI.cells(a, b, n):
            T, T1, T2, T3 = CI.jet(sc, h, E)
            assert T1 > 0 and T > 0 or sc - h < -0.99   # tet > 0 on (-1, 0]; the first cell touches tet(-1) = 0
            beta = -(T2 * T - T1 ** 2) / T1 ** 2
            lo = beta.lower() if lo is None or beta.lower() < lo else lo
            hi = beta.upper() if hi is None or beta.upper() > hi else hi
    lo, hi = arb(lo), arb(hi)
    say(f"(B) on [-1, 0] in {2*n} cells: {lo.str(6, radius=False)} <= beta <= {hi.str(6, radius=False)}")
    margin = 2 * lo - hi
    assert margin > 0, "max beta < 2 min beta NOT certified"
    say(f"CERTIFIED: max beta < 2 min beta on [-1, 0]; 2 min - max >= {margin.str(4, radius=False)}.  {time.time()-t0:.0f} s")
    open(os.path.join(HERE, "cert_lastpiece.out"), "w").write("\n".join(OUT) + "\n")


if __name__ == "__main__":
    main()
