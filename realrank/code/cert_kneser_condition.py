#!/usr/bin/env python3
"""cert_kneser_condition.py -- CERTIFIED: Kneser's tetration of base e satisfies tet'(t) > 1 on [0, 1], hence
tet(t) > 1 + t on (0, 1] (condition (K_e) of realrank.tex, Level 2).  2026-12-09.
Run:  ~/book/numerics/.venv/bin/python code/cert_kneser_condition.py      (python-flint/Arb; about 4 min)
Output: code/cert_kneser_condition.out.

Evaluator: exactly that of ~/papers/h15/code/cert_inflection.py (CE at interface H = 2, C0-SPEC sections 19-20;
Cauchy on discs of radius 0.08 about [-1/2, 1/2]; functional equation tet(s) = exp tet(s - 1) on [1/2, 1]).
Conditional, as every CE consequence is, on the CE lemma (C0-SPEC 15, 18: machine-read) and the H = 2 transfer (19.4: unread).
"""
import os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.expanduser("~/papers/h15/code"))
import cert_inflection as CI                      # chdirs to ~/book/numerics, ctx.prec = 128
from flint import arb

OUT = []
def say(s):
    print(s, flush=True); OUT.append(s)

t0 = time.time()
E, lb = CI.KT.enclosure()
say(f"(0) CE: sup|tet - u0| <= E = {E.str(3, radius=False)}; {time.time() - t0:.0f} s")
worst1, worst2 = None, None
for a, b in [(0, 0.5), (0.5, 1)]:
    for sc, h in CI.cells(a, b, 128):
        T, T1, T2, T3 = CI.jet(sc, h, E)
        assert T1 > 1, f"tet' > 1 not certified on cell {sc}"
        assert T2 > 0, f"tet'' > 0 not certified on cell {sc}"
        worst1 = T1.lower() if worst1 is None or T1.lower() < worst1 else worst1
        worst2 = T2.lower() if worst2 is None or T2.lower() < worst2 else worst2
T, T1, T2, T3 = CI.jet(arb(0), arb(0), E)
say(f"(K1) tet'(0) in {T1.str(12)};  tet(0) in {T.str(12)}")
say(f"(K2) tet' >= {float(arb(worst1)):.6f} > 1 and tet'' >= {float(arb(worst2)):.6f} > 0 on [0, 1] (256 cells)")
say(f"CERTIFIED: tet(t) - 1 - t is strictly increasing on [0, 1] and vanishes at 0, so tet(t) > 1 + t on (0, 1].  {time.time() - t0:.0f} s")
open(os.path.join(HERE, "cert_kneser_condition.out"), "w").write("\n".join(OUT) + "\n")
