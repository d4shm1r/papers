r"""
kneser_series.py -- 2026-11-22.  Explicit convergent representations of Kneser's Abel function, tet and half-exponential at b = e,
computed from the glued fundamental-arc chart (glued_chart_bases.Glued; no TK, Cauchy-scheme or Lean-window data).  LEMMA-P-GATE §13.

(1) tet on a circle |w| = R < 2 by inverting the glued chart at complex points: W = w + A(1); find k with W - k in F0 = alpha(C),
    solve alpha(tau) = W - k by Newton in the strip coordinate, z = tau^{-1}, tet(w) = exp^k(z) (log^{|k|} if k < 0); lower half by
    conjugation.  FFT gives the Taylor coefficients t_n of tet at 0 (radius 2: tet is singular at -2) and at -1 (radius 1).
(2) slog at 0 by series reversion of tet at -1 (radius |L|: slog is branched at L, Lbar).
(3) phi = tet(slog + 1/2), its Taylor series at 0 (radius |L|) from (1)-(2) on a circle |x| = r < |L|.
(4) The Walker-Robbins matrix slog: s(x) = -1 + sum_{k=1}^N s_k x^k with sum_k s_k (k^n/n! - [k = n]) = [n = 0], n = 0..N-1.

RESULT (2026-11-22, double precision; glued chart x* = |L|, glue 1.1e-11; ~20 s; tables in kneser_series.npz).  NUM, not certified.
  tet(0) = 1, tet(-1) = 0, tet(1/2) = 1.646354233751168 (LEDGER 33b 1.64635423375119), tet(i) = 0.78569638858 + 0.91630262108i.
  tet at 0: t_1 = 1.091767351258309 (= tet'(0), book 1.0917673513), t_2 = 0.2714832129016919, t_3 = 0.2124532481762533; t_n 2^n -> 1/n
    with sign (-1)^{n+1}: the log(w + 2) singularity.  tet - log(w + 2) has effective radius 2.64 -> 2.79 (n = 20..50), limit 3.
  slog at 0 by reversion: s_1 = 0.9159460564995, s_2 = 0.2493545986722, s_3 = -0.1104647597964 (radius |L|).
  phi at 0: phi_0 = 0.4985632879411 (= TK), phi_1 = 0.8763361322248, phi_2 = 0.2475521873109, phi_3 = 0.0245718116969, ...
    30 terms reproduce the chart on [0, 1] to 1.5e-12 (10: 1.7e-6, 20: 4.3e-10).  Radius |L|; singular term chi^{1 + 2 pi i/L}
    (exponent 5.447 + 1.058i: phi is C^5, not C^6, at L).
  Walker-Robbins matrix slog vs chart, max diff at x in {-0.5, 0.3, 0.5, 0.8}: N = 30: 2.3e-6, 60: 1.6e-7, 120: 9.6e-9, 180: 3.5e-9,
    240: 1.5e-9, 300: 7.6e-10 (about N^{-3}).  Consistent with convergence to Kneser's slog; not proved; literature not checked.
"""
import sys
import numpy as np
import mpmath as mp
from matplotlib.path import Path
from glued_chart_bases import Glued


