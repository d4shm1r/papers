r"""
matrix_wshape.py -- 2026-11-23.  Shape convergence of the near-invariants W_N (MATRIX-SLOG.md "Bordering").
Question: on compacts of |x| < |L|, is W_N = c0_N + Re(C_N e^{2 pi i a}) + o(|C_N|), with an explicit law for C_N?
Then (T) reduces to the scalar lambda_N C_N.
Reference a: the matrix slog at N_ref = 480 (error ~1e-10 on [0,1], larger towards |L|), as an mp polynomial.
Run: PYTHONPATH=$HOME/book/numerics/.venv/lib/python3.12/site-packages python3 matrix_wshape.py       (about 2.5 min)

RESULT (2026-11-23).  NUM.
  Shape: on [0,1], W_N = c0 + Re(C_N e^{2 pi i a}) + Re(C2 e^{4 pi i a}) with relative residual 1.7e-13 at N = 240 (1.7e-7 with
    one mode); |C2/C_N| = 7.6e-5 .. 1.7e-7 for N = 40..240 (~N^{-3.4}).
  Continued to the complex disc with e^{+-2 pi i a(z)}, the formula matches W_N(z): relative error, N = 40 -> 240, at
    r = 0.6: 7e-5 -> 8e-8;  r = 0.9: 0.16 -> 2e-5;  r = 1.1: 3e2 -> 2e-2;  r = 1.25: 4e4 -> 2e-2   (|L| = 1.3746).
  So W_N / C_N -> c~0 + Re(e^{i arg C_N} e^{2 pi i a}) on compacts of |x| < |L|.
  |C_N| grows like e^{(0.47 .. 0.53) N} (local slope rising); arg C_N jumps between samples (aliasing; see below).
  Weighted norm ||W_N||_w / |C_N| (weight |L|^k, c = 0): 4.6e5 .. 8.2e6, about N^{1.6}.
  Consecutive N = 100..112: c_{N+1} - c_N = -lambda_N C_N to 1e-27 (c_N = mode amplitude of a_N - a).  |lambda_N C_N| = 3e-10 .. 1.3e-9,
    alternating in phase with the parity of N (about -2.0 .. -3.0 for even N, -0.5 .. -1.4 for odd N), and of size ~kappa |c_N|/N,
    i.e. |lambda_N C_N| ~ N^{-kappa-1} = N^{-4.447}.  The sampled fit "N^{-6.1}" was aliasing (even N only, step 20).
  (T) budget: terms |lambda_N C_N| * ||W_N||_w/|C_N| ~ N^{-4.447 + 1.6} = N^{-2.85}, summable (margin ~1.85).
"""
import numpy as np
import mpmath as mp
from flint import arb, arb_mat, ctx
from matrix_bordering import border, system

mp.mp.dps = 120
LM = mp.findroot(lambda z: mp.exp(z) - z, mp.mpc(0.3, 1.3)); aL = abs(LM)
beta = 2j * mp.pi / LM


def ref_slog(Nref=480):
    ctx.prec = 3 * Nref + 300
    M = system(Nref); b = arb_mat(Nref, 1); b[0, 0] = 1; s = M.solve(b)
    return [mp.mpf(0)] + [mp.mpf(s[k, 0].mid().str(110, radius=False)) for k in range(Nref)]


def peval(c, z):
    r = mp.mpf(0) if not isinstance(z, mp.mpc) else mp.mpc(0)
    for ck in reversed(c): r = r * z + ck
    return r


