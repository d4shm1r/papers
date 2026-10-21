r"""
halfiterate_invariants.py -- differential and positional invariants of the canonical
half-iterate f, f(f(x)) = e^x.  2026-09-13.  Companion to construction.tex, Sections on
Abel coordinates and differential invariants.

Measures, on the Kneser solution from kneser_halfiterate_shape.Tet:
  * the log-derivative law    g(x) + g(f(x)) = x,           g = log f'
  * the Schwarzian law        Sf(f(x)) f'(x)^2 + Sf(x) = -1/2
  * the two sign bands the document proves equivalent to global statements:
        convexity on (a, inf)          <=>  f'' < f' on R
        Sf < 0 on R                    <=>  -1/2 < Sf < 0 on R
  * the position of f between id and exp:  R = (f - x)/(e^x - x),  f / sqrt(x e^x)

The Schwarzian needs tet''' only on the base interval; everywhere else it moves by the
exact recurrences  S_tet(t+1) = S_tet(t) - tet'(t)^2/2  and
Sf(x) = (S_tet(t+1/2) - S_tet(t)) / tet'(t)^2,  t = tet^{-1}(x).
NUMERICS ONLY: no enclosure, no error bound beyond the residuals printed.
"""
import numpy as np
import kneser_halfiterate_shape as K
from kneser_halfiterate_shape import Tet, CHUNK


class Tet3(Tet):
    """Tet with tet''' on the base interval and the Schwarzian carried by recurrence."""

    def __init__(self, **kw):
        super().__init__(**kw)
        th = 2j * np.pi * np.arange(K.CIRC_N) / K.CIRC_N
        self.dec4 = np.exp(-np.outer(np.arange(4), th))

    def schwarz_tet(self, t):
        t = np.atleast_1d(np.asarray(t, dtype=float))
        n = np.where(t > 0.5, np.ceil(t - 0.5), 0.0)
        n = np.where(t < -0.5, np.floor(t + 0.5), n)
        r = t - n
        Z = (self.s + r[:, None] + self.ring[None, :]).ravel()
        out = np.empty(Z.size, dtype=complex)
        for i in range(0, Z.size, CHUNK):
            out[i:i + CHUNK] = self.S.eval_at(self.h, Z[i:i + CHUNK])
        c = np.einsum('ij,kj->ik', out.reshape(-1, K.CIRC_N), self.dec4) / K.CIRC_N
        R = K.CIRC_R
        F1, F2, F3 = (c[:, 1] / R).real, (2 * c[:, 2] / R**2).real, (6 * c[:, 3] / R**3).real
        S = F3 / F1 - 1.5 * (F2 / F1) ** 2
        # walk r -> t with the exact Schwarzian recurrences (needs F, F1 along the way)
        F, F1w, _ = self._base(r)
        for _ in range(int(np.abs(n).max()) if len(n) else 0):
            up, dn = n > 0, n < 0
            if up.any():
                S[up] = S[up] - 0.5 * F1w[up] ** 2          # S(exp o F) = SF - F'^2/2
                e = np.exp(F[up]); F1w[up] = e * F1w[up]; F[up] = e; n[up] -= 1
            if dn.any():
                S[dn] = S[dn] + 0.5 * (F1w[dn] / F[dn]) ** 2  # S(log o F) = SF + F'^2/(2F^2)
                F1w[dn] = F1w[dn] / F[dn]; F[dn] = np.log(F[dn]); n[dn] += 1
        return S

    def half3(self, x):
        t = self.inv(x)
        F, F1, F2 = self(t)
        G, G1, G2 = self(t + 0.5)
        f1 = G1 / F1
        f2 = (G2 * F1 - G1 * F2) / F1 ** 3
        Sf = (self.schwarz_tet(t + 0.5) - self.schwarz_tet(t)) / F1 ** 2
        return G, f1, f2, Sf


def main():
    T = Tet3()
    a = np.log(T.half(np.array([0.0]))[0][0])
    x = np.concatenate([np.linspace(-14, -1, 53), np.linspace(-1, 3, 161)[1:],
                        np.linspace(3, 60, 115)[1:]])
    f, f1, f2, Sf = T.half3(x)
    ff, ff1, ff2, Sff = T.half3(f)
    g, gf = np.log(f1), np.log(ff1)

    print(f"a = {a:.13f}")
    print("residuals (max over grid):")
    print(f"  g + g o f - x          {np.abs(g + gf - x).max():.2e}")
    print(f"  Sf o f * f'^2 + Sf + 1/2  {np.abs(Sff * f1**2 + Sf + 0.5).max():.2e}")
    print(f"  g - g o exp - (x - f)  ", end="")
    ge = np.log(T.half(np.exp(x[x < 3.5]))[1])
    print(f"{np.abs(g[x < 3.5] - ge - (x[x < 3.5] - f[x < 3.5])).max():.2e}")

    print("\nconvexity band  0 < f'' < f' :")
    print(f"  min f''            {f2.min():.4e} at x = {x[f2.argmin()]:.2f}")
    print(f"  min (f' - f'')     {(f1 - f2).min():.4e} at x = {x[(f1 - f2).argmin()]:.2f}")
    print(f"  max f''/f'         {(f2 / f1).max():.6f} at x = {x[(f2 / f1).argmax()]:.2f}")

    print("\nSchwarzian band  -1/2 < Sf < 0 :")
    print(f"  min Sf  {Sf.min():+.6f} at x = {x[Sf.argmin()]:.2f}")
    print(f"  max Sf  {Sf.max():+.6f} at x = {x[Sf.argmax()]:.2f}")
    for xv in (-14, -8, -4, -2, -1, 0, a, 0.5, 1, 2, 5, 10, 30, 60):
        i = np.abs(x - xv).argmin()
        print(f"    x = {x[i]:7.3f}   Sf = {Sf[i]:+.8f}   f''/f' = {f2[i]/f1[i]:.6f}")

    print("\nposition between id and exp:")
    R = (f - x) / (np.exp(np.minimum(x, 700)) - x)
    for xv in (-14, -4, 0, 1, 3, 10, 30, 60):
        i = np.abs(x - xv).argmin()
        gm = np.sqrt(x[i] * np.exp(x[i])) if x[i] > 0 else np.nan
        print(f"    x = {x[i]:6.2f}   R = {R[i]:.6e}   f/sqrt(x e^x) = {f[i]/gm if x[i] > 0 else float('nan'):.4e}"
              f"   f/x = {f[i]/x[i] if x[i] > 0 else float('nan'):.4f}")


if __name__ == "__main__":
    main()