class Inverse:
    def __init__(self, ch):
        self.ch = ch
        s = np.linspace(0, ch.X + 2, 3000)
        tl, tr = ch.edges(s)
        ok = (tl.real > -ch.X + 3) & (tr.real > -ch.X + 3)
        tl, tr = tl[ok], tr[ok]
        seg = ch.tau(np.linspace(ch.gx, ch.xs, 400) + 0j)
        poly = np.concatenate([seg, tr, tl[::-1]])
        self.path = Path(np.c_[poly.real, poly.imag])
        # lookup grid of (tau, alpha) inside the tau-image of C (upper)
        R, I = np.meshgrid(np.linspace(poly.real.min(), poly.real.max(), 700), np.linspace(poly.imag.min(), poly.imag.max(), 260))
        T = (R + 1j * I).ravel(); T = T[self.path.contains_points(np.c_[T.real, T.imag])]
        self.T = T; self.Aval = ch.alpha(T)

    def dalpha(self, t):
        ch = self.ch; t = np.atleast_1d(np.asarray(t, complex)); s, ds = ch.s(t), ch.ds(t)
        dg = ((1 - s) / ch.ell - s / np.conj(ch.ell)) + t * (-ds / ch.ell - ds / np.conj(ch.ell))
        return dg + ch.dbasis(t) @ ch.coef

    def solve(self, W):
        """z in C ∪ window with alpha(tau(z)) = W, or None."""
        i = np.argmin(np.abs(self.Aval - W)); t = self.T[i]
        if abs(self.Aval[i] - W) > 0.2: return None
        for _ in range(40):
            r = self.ch.alpha(t)[0] - W; t = t - r / self.dalpha(t)[0]
            if abs(r) < 1e-14: break
        if abs(self.ch.alpha(t)[0] - W) > 1e-11: return None
        if not self.path.contains_point((t.real, t.imag), radius=-1e-9) and abs(t.real) > 1e-7: return None
        L, Lb = self.ch.L, self.ch.Lb; e = np.exp(t)
        return (L + Lb * e) / (1 + e)

    def Ainv(self, W):
        if W.imag < 0: return np.conj(self.Ainv(np.conj(W)))
        if abs(W.imag) < 1e-13: return self.ch.Ainv(W.real) + 0j
        a0 = self.ch.A_win(self.ch.gx).real
        k0 = int(np.floor(W.real - a0))
        for k in [k0, k0 - 1, k0 + 1, k0 - 2, k0 + 2]:
            z = self.solve(W - k)
            if z is not None:
                for _ in range(k): z = np.exp(z)
                for _ in range(-k): z = np.log(z)
                return z
        raise RuntimeError(f'no frame for W = {W}')


def taylor(fun, c, R, M=512):
    th = 2 * np.pi * np.arange(M) / M
    v = np.array([fun(c + R * np.exp(1j * t)) for t in th])
    a = np.fft.fft(v) / M
    return a / R ** np.arange(M)


def reversion(tc, N):
    """Coefficients b of the inverse series x(u), u = sum_{n>=1} tc[n] x^n, by mpmath Lagrange-style recursion."""
    mp.mp.dps = 50
    a = [mp.mpf(0)] + [mp.mpf(float(tc[n].real)) for n in range(1, N + 1)]
    # compose iteratively: find b with a(b(u)) = u
    b = [mp.mpf(0), 1 / a[1]] + [mp.mpf(0)] * (N - 1)
    def compose(a, b):
        # powers of b truncated
        res = [mp.mpf(0)] * (N + 1); p = [mp.mpf(1)] + [mp.mpf(0)] * N
        for n in range(1, N + 1):
            q = [mp.mpf(0)] * (N + 1)
            for i in range(N + 1):
                if p[i] == 0: continue
                for j in range(1, N + 1 - i): q[i + j] += p[i] * b[j]
            p = q
            for i in range(N + 1): res[i] += a[n] * p[i]
        return res
    for m in range(2, N + 1):
        c = compose(a, b); b[m] -= c[m] / a[1]
    return b


def robbins(N, dps):
    mp.mp.dps = dps
    M = mp.matrix(N, N); rhs = mp.matrix(N, 1); rhs[0] = 1
    for n in range(N):
        for k in range(1, N + 1):
            M[n, k - 1] = mp.mpf(k) ** n / mp.factorial(n) - (1 if k == n else 0)
    s = mp.lu_solve(M, rhs)
    return [mp.mpf(-1)] + [s[k] for k in range(N)]       # s[0] = slog(0) = -1


