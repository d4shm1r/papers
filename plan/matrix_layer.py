r"""
matrix_layer.py -- 2026-11-23.  Tests of two proposals from an outside reading of papers/intuitive (MATRIX-SLOG.md, "Outside reading").
  (RG)  max_{|z|=r} |W_N(z)| <= A |C_N| (1 - r/R)^{-sigma},  R = |L|, sigma = kappa + 1 + delta   (=> (BW) with c = sigma by Cauchy).
  (LP)  W_N(L(1 - zeta/N)) / N^beta  ->  A_L conj(C_N) Phi_beta(zeta),  Phi_beta(zeta) = Gamma(beta)^{-1} int_0^1 e^{-t zeta} t^{beta-1} dt
        (the scaled sharp truncation of (1 - z/L)^{-beta}); equivalently the coefficient profile w_k / (mode coefficient) -> 1_{k <= N}.
Run: PYTHONPATH=$HOME/book/numerics/.venv/lib/python3.12/site-packages python3 matrix_layer.py [profile]   (~15 min each)

RESULT (2026-11-23).  NUM.
  (RG) HOLDS with sigma = kappa + 1 (delta = 0): sup_r M(r)(1-r/R)^{kappa+1}/|C_N| = 3.67, 4.33, 4.81, 4.98, 5.23 at
    N = 60, 100, 160, 240, 320 (1 - r/R = 2^-1 .. 2^-10, 1641 angles, refined at arg L).  At fixed r the values increase in N to
    the outer limit (mode function): 2.06, 3.78, ~5.05 at 1 - r/R = 1/2, 1/4, 1/8; near the circle they are far below it.
  (LP) with the sharp-truncation profile Phi_beta is FALSE: the ratio is not constant in zeta, and at zeta = 0 it is 48.3/N
    (N * |ratio| = 50, 49, 48.7, 48.4, 48.3).  Exactly:  |W_N(L)| / (|C_N| N^kappa) = 1.175, 1.148, 1.136, 1.129 (N = 50..400),
    one power of N below the truncation prediction N^{kappa+1}.  For zeta = 30 the ratio still grows (2.05 -> 4.89).
  profile: envelope of |w_k| k^{-kappa} |L|^k / |C_N| (window +-8) at t = k/N:
    plateau 1.25 (the outer mode level) for k up to K_N, then a fall far below it; envelope = 0.625 at
    K_N/N = 0.75, 0.52, 0.43 (N = 100, 200, 400), so K_N = o(N) (K_N ~ N^{0.5..0.7}); top coefficient ~ e^{-0.14 N} below the plateau.
    The low-k maximum (k <= 2) is 6.5 .. 7.8 and fixed.  For N >= 100 nothing beyond k ~ 10 exceeds the plateau:  (BW_kappa), B ~ 8.
  So: no sharp cutoff at k = N; the polynomial follows the outer mode up to a SOFT, sublinear cutoff K_N and is smaller beyond.
"""
import mpmath as mp
from matrix_bordering import border
from matrix_wshape import ref_slog, peval

mp.mp.dps = 120
LM = mp.findroot(lambda z: mp.exp(z) - z, mp.mpc(0.3, 1.3)); R = abs(LM)
beta = 2j * mp.pi / LM; kap = beta.real - 1


def Phi(zeta, b=beta):
    """Gamma(b)^{-1} int_0^1 e^{-t zeta} t^{b-1} dt = Gamma(b)^{-1} sum_n (-zeta)^n / (n! (n + b)); entire in zeta."""
    s = mp.mpc(0); t = mp.mpc(1); n = 0
    while True:
        term = t / (n + b); s += term
        if n > 10 and abs(term) < mp.mpf(10) ** (-60) * abs(s): break
        n += 1; t *= -zeta / n
    return s / mp.gamma(b)


def mode_amp(W, xs, E1):
    A = mp.matrix(len(xs), 3); bv = mp.matrix(len(xs), 1)
    for i, (x, e) in enumerate(zip(xs, E1)):
        A[i, 0] = 1; A[i, 1] = e.real; A[i, 2] = -e.imag; bv[i] = peval(W, x)
    sol = mp.qr_solve(A, bv)[0]
    return mp.mpc(sol[1], sol[2])


