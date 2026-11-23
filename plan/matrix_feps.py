r"""
matrix_feps.py -- 2026-11-23.  The matrix method for f_eps(x) = e^x + eps e^{2x} (first map outside the exp family; gate §11).
a_N(x) = sum_{k=1}^N s_k x^k, [x^n](a_N(f(x)) - a_N(x)) = [n = 0], n < N.  Needs f(0) = 1 + eps < |q_eps| (eps <= ~0.24).
Predictions (MATRIX-SLOG): rate kappa_eps = Re(2 pi i/ell) - 1, ell = Log f'(q); error = one mode Re(c_N(e^{2 pi i a} - 1));
(BW_c) bounded for c in [kappa, 2 kappa + 1) with the maximum at small k.  No external reference: a := a_{Nref}.
Run: PYTHONPATH=$HOME/book/numerics/.venv/lib/python3.12/site-packages python3 matrix_feps.py [eps ...]
"""
import sys
import mpmath as mp
from flint import arb, arb_mat, arb_series, ctx

mp.mp.dps = 80


def fixed_point(eps):
    e = mp.mpf(eps); g = lambda w: mp.log(2 * w / (1 + mp.sqrt(1 + 4 * e * w)))
    q = mp.mpc(1, 1)
    for _ in range(3000): q = g(q)
    q = mp.findroot(lambda z: mp.exp(z) + e * mp.exp(2 * z) - z, q)
    ell = mp.log(mp.exp(q) + 2 * e * mp.exp(2 * q))
    return q, ell


def columns(eps, N, extra=1):
    ctx.prec = 4 * N + 400; ctx.cap = N + extra + 1
    x = arb_series([0, 1]); e = arb(eps) if not isinstance(eps, str) else arb(eps)
    f = x.exp() + e * (2 * x).exp()
    cols = []; p = arb_series([1])
    for k in range(1, N + extra + 1):
        p = p * f; c = p.coeffs() + [arb(0)] * (N + extra + 1)
        cols.append([c[n] - (1 if k == n else 0) for n in range(N)])
    return cols


def solve(eps, N, homogeneous=False):
    cols = columns(eps, N)
    M = arb_mat(N, N, [cols[k][n] for n in range(N) for k in range(N)])
    if homogeneous:
        rhs = arb_mat(N, 1, [-cols[N][n] for n in range(N)])
    else:
        rhs = arb_mat(N, 1, [1 if n == 0 else 0 for n in range(N)])
    v = M.solve(rhs)
    out = [mp.mpf(0)] + [mp.mpf(v[k, 0].mid().str(70, radius=False)) for k in range(N)]
    return out + [mp.mpf(1)] if homogeneous else out


peval = lambda c, z: mp.polyval(c[::-1], z)


def run(eps, Nref=480):
    q, ell = fixed_point(eps); kap = (2j * mp.pi / ell).real - 1; R = abs(q)
    print(f'\neps = {eps}: q = {mp.nstr(q, 10)}, |q| = {mp.nstr(R, 6)}, f(0) = {1 + eps}, ell = {mp.nstr(ell, 8)}, '
          f'kappa = {mp.nstr(kap, 6)}, 2kappa+1 = {mp.nstr(2 * kap + 1, 6)}', flush=True)
    sref = solve(eps, Nref)
    a = lambda z: peval(sref, z)
    T = mp.mpf(1) + eps                                   # [0, f(0)] is one period: a(0) = 0, a(f(0)) = 1
    xs = [T * i / 40 for i in range(41)]; ax = [a(x) for x in xs]
    A = mp.matrix(len(xs), 3)
    for i, t in enumerate(ax): e = mp.expjpi(2 * t); A[i, 0] = 1; A[i, 1] = e.real; A[i, 2] = -e.imag
    print(f'  a(f(0)) - 1 = {mp.nstr(a(T) - 1, 3)} (one period check)')
    print('   N   max|a_N - a| on [0,f(0)]   one-mode resid/|c_N|   |c_N|      ||W_N||_c/|C_N| for c = kappa, kappa+1, 2kappa (argmax k)')
    prev = None; rates = []
    for N in [40, 60, 80, 120, 160, 240]:
        s = solve(eps, N)
        err = [peval(s, x) - t for x, t in zip(xs, ax)]
        sol = mp.qr_solve(A, mp.matrix(err))[0]; cN = mp.mpc(sol[1], sol[2])
        res = max(abs(sum(A[i, j] * sol[j] for j in range(3)) - err[i]) for i in range(len(xs)))
        W = solve(eps, N, homogeneous=True)
        solW = mp.qr_solve(A, mp.matrix([peval(W, x) for x in xs]))[0]; CN = abs(mp.mpc(solW[1], solW[2]))
        bw = []
        for c in (kap, kap + 1, 2 * kap):
            v = [abs(W[k]) * R ** k * mp.mpf(k) ** (-c) for k in range(1, len(W))]; m = max(v)
            bw.append(f'{float(m / CN):7.3f}@{v.index(m) + 1:3d}')
        me = max(abs(v) for v in err)
        if prev: rates.append(float(-mp.log(abs(cN) / prev[1]) / mp.log(mp.mpf(N) / prev[0])))
        print(f'  {N:3d}   {float(me):10.3e}              {float(res / abs(cN)):8.1e}           {float(abs(cN)):9.3e}   ' + '  '.join(bw)
              + (f'   rate {rates[-1]:.3f}' if rates else ''), flush=True)
        prev = (N, abs(cN))
    print(f'  predicted rate kappa = {float(kap):.3f};  measured local rates {["%.3f" % r for r in rates]}  (reference N = {Nref})')


if __name__ == '__main__':
    eps_list = [float(v) for v in sys.argv[1:]] or [0.05, 0.1, 0.2]
    for e in eps_list:
        run(e)
