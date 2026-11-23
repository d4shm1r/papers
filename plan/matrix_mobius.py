r"""
matrix_mobius.py -- 2026-11-23.  The matrix method for the Moebius rotation f(x) = (x + t)/(1 - t x), t = tan(theta): exact Abel
function A = arctan(x)/theta, modes e^{2 pi i m A} = ((1 + i x)/(1 - i x))^{m pi/theta}.  Model for plan/MATRIX-SLOG.md.
Prediction from the exp case: kappa = pi/theta - 1; error = one mode with amplitude ~ N^{-kappa}; bound (B) with c = 0.
a_N(x) = sum_{k=1}^N s_k x^k,  [x^n](a_N(f(x)) - a_N(x)) = [n = 0],  n = 0..N-1.
Run: PYTHONPATH=$HOME/book/numerics/.venv/lib/python3.12/site-packages python3 matrix_mobius.py      (about 40 s)

RESULT (2026-11-23; Arb at 3N + 200 bits).  NUM.
  K = pi/theta = 5, 6, 7.5 (kappa = 4, 5, 6.5): mode-amplitude rate 4.007, 5.009, 6.53 (N = 240..320); one-mode residual
    1e-16 (the double-precision floor); max_k |s_k^(N)| = 1/theta = K/pi, attained at k = 1, so (B) holds with c = 0;
    |s_k^(N)/s_k| <= ~1.01 for odd k, the top ~10% of coefficients ~0, and the middle range oscillates (no scaling profile).
  Constants (cos-mode coefficient times N^{K-1}, read from s_2^(N) = -2K^2 alpha_N): C_5 = 0.2684, C_6 = 0.6165; a 1/N correction
    with period 8 in N at K = 5 (+-0.003 at N ~ 150).  No closed form found.
  Symbolic N <= 4 (Cayley variable): P_N has palindromic denominators of degree N(N-1); no closed form.
  Weighted singular values (rows rho^n, rho = tan(pi/4 - theta)): geometric spread (1e-27 .. 1e-22 at N = 40), so no spectral gap:
    operator-norm stability (Route 1) fails.
"""
import sys
import numpy as np
from flint import arb, arb_mat, arb_series, ctx


def matrix_mobius(theta_over_pi, N, prec=None):
    ctx.prec = prec or (3 * N + 200)
    ctx.cap = N
    th = arb.pi() * arb(theta_over_pi); t = th.tan()
    x = arb_series([0, 1])
    f = (x + t) / (1 - t * x)
    M = arb_mat(N, N); p = arb_series([1])
    for k in range(1, N + 1):
        p = p * f
        c = p.coeffs() + [arb(0)] * N
        for n in range(N):
            M[n, k - 1] = c[n] - (1 if k == n else 0)
    b = arb_mat(N, 1); b[0, 0] = 1
    s = M.solve(b)
    return np.array([0.0] + [float(s[k, 0].mid()) for k in range(N)])


def exact_coeffs(theta, N):
    s = np.zeros(N + 1)
    for j in range((N + 1) // 2):
        if 2 * j + 1 <= N: s[2 * j + 1] = (-1) ** j / (2 * j + 1) / theta
    return s


def run(K, Ns):
    theta = np.pi / K; kappa = K - 1
    xs = np.linspace(-0.6, 0.6, 121); A = np.arctan(xs) / theta
    B = np.column_stack([np.ones_like(A), np.cos(2 * np.pi * A), np.sin(2 * np.pi * A)])
    print(f'\nK = pi/theta = {K}   kappa = {kappa:.3f}   (radius of A at 0: 1;  t = {np.tan(theta):.4f})')
    prev = None
    for N in Ns:
        s = matrix_mobius(1.0 / K, N)
        ex = exact_coeffs(theta, N)
        e = np.polynomial.polynomial.polyval(xs, s) - A
        c, *_ = np.linalg.lstsq(B, e, rcond=None); res = np.abs(B @ c - e).max()
        amp = np.hypot(c[1], c[2]); ph = np.arctan2(c[2], c[1])
        k = np.arange(1, N + 1); Bk = np.abs(s[1:]).max()          # radius 1: weight 1^k
        top = np.abs(s[N // 2 + 1:]).max()
        rate = '' if prev is None else f'{-np.log(amp / prev[1]) / np.log(N / prev[0]):.3f}'
        print(f'  N={N:4d}  max|e| {np.abs(e).max():.3e}  mode amp {amp:.3e} phase {ph:+.3f}  resid {res:.1e}  rate {rate:>6}  '
              f'max|s_k| {Bk:.4f}  max_(k>N/2)|s_k| {top:.2e}  max|s_k - exact| {np.abs(s - ex).max():.2e}', flush=True)
        prev = (N, amp)


if __name__ == '__main__':
    Ks = [float(v) for v in sys.argv[1:]] or [5.0, 6.0, 7.5]
    for K in Ks:
        run(K, [40, 80, 120, 160, 240, 320])
