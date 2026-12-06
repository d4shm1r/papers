#!/usr/bin/env python3
"""Lemma L (LEMMA-P-GATE §19), 2026-12-06: |q| >= (3/8) c2 |e^q|^2 for the K <= 3 class, and the c2 at which Re q crosses 0 and -sqrt3 theta.
RESULT (2026-12-06): min ratio 2.672 over 1448 maps (s in [1e-4, 1], c2 in [1e-3, 1e6]); Re q crosses 0 at c2 = 0.447 for every s;
Re q crosses -sqrt3 theta at c2 = 31.6 (s = 1) ... 282 (s = 1e-4)."""
import sys
import numpy as np
sys.path.insert(0, '/home/dashmir/papers/plan')
from k3_arc_check import q_continued
worst = np.inf
cross0, crossM = [], []
for s in [1e-4, 1e-3, 1e-2, 0.05, 0.25, 0.5, 0.75, 1.0]:
    C = np.logspace(-3, 6, 181)
    qs = q_continued(s, C)
    prev = None
    for c in C:
        q = qs[float(c)]
        r = abs(np.exp(q))
        worst = min(worst, abs(q) / (0.375 * c * r * r))
        if prev is not None:
            if prev[1].real > 0 >= q.real:
                cross0.append((s, c))
            if prev[1].real + np.sqrt(3) * prev[1].imag > 0 >= q.real + np.sqrt(3) * q.imag:
                crossM.append((s, c))
        prev = (c, q)
print(f'min |q| / ((3/8) c2 |e^q|^2) over 8 x 181 maps: {worst:.4f}  (Lemma L says >= 1)')
print('Re q crosses 0 at c2 ~', [f'{c:.3g}' for s, c in cross0], ' (Lemma L bound: < 7.9)')
print('Re q crosses -sqrt3 theta at c2 ~', [f'{c:.3g}' for s, c in crossM], ' (Lemma L bound: < 2640)')
