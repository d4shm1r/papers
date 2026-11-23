r"""
matrix_slog.py -- 2026-11-22.  The Walker-Robbins ("intuitive") matrix slog versus Kneser's slog: error structure and rate.
LEMMA/plan note: plan/MATRIX-SLOG.md.  Run with the book venv (python-flint):  ~/book/numerics/.venv/bin/python matrix_slog.py

a_N(x) = sum_{k=1}^N s_k x^k,  sum_{k=1}^N s_k (k^n/n! - [k = n]) = [n = 0],  n = 0..N-1   (a_N = slog_N + 1, a_N(0) = 0, a_N(1) = 1).
Reference: a = A - A(0) from the glued chart (glued_chart_bases.Glued, x* = |L|), accuracy ~1e-12.
Needs python-flint: PYTHONPATH=$HOME/book/numerics/.venv/lib/python3.12/site-packages python3 matrix_slog.py   (about 3 min)

RESULT (2026-11-22; Arb at 3N + 200 bits, every coefficient enclosed; N = 40..480).  NUM.
  Error structure: a_N - a = c0 + alpha cos(2 pi a) + beta sin(2 pi a) on [0, 1] with residual 4.5e-14 (the chart's noise) for
    every N >= 120; the m = 2 mode is at noise.  So a_N = a + Re(c_N (e^{2 pi i a} - 1)) + o.
  Law: |c_N| ~ N^{-3.4466} (prediction 1 - Re(2 pi i/L) = -3.4470); phase slope -1.0334 per log N (Im(2 pi i/L) = 1.0579);
    c_N / N^{1 - conj(beta)} -> C = -0.1368 + 0.0352i (beta = 2 pi i/L), steady to 1e-3 over N = 120..480.
  Bound (B): max_{k <= N} |s_k^(N)| |L|^k = 1.2590 (at k = 1) for N = 60..360; over k > N/2 it is 0.030, 0.014, 0.004, 0.002;
    the top coefficients are damped far below Kneser's.  max_k |s_k^(N) - s_k| |L|^k = 4.4e-2, 2.3e-2, 1.0e-2, 4.0e-3.
"""
import sys
import numpy as np
import flint
from flint import arb, arb_mat, ctx


def matrix_slog(N, prec=None):
    ctx.prec = prec or (3 * N + 200)
    M = arb_mat(N, N)
    fact = arb(1)
    for n in range(N):
        if n > 0: fact *= n
        for k in range(1, N + 1):
            M[n, k - 1] = arb(k) ** n / fact - (1 if k == n else 0)
    b = arb_mat(N, 1); b[0, 0] = 1
    s = M.solve(b)
    out = []
    for k in range(N):
        v = s[k, 0]
        assert v.rad() < abs(v.mid()) * 1e-20 + arb(10) ** -40, (N, k, v)
        out.append(float(v.mid()))
    return np.array([0.0] + out)       # index = power


def evaluate(s, x):
    x = np.asarray(x, float); return np.polynomial.polynomial.polyval(x, s)


def main():
    sys.path.insert(0, '/home/dashmir/papers/plan')
    from glued_chart_bases import Glued
    ch = Glued(np.e, 'seg', xs=1.3745570107, X=30.0)
    a0 = ch.A(0.0)
    a = lambda x: ch.A(x) - a0
    xs = np.linspace(0, 1, 81)
    ax = np.array([a(x) for x in xs])
    print('a(1) =', a(1.0))
    rows = []
    for N in [40, 60, 80, 120, 160, 240, 320, 400, 480]:
        s = matrix_slog(N)
        e = evaluate(s, xs) - ax
        # fit e = c0 + sum_{m=1,2} (alpha_m cos 2 pi m a + beta_m sin 2 pi m a)
        B = np.column_stack([np.ones_like(ax)] + [f(2 * np.pi * m * ax) for m in (1, 2) for f in (np.cos, np.sin)])
        c, *_ = np.linalg.lstsq(B, e, rcond=None)
        res = np.abs(B @ c - e).max()
        B1 = B[:, :3]; c1, *_ = np.linalg.lstsq(B1, e, rcond=None); res1 = np.abs(B1 @ c1 - e).max()
        amp1 = np.hypot(c[1], c[2]); amp2 = np.hypot(c[3], c[4]); ph1 = np.arctan2(c[2], c[1])
        rows.append((N, np.abs(e).max(), amp1, ph1, amp2, res1, res))
        print(f'N={N:4d}  max|e| {np.abs(e).max():.3e}   mode1 amp {amp1:.3e} phase {ph1:+.3f}   mode2 amp {amp2:.2e}   '
              f'resid after mode1 {res1:.1e}, after modes 1-2 {res:.1e}', flush=True)
    R = np.array([(r[0], r[2], r[3]) for r in rows])
    # fit amp1 ~ C N^{-gamma}, phase ~ phi0 + omega log N
    g = np.polyfit(np.log(R[:, 0]), np.log(R[:, 1]), 1)
    w = np.polyfit(np.log(R[:, 0]), np.unwrap(R[:, 2]), 1)
    L = complex(ch.L); beta = 2j * np.pi / L
    print(f'\nmode-1 amplitude ~ N^{g[0]:.4f};  phase slope {w[0]:+.4f} per log N')
    print(f'prediction: 1 - Re(2 pi i/L) = {1 - beta.real:.4f},  Im(2 pi i/L) = {beta.imag:.4f}')


if __name__ == '__main__':
    main()
