#!/usr/bin/env python3
"""make_tet_table.py -- the input table of halfiterate_selection.py.   2026-09-26.

The original table (tet_table.npz) was written to a scratch directory and lost; this script
rebuilds it.  It extends kneser_halfiterate_shape.Tet by one Cauchy coefficient, so that the
third derivative, hence the Schwarzian S tet = F'''/F' - (3/2)(F''/F')^2, is available on the
base window.  Columns: t, F, F1, F2, S on t in [-0.65, 0.65].

The direct Cauchy evaluation is used on [-0.65, 0.5] only: above 0.5 the ring of radius 0.1
leaves the region where the representation is accurate (relative error 8e-5 at t = 0.62, O(1) at
0.65).  On (0.5, 0.65] the values come from those at t-1 by the exact recurrences
F(t+1) = exp F(t), with its derivatives, and S(t+1) = S(t) - F'(t)^2/2.  Self-check: on
[0.35, 0.5] both routes are available and are compared.  Floating point; nothing is certified.
"""
import os
import numpy as np
from kneser_halfiterate_shape import Tet, CHUNK, CIRC_R, CIRC_N

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tet_table.npz")


class Tet3(Tet):
    def __init__(self, **kw):
        super().__init__(**kw)
        th = 2j * np.pi * np.arange(CIRC_N) / CIRC_N
        self.dec = np.exp(-np.outer(np.arange(4), th))

    def base4(self, t):
        t = np.atleast_1d(np.asarray(t, dtype=float))
        Z = (self.s + t[:, None] + self.ring[None, :]).ravel()
        out = np.empty(Z.size, dtype=complex)
        for i in range(0, Z.size, CHUNK):
            out[i:i + CHUNK] = self.S.eval_at(self.h, Z[i:i + CHUNK])
        c = np.einsum('ij,kj->ik', out.reshape(-1, CIRC_N), self.dec) / CIRC_N
        return (c[:, 0].real, (c[:, 1] / CIRC_R).real,
                (2 * c[:, 2] / CIRC_R ** 2).real, (6 * c[:, 3] / CIRC_R ** 3).real)


def main():
    T = Tet3()
    t = np.round(np.linspace(-0.65, 0.65, 1301), 6)
    direct = t <= 0.5 + 1e-12
    F, F1, F2, S = (np.empty_like(t) for _ in range(4))
    Fd, F1d, F2d, F3d = T.base4(t[direct])
    F[direct], F1[direct], F2[direct] = Fd, F1d, F2d
    S[direct] = F3d / F1d - 1.5 * (F2d / F1d) ** 2
    # (0.5, 0.65]: the direct Cauchy evaluation degrades there (relative error 5e-9 at 0.60,
    # 8e-5 at 0.62, O(1) at 0.65), so push the values at t-1 up by the exact recurrences
    up = ~direct
    src = np.searchsorted(t, np.round(t[up] - 1.0, 6))
    assert np.allclose(t[src], t[up] - 1.0)
    e = np.exp(F[src])
    F[up], F1[up] = e, e * F1[src]
    F2[up] = e * (F1[src] ** 2 + F2[src])
    S[up] = S[src] - 0.5 * F1[src] ** 2
    # self-check on [0.35, 0.5], where both routes are available
    chk = (t >= 0.35 - 1e-12) & direct
    s2 = np.searchsorted(t, np.round(t[chk] - 1.0, 6))
    e2 = np.exp(F[s2])
    rel = lambda a, b: np.abs(a / b - 1).max()
    print("direct vs recurrence on [0.35, 0.5]:  F %.1e  F' %.1e  F'' %.1e  S %.1e (abs)" % (
        rel(F[chk], e2), rel(F1[chk], e2 * F1[s2]), rel(F2[chk], e2 * (F1[s2] ** 2 + F2[s2])),
        np.abs(S[chk] - (S[s2] - 0.5 * F1[s2] ** 2)).max()))
    print("tet(0) = %.12f, tet(-1/2) = %.12f, tet(1/2) = %.10f" % (
        np.interp(0, t, F), np.interp(-0.5, t, F), np.interp(0.5, t, F)))
    np.savez(OUT, t=t, F=F, F1=F1, F2=F2, S=S)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