def main():
    ch = Glued(np.e, 'seg', xs=1.3745570107, X=30.0)       # x* = |L|: window [Re L, |L|)
    print(f'glued chart: glue {ch.glue_resid:.1e}')
    inv = Inverse(ch)
    c1 = ch.A(1.0)
    tet = lambda w: inv.Ainv(w + c1)
    print('tet(0) =', tet(0j), ' tet(-1) =', tet(-1 + 0j), ' tet(0.5) =', tet(0.5 + 0j), ' tet(i) =', tet(1j))
    # (1) tet at 0, R = 1.8 and 1.5; at -1, R = 0.9
    t0a = taylor(tet, 0.0, 1.8); t0b = taylor(tet, 0.0, 1.5)
    tm1a = taylor(tet, -1.0, 0.9); tm1b = taylor(tet, -1.0, 0.75)
    print('\ntet at 0: n, t_n (R=1.8), |diff R=1.5|, |t_n| 2^n')
    for n in [0, 1, 2, 3, 4, 5, 10, 20, 40, 60, 80, 100, 120]:
        print(f'  {n:3d} {t0a[n].real:+.15e}  {abs(t0a[n] - t0b[n]):.1e}  {abs(t0a[n]) * 2 ** n:.3e}   Im {abs(t0a[n].imag):.0e}')
    print('tet at -1: n, u_n, |diff|, |u_n|')
    for n in [1, 2, 3, 5, 10, 20, 40, 60]:
        print(f'  {n:3d} {tm1a[n].real:+.15e}  {abs(tm1a[n] - tm1b[n]):.1e}')
    # (2) slog at 0 by reversion of tet(-1 + v) = sum u_n v^n  ->  slog(x) = -1 + v(x)
    N = 40
    sl = reversion(tm1a, N)
    print('\nslog at 0 (reversion of tet at -1): n, s_n, |s_n| |L|^n')
    for n in [1, 2, 3, 4, 5, 10, 20, 30, 40]:
        print(f'  {n:3d} {float(sl[n]):+.15e}  {abs(float(sl[n])) * abs(ch.L) ** n:.3e}')
    S = lambda x: -1 + sum(float(sl[n]) * x ** n for n in range(1, N + 1))
    for x in [0.0, 0.3, 0.6, 0.9]:
        print(f'  slog({x}) series {S(x):+.13f}   chart {ch.A(x) - c1:+.13f}')
    # (3) phi Taylor at 0 from tet(slog + 1/2) on |x| = r
    T0 = lambda w: sum(t0a[n] * w ** n for n in range(0, 140))
    def phi_c(x):
        return T0(-1 + sum(complex(sl[n]) * x ** n for n in range(1, N + 1)) + 0.5)
    ph = taylor(phi_c, 0.0, 0.8, M=256); ph2 = taylor(phi_c, 0.0, 0.6, M=256)
    print('\nphi at 0: n, phi_n, |diff r=0.6|, |phi_n| |L|^n')
    for n in [0, 1, 2, 3, 4, 5, 6, 8, 10, 15, 20, 25, 30]:
        print(f'  {n:3d} {ph[n].real:+.15e}  {abs(ph[n] - ph2[n]):.1e}  {abs(ph[n]) * abs(ch.L) ** n:.3e}')
    P = lambda x: sum(ph[n].real * x ** n for n in range(0, 40))
    for x in [0.0, 0.25, 0.5, 1.0]:
        print(f'  phi({x}): series {P(x):.13f}  chart {ch.phi(x):.13f}   phi(phi(x)) - e^x = {ch.phi(ch.phi(x)) - np.exp(x):.1e}')
    np.savez('kneser_series.npz', t0=t0a, tm1=tm1a, slog=np.array([float(v) for v in sl]), phi=ph)
    # (4) Walker-Robbins matrix slog
    print('\nWalker-Robbins matrix slog vs glued-chart slog:')
    for Nr, dps in [(20, 80), (40, 120), (80, 200), (120, 280)]:
        r = robbins(Nr, dps)
        d = [abs(float(r[n]) - float(sl[n])) for n in range(1, 11)]
        val = lambda x: float(sum(r[n] * mp.mpf(x) ** n for n in range(len(r))))
        print(f'  N={Nr:3d}: max|s_n - s_n(glued)|, n<=10: {max(d):.1e}   slog(0.5): {val(0.5):+.13f} vs {S(0.5):+.13f}  '
              f'diff {abs(val(0.5) - S(0.5)):.1e}')


if __name__ == '__main__':
    main()
