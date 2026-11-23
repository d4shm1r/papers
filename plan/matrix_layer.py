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
  scaling / collapse (2026-11-23, NUM): THE LAYER LAW.
    The layer sits where the one-mode error is O(1):  conj(c_N) xi^{-beta} ~ 1  with  c_N ~ N^{1-conj beta}, i.e. at the COMPLEX scale
      xi_N = N^{1/beta - 1},   |xi_N| = N^{-(1 - Im L/2pi)} = N^{-0.7872}     (the naive real N^{-kappa/(kappa+1)} is wrong in the 3rd digit).
    a_N(L) = (1/(2 pi i) - 1/L) log N + const:  slope -0.1643+0.5362i, -0.1680+0.5507i, -0.1683+0.5498i  vs  -0.1684+0.5486i,
      i.e. a_N(L) ~ a(L + xi_N): at the fixed point the matrix slog is Kneser's slog at the layer point.
    EXACT: W_N(L)/C_N = (a_{N+1}(L) - a_N(L)) / (c_{N+1} - c_N)  (bordering; checked).  Hence
      |W_N(L)|/(|C_N| N^kappa) -> |1/(2 pi i) - 1/L| / (|c_inf| |1 - conj beta|) = 0.5739/0.5095 = 1.126   (measured 1.175 .. 1.129).
    Collapse in eta, z = L - L eta xi_N:  switch S_N(eta) = (Delta a_N)(z) = 1 + R_N(z) converges to 4 digits by N = 200:
      S(0) = 0 (exact), S(.5) = .5220+.0916i, S(1) = .7907+.0823i, S(2) = .9687+.0279i, S(4) = .9998+.0009i, S(1+i) = 1.143+.326i;
      -log|1 - S| = 0.72, 1.49, 3.17, 6.98 at eta = .5, 1, 2, 4 (about 1.6 eta, slightly superlinear).
    G_N(eta) = W_N(z)/(conj C_N N^{beta-1}) converges more slowly: G(0) = .190+1.160i, .241+1.123i, .266+1.104i, .274+1.098i (N = 50..300);
      G decays like eta^{-(kappa+1)} for eta >> 1 (outer mode) and is capped for eta <~ 1.
  coeff / big (2026-11-24, NUM): the inner limit is the Laplace transform of the scaled coefficient profile h(tau), tau = k|xi_N|,
    h_N(k) = -L k P_k, s_k = 2 Re(P_k L^{-k}) (local fit, localP).  h = 1 (the log) up to tau ~ 1, smooth edge, Gaussian-like tail:
      N = 600: h(1) = .843-.028i, h(1.25) = .642-.122i, h(1.5) = .341-.234i, h(1.75) = .025-.207i, h(2) = -.077, h(2.5) = -.003,
               h(3) = -8e-5, h(3.5) = 4e-7;  midpoint tau_c ~ 1.37, width ~ 0.4; slow convergence in N (tau = 1.5: .381, .362, .345, .341).
    S_600 = S_300 to 5 digits (S(1) = .79066+.08284i);  a_N(L) slope 400 -> 600: -.1686+.5494i (prediction -.1684+.5486i).
    Coefficients cached in ~/.cache/matrix_slog_N600.pkl.
  wkb (2026-11-24, NUM): -log h / (k xi_N)^beta = b + b^2 beta^2/(2(L-1)) (k/N)^{beta-1} + ...,  b = -0.00859 + 0.12212i (N = 600);
    i.e. s_k ~ 2 Re[-e^{-kL} e^{-N phi(k/N)}/(L k)] with phi solving the Legendre eikonal psi(x psi') = psi + x psi'(log psi' - 1),
    psi = L x + phi.  The second-order law tracks Im b_eff to <= 3% up to x = 0.85.
  bconv (2026-11-24, NUM): b_N at x = 0.3: N = 100..600: Re -.0124, -.0140, -.0141, -.0113, -.0096, -.0081 (Re b sqrt N ~ -0.195);
    Im .1295, .1254, .1227, .1225, .1223, .1220  ->  b_inf ~ 0.1208 i (Re b -> 0).  a_N(L) - (1/(2 pi i) - 1/L) log N -> 0.4240+1.0441i.
    Consistency with the error law: c_inf = conj(2 b Gamma(beta)/(L A_L)), A_L = lim (1-z/L)^beta e^{-2 pi i a} = -1.104-11.786i
    (Richardson, k <= 60) gives -0.1354+0.0410i vs measured -0.1368+0.0352i.  So b IS the error-law constant.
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


def localP(s, k, w=6):
    """L-part P_k of real coefficients s_j = 2 Re(P_j L^{-j}), fitted linearly in j on [k-w, k+w]; columns normalised by |L|^k
    (mpmath's QR uses an absolute singularity threshold)."""
    js = range(k - w, k + w + 1); A = mp.matrix(len(js), 4); y = mp.matrix(len(js), 1)
    u = (LM / R) ** (-k)                                   # unit-modulus phase
    for i, j in enumerate(js):
        e = u * LM ** (-(j - k)); d = j - k               # = L^{-j} |L|^k
        A[i, 0] = 2 * e.real; A[i, 1] = -2 * e.imag; A[i, 2] = 2 * d * e.real; A[i, 3] = -2 * d * e.imag; y[i] = s[j] * R ** k
    sol = mp.qr_solve(A, y)[0]
    return mp.mpc(sol[0], sol[1])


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



def scaling(Ns=(50, 100, 200, 400)):
    """Layer at delta_N = N^{-p}, p = kappa/(kappa+1) (where the error mode |c_N| delta^{-kappa-1} is O(1)).
    Checks: a_N(L) slope in log N (prediction -p/L); the exact identity W_N(L)/C_N = -(a_{N+1}(L)-a_N(L))/(c_{N+1}-c_N);
    collapse of W_N(L(1 - eta N^{-p})) / (conj C_N N^{beta p}) across N."""
    p = kap / (kap + 1)
    sref = ref_slog()
    xs = [mp.mpf(i) / 60 for i in range(61)]; E1 = [mp.expjpi(2 * peval(sref, x)) for x in xs]
    etas = [0, 0.5, 1, 2, 4, 8]
    rows = []
    print(f'p = kappa/(kappa+1) = {mp.nstr(p, 6)};  prediction a_N(L) ~ -p/L log N, -p/L = {mp.nstr(-p / LM, 6)}')
    for N in Ns:
        s, sN1, W, rho, sig = border(N, prec=4 * N + 400)
        C = mode_amp(W, xs, E1)
        sub = lambda u, v: [x - y for x, y in zip(u + [0] * (len(v) - len(u)), v + [0] * (len(u) - len(v)))]
        cN, cN1 = mode_amp(sub(s, sref), xs, E1), mode_amp(sub(sN1, sref), xs, E1)
        aL, aL1, WL = peval(s, LM), peval(sN1, LM), peval(W, LM)
        ident = WL / C + (aL1 - aL) / (cN1 - cN)
        G = [peval(W, LM * (1 - mp.mpf(e) * mp.mpf(N) ** (-p))) / (mp.conj(C) * mp.mpf(N) ** (beta * p)) for e in etas]
        rows.append((N, aL))
        print(f'N={N:3d}  a_N(L)={mp.nstr(aL, 8)}  |c_N| N^kappa={mp.nstr(abs(cN) * N ** kap, 5)}  identity residual={mp.nstr(abs(ident) / abs(WL / C), 3)}'
              f'  |W(L)|/(|C|N^kappa)={mp.nstr(abs(WL / C) / N ** kap, 5)}')
        print('    G_N(eta), eta =', etas, ':', '  '.join(mp.nstr(g, 4) for g in G), flush=True)
    for (N0, a0), (N1, a1) in zip(rows, rows[1:]):
        print(f'  slope of a_N(L) in log N, {N0}->{N1}: {mp.nstr((a1 - a0) / mp.log(mp.mpf(N1) / N0), 6)}')



def collapse(Ns=(50, 100, 200, 300)):
    """Inner variable with the COMPLEX layer scale xi_N = N^{1/beta - 1} (where conj(c_N) xi^{-beta} = O(1)):
    G_N(eta) = W_N(L - L eta xi_N) / (conj C_N N^{beta-1})  and the switch S_N(eta) = (Delta a_N)(L - L eta xi_N) = 1 + R_N."""
    sref = ref_slog()
    xs = [mp.mpf(i) / 60 for i in range(61)]; E1 = [mp.expjpi(2 * peval(sref, x)) for x in xs]
    etas = [0, mp.mpf('0.5'), 1, 2, 4, 8, mp.mpc(1, 1), mp.mpc(1, -1)]
    print('eta =', [mp.nstr(e, 3) for e in etas])
    for N in Ns:
        s, sN1, W, rho, sig = border(N, prec=4 * N + 400)
        C = mode_amp(W, xs, E1); xi = mp.mpf(N) ** (1 / beta - 1)
        zs = [LM - LM * e * xi for e in etas]
        G = [peval(W, z) / (mp.conj(C) * mp.mpf(N) ** (beta - 1)) for z in zs]
        S = [peval(s, mp.exp(z)) - peval(s, z) for z in zs]
        print(f'N={N:3d} |xi_N|={mp.nstr(abs(xi), 4)}')
        print('   G_N:', '  '.join(mp.nstr(g, 4) for g in G))
        print('   S_N:', '  '.join(mp.nstr(v, 4) for v in S), flush=True)



def coeff_profile(Ns=(100, 200, 400), w=6):
    """Inner profile of the matrix slog's coefficients.  Write s_k = 2 Re(P_k L^{-k}) with P_k slowly varying (L-part); fit P locally
    (linear in k, window +-w).  For Kneser's a, P_k = -1/(L k) + O(k^{-1-Re beta}); so h_N(k) = -L k P_k -> 1 for k << K_N.
    Print h_N against tau = k |xi_N| (layer variable; xi_N = N^{1/beta - 1})."""
    from matrix_bordering import system
    from flint import arb_mat, ctx
    taus = [0.25, 0.5, 1, 1.5, 2, 3, 4, 6, 8]
    for N in Ns:
        ctx.prec = 3 * N + 300
        M = system(N); b = arb_mat(N, 1); b[0, 0] = 1; v = M.solve(b)
        s = [mp.mpf(0)] + [mp.mpf(v[k, 0].mid().str(110, radius=False)) for k in range(N)]
        xi = mp.mpf(N) ** (1 / beta - 1); ax = abs(xi)

        P = lambda k: localP(s, k, w)
        hs = []
        for t in taus:
            k = int(round(t / ax))
            hs.append(-LM * k * P(k) if w < k < N - w else None)
        print(f'N={N:3d} |xi_N|={mp.nstr(ax, 4)} K=1/|xi|={float(1 / ax):.1f}  arg xi_N={mp.nstr(mp.arg(xi), 4)}')
        print('   h_N(tau), tau =', taus, ':', '  '.join(mp.nstr(h, 4) if h is not None else '--' for h in hs), flush=True)


def big(N=600, w=6):
    """One large N: a_N(L), the switch S_N(eta), and the coefficient profile h_N(tau) (see collapse, coeff_profile)."""
    from matrix_bordering import system
    from flint import arb_mat, ctx
    ctx.prec = 3 * N + 300
    import os, pickle
    cache = os.path.expanduser(f'~/.cache/matrix_slog_N{N}.pkl')
    if os.path.exists(cache):
        s = [mp.mpf(x) for x in pickle.load(open(cache, 'rb'))]
    else:
        M = system(N); b = arb_mat(N, 1); b[0, 0] = 1; v = M.solve(b)
        s = [mp.mpf(0)] + [mp.mpf(v[k, 0].mid().str(110, radius=False)) for k in range(N)]
        os.makedirs(os.path.dirname(cache), exist_ok=True); pickle.dump([str(x) for x in s], open(cache, 'wb'))
    xi = mp.mpf(N) ** (1 / beta - 1); ax = abs(xi)
    print(f'N={N} |xi_N|={mp.nstr(ax, 4)} N|xi_N|={mp.nstr(N * ax, 4)}  a_N(L)={mp.nstr(peval(s, LM), 10)}')
    etas = [mp.mpf('0.5'), 1, 2, 4, mp.mpc(1, 1), mp.mpc(1, -1)]
    S = [peval(s, mp.exp(LM - LM * e * xi)) - peval(s, LM - LM * e * xi) for e in etas]
    print('   S_N(eta), eta = .5, 1, 2, 4, 1+i, 1-i:', '  '.join(mp.nstr(x, 5) for x in S))
    taus = [0.25, 0.5, 1, 1.25, 1.5, 1.75, 2, 2.5, 3, 3.5, 4]
    out = []
    for t in taus:
        k = int(round(t / ax))
        if not (w < k < N - w): out.append('--'); continue
        out.append(mp.nstr(-LM * k * localP(s, k, w), 4))
    print('   h_N(tau), tau =', taus, ':', '  '.join(out), flush=True)


def wkb(N=600):
    """WKB form of the coefficient profile (MATRIX-SLOG "The equation for h").  From the cached a_N (run `big` first):
    -log h_N(k) / (k xi_N)^beta  (log unwrapped along k) should equal  b + b^2 beta^2/(2(L-1)) (k/N)^{beta-1} + ...  (Legendre eikonal)."""
    import os, pickle
    s = [mp.mpf(x) for x in pickle.load(open(os.path.expanduser(f'~/.cache/matrix_slog_N{N}.pkl'), 'rb'))]
    xi = mp.mpf(N) ** (1 / beta - 1); prev = None; rows = {}
    for k in range(8, N - 7):
        h = -LM * k * localP(s, k, 6); lg = mp.log(h)
        if prev is not None:
            while lg.imag - prev > mp.pi: lg -= 2j * mp.pi
            while lg.imag - prev < -mp.pi: lg += 2j * mp.pi
        prev = lg.imag; rows[k] = -lg / (k * xi) ** beta
    kb = N // 4
    beff = lambda b, x: b + b ** 2 * beta ** 2 / (2 * (LM - 1)) * x ** (beta - 1)
    b = mp.findroot(lambda bb: beff(bb, mp.mpf(kb) / N) - rows[kb], rows[kb])
    print(f'N={N}: b (fitted at k = N/4 with the 2nd-order law) = {mp.nstr(b, 6)}')
    for k in range(N // 10, N, N // 12):
        print(f'  k={k:3d} x={k / N:.3f}  measured {mp.nstr(rows[k], 5):>26}   2nd order {mp.nstr(beff(b, mp.mpf(k) / N), 5):>26}')


def slog_coeffs(N):
    """Matrix-slog coefficients s_0..s_N (mp), cached in ~/.cache/matrix_slog_N{N}.pkl."""
    import os, pickle
    from matrix_bordering import system
    from flint import arb_mat, ctx
    cache = os.path.expanduser(f'~/.cache/matrix_slog_N{N}.pkl')
    if os.path.exists(cache):
        return [mp.mpf(x) for x in pickle.load(open(cache, 'rb'))]
    ctx.prec = 3 * N + 300
    M = system(N); b = arb_mat(N, 1); b[0, 0] = 1; v = M.solve(b)
    s = [mp.mpf(0)] + [mp.mpf(v[k, 0].mid().str(110, radius=False)) for k in range(N)]
    os.makedirs(os.path.dirname(cache), exist_ok=True); pickle.dump([str(x) for x in s], open(cache, 'wb'))
    return s


def bconv(Ns=(100, 150, 200, 300, 400, 600), xs=(0.2, 0.25, 0.3)):
    """b_N from -log h / (k xi_N)^beta with the 2nd-order law, at fixed x = k/N; and the a_N(L) constant."""
    beff = lambda b, x: b + b ** 2 * beta ** 2 / (2 * (LM - 1)) * x ** (beta - 1)
    for N in Ns:
        s = slog_coeffs(N); xi = mp.mpf(N) ** (1 / beta - 1)
        out = []
        for x in xs:
            k = int(round(x * N)); h = -LM * k * localP(s, k, 6)
            # log branch: continue from k = N/10 upward
            lg = mp.log(-LM * (N // 10) * localP(s, N // 10, 6))
            for kk in range(N // 10 + 1, k + 1):
                l2 = mp.log(-LM * kk * localP(s, kk, 6))
                while l2.imag - lg.imag > mp.pi: l2 -= 2j * mp.pi
                while l2.imag - lg.imag < -mp.pi: l2 += 2j * mp.pi
                lg = l2
            r = -lg / (k * xi) ** beta
            out.append(mp.findroot(lambda bb: beff(bb, mp.mpf(k) / N) - r, r))
        Ca = peval(s, LM) - (1 / (2j * mp.pi) - 1 / LM) * mp.log(N)
        print(f'N={N:3d}  b at x = {xs}: ' + '  '.join(mp.nstr(v, 6) for v in out) + f'   a_N(L) - slope log N = {mp.nstr(Ca, 7)}', flush=True)

if __name__ == '__main__':
    import sys
    {'profile': profile, 'scaling': scaling, 'collapse': collapse, 'coeff': coeff_profile, 'big': big, 'wkb': wkb, 'bconv': bconv}.get((sys.argv[1:] or ['main'])[0], main)()
