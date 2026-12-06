#!/usr/bin/env python3
"""AS3 for the K = 3 class (LEMMA-P-GATE §18), 2026-12-06: Im f(w_t) is unimodal along Gamma when h = arg f'(w_t) increases.
d/dt Im f(w_t) = |f'||d| sin(h + arg d); h increasing from 0 to y < pi  =>  sign changes at most once (+ then -), Im f(x*) = 0, Im f(q) = theta.
Check on the Theorem M segments (x* = Re q if Re q > 0, else Re q + sqrt3 theta when that is > 0) and on x* = 0.05|q| for all maps:
number of sign changes of d/dt Im f, and min over t in (0,1] of Im f(w_t)/t.
RESULT (2026-12-06): 8 values of s, 19 of c2 (152 maps), 234 (map, x*) pairs: at most one sign change of d/dt Im f in all;
  Im f(w_t) > 0 on (0,1] in all; min Im f/t = 0.998.
"""
import sys
import numpy as np
sys.path.insert(0, '/home/dashmir/papers/plan')
from k3_arc_check import Fam, q_continued

SQ3 = np.sqrt(3.0)
n = bad_sign = bad_pos = 0
worst = np.inf
for s in [1e-3, 1e-2, 0.05, 0.25, 0.5, 0.75, 0.9, 1.0]:
    C = np.logspace(-3, 6, 19)
    qs = q_continued(s, C)
    for c in C:
        fam, q = Fam(c, s), qs[float(c)]
        xl = [0.05 * abs(q)]
        if q.real > 0:
            xl.append(q.real)
        elif q.real + SQ3 * q.imag > 0:
            xl.append((q.real + SQ3 * q.imag) * (1 - 1e-9))
        for xs in xl:
            t = np.linspace(0, 1, 20001)
            d = q - xs
            W = xs + t * d
            der = (fam.fp(W) * d).imag
            im = fam.f(W).imag
            sg = np.sign(der[1:])
            changes = int(np.sum(sg[1:] != sg[:-1]))
            n += 1
            bad_sign += changes > 1
            m = np.min(im[1:] / t[1:])
            worst = min(worst, m)
            bad_pos += m <= 0
print(f'(map, x*) pairs: {n};  more than one sign change of d/dt Im f: {bad_sign};  Im f <= 0 somewhere: {bad_pos};  min Im f/t = {worst:.4g}')
