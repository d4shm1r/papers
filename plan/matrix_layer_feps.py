r"""
matrix_layer_feps.py -- 2026-11-24.  Universality of the layer law (MATRIX-SLOG.md "The layer law") for f_eps = e^x + eps e^{2x}.
Fixed point q, multiplier f'(q) = e^ell, beta = 2 pi i / ell.  Predictions, transcribed from exp (where q = L = ell):
  xi_N = N^{1/beta - 1};  a_N(q) = (1/(2 pi i) - 1/ell) log N + O(1);
  switch S_N(eta) = (Delta a_N)(q - q eta xi_N) -> S(eta);  profile h_N(k) = -ell k P_k, s_k = 2 Re(P_k q^{-k}), against tau = k |xi_N|.
Question: are S and h the same functions as for exp (possibly after eta -> c eta), i.e. is the inner problem local?
Run: PYTHONPATH=$HOME/book/numerics/.venv/lib/python3.12/site-packages python3 matrix_layer_feps.py [eps ...]   (~40 min)

RESULT (2026-11-24, NUM, N = 100, 200, 400; coefficients cached in ~/.cache/matrix_feps_<eps>_N<N>.pkl).
  Slope of a_N(q) in log N (200 -> 400) vs the prediction 1/(2 pi i) - 1/ell:
    eps = .05: -.1457+.5071i vs -.1452+.5099i;   .1: -.1344+.4751i vs -.1338+.4777i;   .2: -.1279+.4296i vs -.1261+.4307i.
  So the layer law (scale xi_N = N^{1/beta-1}) is universal.
  Profile h(tau) at N = 400 (exp at N = 400 / 600 for comparison):
               tau = 1        1.25        1.5          1.75         2
    exp      .848-.042i      --        .345-.277i       --       -.100+.015i      (N = 600: .843-.028i, .642-.122i, .341-.234i, .025-.207i, -.077)
    eps .05  .835-.063i  .645-.176i   .345-.300i   .007-.267i   -.126-.012i
    eps .1   .826-.071i  .630-.188i   .339-.303i   .007-.267i   -.129-.029i
    eps .2   .794-.077i  .584-.190i   .311-.281i   .026-.246i   -.109-.060i
  So in tau = k|xi_N|, the profile is (nearly) the SAME function for all four maps (kappa from 2.71 to 3.45): the edge midpoint is
    ~1.37 and the zero crossing ~1.75 in every case.  The differences (<= .05) are of the size of the finite-N drift.
  The switch S(eta) = A(lambda eta) - A(eta) involves the multiplier lambda = e^ell, so it differs slightly between maps
    (S(1) = .7907+.0823i, .7881+.0951i, .7873+.1045i, .7875+.1174i for exp, eps = .05, .1, .2): it is not the universal object; h is.
"""
import os
import pickle
import sys
import mpmath as mp
from matrix_feps import fixed_point, solve

mp.mp.dps = 120
peval = lambda c, z: mp.polyval(c[::-1], z)


def coeffs(eps, N):
    cache = os.path.expanduser(f'~/.cache/matrix_feps_{eps}_N{N}.pkl')
    if os.path.exists(cache):
        return [mp.mpf(x) for x in pickle.load(open(cache, 'rb'))]
    s = solve(eps, N)
    os.makedirs(os.path.dirname(cache), exist_ok=True); pickle.dump([str(x) for x in s], open(cache, 'wb'))
    return s


def localP(s, k, q, w=6):
    """L-part P_k of s_j = 2 Re(P_j q^{-j}), linear in j on [k-w, k+w]; columns normalised by |q|^k."""
    R = abs(q); js = range(k - w, k + w + 1); A = mp.matrix(len(js), 4); y = mp.matrix(len(js), 1)
    u = (q / R) ** (-k)
    for i, j in enumerate(js):
        e = u * q ** (-(j - k)); d = j - k
        A[i, 0] = 2 * e.real; A[i, 1] = -2 * e.imag; A[i, 2] = 2 * d * e.real; A[i, 3] = -2 * d * e.imag; y[i] = s[j] * R ** k
    sol = mp.qr_solve(A, y)[0]
    return mp.mpc(sol[0], sol[1])


def run(eps, Ns=(100, 200, 400)):
    q, ell = fixed_point(eps); q = mp.mpc(q); ell = mp.mpc(ell)
    beta = 2j * mp.pi / ell; kap = beta.real - 1
    f = lambda z: mp.exp(z) + eps * mp.exp(2 * z)
    pred = 1 / (2j * mp.pi) - 1 / ell
    print(f'\neps = {eps}: q = {mp.nstr(q, 8)}, ell = {mp.nstr(ell, 8)}, beta = {mp.nstr(beta, 8)}, kappa = {mp.nstr(kap, 6)}, '
          f'1/beta - 1 = {mp.nstr(1 / beta - 1, 6)};  predicted slope of a_N(q): {mp.nstr(pred, 6)}', flush=True)
    etas = [mp.mpf('0.5'), 1, 2, 4, mp.mpc(1, 1), mp.mpc(1, -1)]
    taus = [0.25, 0.5, 1, 1.25, 1.5, 1.75, 2, 2.5, 3]
    prev = None
    for N in Ns:
        s = coeffs(eps, N)
        xi = mp.mpf(N) ** (1 / beta - 1); ax = abs(xi)
        aq = peval(s, q)
        sl = f'  slope {mp.nstr((aq - prev[1]) / mp.log(mp.mpf(N) / prev[0]), 6)}' if prev else ''
        prev = (N, aq)
        S = []
        for e in etas:
            z = q - q * e * xi
            S.append(peval(s, f(z)) - peval(s, z))
        hs = []
        for t in taus:
            k = int(round(t / ax))
            hs.append(mp.nstr(-ell * k * localP(s, k, q), 4) if 6 < k < N - 6 else '--')
        print(f' N={N:3d} |xi_N|={mp.nstr(ax, 4)} N|xi|={mp.nstr(N * ax, 4)}  a_N(q)={mp.nstr(aq, 8)}{sl}')
        print('   S_N(eta), eta = .5, 1, 2, 4, 1+i, 1-i:', '  '.join(mp.nstr(v, 5) for v in S))
        print('   h_N(tau), tau =', taus, ':', '  '.join(hs), flush=True)


if __name__ == '__main__':
    for e in [float(v) for v in sys.argv[1:]] or [0.1, 0.2, 0.05]:
        run(e)