def main(Ns=(60, 100, 160, 240, 320)):
    sref = ref_slog()
    xs = [mp.mpf(i) / 60 for i in range(61)]
    E1 = [mp.expjpi(2 * peval(sref, x)) for x in xs]
    zetas = [mp.mpf(0), mp.mpf(1), mp.mpf(3), mp.mpf(10), mp.mpf(30), mp.mpc(3, 3), mp.mpc(3, -3), mp.mpc(10, 10)]
    js = range(1, 11)                                   # 1 - r/R = 2^{-j}
    thL = mp.arg(LM)
    angs = [2 * mp.pi * i / 1440 for i in range(1440)] + [thL + mp.mpf(i - 100) / 1000 for i in range(201)]
    print(f'R = |L| = {mp.nstr(R, 10)}, beta = {mp.nstr(beta, 10)}, kappa = {mp.nstr(kap, 8)}')
    print('Phi_beta(zeta) at zeta =', [mp.nstr(Phi(z), 5) for z in zetas])
    rg = {}
    for N in Ns:
        s, sN1, W, rho, sig = border(N, prec=4 * N + 400)
        C = mode_amp(W, xs, E1)
        # (RG)
        row = []
        for j in js:
            r = R * (1 - mp.mpf(2) ** (-j))
            m = max(abs(peval(W, r * mp.expj(t))) for t in angs)
            row.append(m / abs(C))
        rg[N] = row
        print(f'\nN = {N}: |C_N| = {mp.nstr(abs(C), 5)}')
        print('  (RG) M(r)/|C_N| * (1-r/R)^{kappa+1}, 1-r/R = 2^-1..2^-10:',
              ' '.join(f'{float(v * mp.mpf(2) ** (-j * (kap + 1))):.3g}' for j, v in zip(js, row)))
        print('  local log-slope of M(r) in 1/(1-r/R):          ',
              ' '.join(f'{float(mp.log(row[i + 1] / row[i]) / mp.log(2)):.3f}' for i in range(len(row) - 1)))
        # (LP)
        G = [peval(W, LM * (1 - z / N)) / (N ** beta * mp.conj(C)) for z in zetas]
        rat = [g / Phi(z) for g, z in zip(G, zetas)]
        print('  (LP) W_N(L(1-z/N)) / (N^beta conj C_N Phi_beta(z)) at z =', [mp.nstr(z, 3) for z in zetas])
        print('       ', '  '.join(mp.nstr(v, 4) for v in rat))


def profile(Ns=(50, 100, 200, 400)):
    sref = ref_slog()
    xs = [mp.mpf(i) / 60 for i in range(61)]; E1 = [mp.expjpi(2 * peval(sref, x)) for x in xs]
    ts = [0.02, 0.05, 0.1, 0.15, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 0.97, 1.0]
    print('t = k/N:', ts)
    for N in Ns:
        s, sN1, W, rho, sig = border(N, prec=4 * N + 400)
        C = abs(mode_amp(W, xs, E1))
        nv = [abs(W[k]) * mp.mpf(k) ** (-kap) * R ** k / C for k in range(1, N + 2)]
        env = lambda k: max(nv[max(0, k - 9):min(len(nv), k + 8)])
        e = [env(max(1, int(round(t * N)))) for t in ts]
        print(f'N={N:3d} |C|={mp.nstr(C, 4)}  |W(L)|/(|C| N^kappa)={mp.nstr(abs(peval(W, LM)) / (C * N ** kap), 5)}')
        print('   envelope      ', ' '.join(f'{float(v):9.3g}' for v in e))
        print('   -log(env)/N   ', ' '.join(f'{float(-mp.log(v) / N):9.4f}' for v in e), flush=True)


if __name__ == '__main__':
    import sys
    profile() if sys.argv[1:] == ['profile'] else main()