def main():
    sref = ref_slog()
    a = lambda z: peval(sref, z)
    xs = [mp.mpf(i) / 80 for i in range(81)]
    ax = [a(x) for x in xs]
    E1 = [mp.expjpi(2 * t) for t in ax]                         # e^{2 pi i a} on the window
    # complex test points: circles r = 0.6, 0.9, 1.1, 1.25 (|L| = 1.3746), 24 angles each
    zs = {r: [mp.mpf(r) * mp.expjpi(mp.mpf(2 * j) / 24) for j in range(24)] for r in ('0.6', '0.9', '1.1', '1.25')}
    az = {r: [a(z) for z in zs[r]] for r in zs}
    print(f'{"N":>4} {"|C_N|":>10} {"arg C_N":>8} {"res1/|C|":>9} {"res2/|C|":>9} {"|C2/C1|":>8}  '
          f'{"complex rel.err at r=0.6, 0.9, 1.1, 1.25":>40}   {"|W|_w/|C|":>9} {"lam*|C|":>9}')
    rows = []
    for N in [40, 60, 80, 100, 120, 160, 200, 240]:
        s, sN1, W, rho, sig = border(N, prec=4 * N + 400)
        lam = rho / sig
        Wx = [peval(W, x) for x in xs]
        # least squares over the reals: W = c0 + Re(C1 e1) + Re(C2 e1^2) ; unknowns c0, Re C1, Im C1, Re C2, Im C2
        A = mp.matrix(len(xs), 5); bvec = mp.matrix(len(xs), 1)
        for i, (e, w) in enumerate(zip(E1, Wx)):
            A[i, 0] = 1; A[i, 1] = e.real; A[i, 2] = -e.imag; A[i, 3] = (e * e).real; A[i, 4] = -(e * e).imag; bvec[i] = w
        sol = mp.qr_solve(A, bvec)[0]
        c0 = sol[0]; C1 = mp.mpc(sol[1], sol[2]); C2 = mp.mpc(sol[3], sol[4])
        res2 = max(abs(sum(A[i, j] * sol[j] for j in range(5)) - bvec[i]) for i in range(len(xs)))
        A1 = mp.matrix([[A[i, j] for j in range(3)] for i in range(len(xs))]); sol1 = mp.qr_solve(A1, bvec)[0]
        res1 = max(abs(sum(A1[i, j] * sol1[j] for j in range(3)) - bvec[i]) for i in range(len(xs)))
        # complex continuation: W(z) vs c0 + (C1 e + conj(C1)/e)/2 + (C2 e^2 + conj(C2)/e^2)/2
        cerr = []
        for r in zs:
            m = mp.mpf(0)
            for z, t in zip(zs[r], az[r]):
                e = mp.expjpi(2 * t)
                pred = c0 + (C1 * e + mp.conj(C1) / e) / 2 + (C2 * e ** 2 + mp.conj(C2) / e ** 2) / 2
                m = max(m, abs(peval(W, z) - pred) / max(abs(pred), abs(C1)))
            cerr.append(m)
        wn = max(abs(W[k]) * aL ** k for k in range(1, len(W)))
        rows.append((N, C1, lam))
        print(f'{N:4d} {float(abs(C1)):10.3e} {float(mp.arg(C1)):+8.3f} {float(res1 / abs(C1)):9.1e} {float(res2 / abs(C1)):9.1e} '
              f'{float(abs(C2 / C1)):8.1e}  ' + '  '.join(f'{float(v):8.1e}' for v in cerr) +
              f'   {float(wn / abs(C1)):9.2e} {float(abs(lam * C1)):9.2e}', flush=True)
    # laws
    Ns = np.array([float(r[0]) for r in rows])
    lc = np.array([float(mp.log(abs(r[1]))) for r in rows]); ph = np.unwrap([float(mp.arg(r[1])) for r in rows])
    ll = np.array([float(mp.log(abs(r[2] * r[1]))) for r in rows])
    print('\nlog|C_N| vs N: slope per N', np.polyfit(Ns, lc, 1)[0], '  (log|L| =', float(mp.log(aL)), ')')
    print('arg C_N vs log N: slope', np.polyfit(np.log(Ns), ph, 1)[0], '  (Im beta =', float(beta.imag), ')')
    print('log|lambda_N C_N| vs log N: slope', np.polyfit(np.log(Ns), ll, 1)[0], '  (-kappa-1 =', float(-(beta.real - 1) - 1), ')')


if __name__ == '__main__':
    main()
