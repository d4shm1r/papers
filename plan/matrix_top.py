r"""
matrix_top.py -- 2026-11-24.  The top boundary of the matrix slog and the amplitude b (MATRIX-SLOG.md "The top boundary").
WKB: s_k ~ e^{-N psi(k/N)}/k, psi(x) = L x + phi(x), eikonal  psi(x psi'(x)) = psi(x) + x psi'(x)(log psi'(x) - 1).
Scaling reduction: psi = x (L + G(w)), w = b x^{beta-1};  V := psi' = L + G + (beta-1) w G'.  Then (b scales out)
     V (L + G(w V^{beta-1})) = L + G(w) + V (log V - 1),       G(w) = w + g_2 w^2 + ...           (E)
Conjecture: the top x = 1 (w = b) is where psi' blows up (the top layer s_{N-j} ~ (-lambda)^j/j! needs psi' ~ log 1/(1-x) + i pi),
so b = the dominant singularity of G / V.  This script computes the series of G and its singularity.
Run: python3 matrix_top.py

RESULT (2026-11-24).
  (E) solved as a power series (M = 50, residual 1e-11): g_2 = -0.0308-6.960i, g_3 = -85.08+0.70i, g_4 = 14.97+1338.1i, ...
    Singularity of G: g_{m-1}/g_m -> 0.0341i (m = 50), Domb-Sykes |w*| = 0.0324, direction +i.  So w* ~ 0.032i is NOT b (~0.121i):
    the real path w(x) = b x^{beta-1} spirals past w* (at x ~ 0.68, 0.4 rad off its ray) before ending at w = b.
  b_eff(x) = b G(w)/w with b = -0.0086+0.1221i (N = 600) vs measured -log h/(k xi_N)^beta:
    x = .333: -.0065+.1233i vs -.0058+.1232i;  .417: -.0046+.1257i vs -.0038+.1251i;  .5: -.0017+.1303i vs -.0014+.1285i;
    .583: +.0029+.1389i vs +.0006+.1339i;  .667: +.0134+.1551i vs +.0034+.1420i  (Pade continuation beyond the radius).
    So the universal bulk solution is confirmed to ~1e-3 for x <~ 0.45, and deviates beyond, where the rows' saddles stop
    (x > 1/|L| = 0.73 is never a saddle) and the top branch contaminates the local L-fit.
  Top layer (NUM): s_{N-j} ~ s_N (-lambda)^j / j! (real, alternating) for j <~ 0.08 N;  lambda = nu N with
    nu = .621, .550, .535, .526 (N = 200, 300, 400, 600; decreasing, limit ~ 0.51-0.52);
    top size log|s_N L^N N|/N = -.2286, -.2262, -.2261, -.2267 (N = 200..600): |s_N| ~ |L|^{-N} e^{-0.2266 N}/N.
  Row sums (N = 600): for n >= 300 the partial sums over k in (438, 540] and (540, 600] are each ~1e148 and cancel to |s_n| ~
    1e-45 .. 1e-142 (about 290 digits).  So the top is NOT a local layer: the whole region x in (1/|L|, 1] cancels the end terms
    collectively (a weighted Chebyshev / equilibrium problem).  b is fixed by that problem; not solved here.
"""
import mpmath as mp

mp.mp.dps = 50
L = mp.findroot(lambda z: mp.exp(z) - z, mp.mpc(0.3, 1.3)); beta = 2j * mp.pi / L


def mul(a, b, M):
    return [mp.fsum(a[i] * b[n - i] for i in range(n + 1)) for n in range(M + 1)]


def exp_s(a, M):            # exp of series with a[0] arbitrary
    e = [mp.mpc(0)] * (M + 1); e[0] = mp.exp(a[0])
    for n in range(1, M + 1):
        e[n] = mp.fsum(j * a[j] * e[n - j] for j in range(1, n + 1)) / n
    return e


def log1p_s(d, M):          # log(1 + d), d[0] = 0
    out = [mp.mpc(0)] * (M + 1); p = [mp.mpc(1)] + [mp.mpc(0)] * M
    for j in range(1, M + 1):
        p = mul(p, d, M)
        for n in range(M + 1): out[n] += (-1) ** (j + 1) * p[n] / j
    return out


def compose(G, S, M):       # G(w S(w)), G[0] = 0
    ws = [mp.mpc(0)] + S[:M]               # w S(w)
    out = [mp.mpc(0)] * (M + 1); p = [mp.mpc(1)] + [mp.mpc(0)] * M
    for m in range(1, M + 1):
        p = mul(p, ws, M)
        if G[m] != 0:
            for n in range(M + 1): out[n] += G[m] * p[n]
    return out


def residual(G, M):
    dG = [m * G[m] for m in range(M + 1)]                      # w G'
    V = [L + G[0]] + [G[n] + (beta - 1) * dG[n] for n in range(1, M + 1)]
    d = [mp.mpc(0)] + [V[n] / L for n in range(1, M + 1)]      # V = L (1 + d)
    lg = log1p_s(d, M)                                         # log(V/L)
    S = exp_s([(beta - 1) * L] + [(beta - 1) * lg[n] for n in range(1, M + 1)], M)   # V^{beta-1}; S[0] = e^{(beta-1)L} = 1/L
    GS = compose(G, S, M)
    lhs = mul(V, [L + GS[0]] + GS[1:], M)
    logV = [L] + lg[1:]                                        # log V = L + log(1+d)
    rhs = [L + G[0]] + G[1:]
    rhs = [rhs[n] + mul(V, [logV[0] - 1] + logV[1:], M)[n] for n in range(M + 1)]
    return [lhs[n] - rhs[n] for n in range(M + 1)]


def solve(M=30):
    G = [mp.mpc(0), mp.mpc(1)] + [mp.mpc(0)] * (M - 1)
    for m in range(2, M + 1):
        for _ in range(2):                                     # linear in g_m at order m
            R = residual(G, m)
            G[m] -= R[m] / (L ** (1 - m) - 1)
    return G


if __name__ == '__main__':
    M = 30
    G = solve(M)
    R = residual(G, M)
    print('check order-0/1 residual:', mp.nstr(R[0], 3), mp.nstr(R[1], 3), ' max residual:', mp.nstr(max(abs(r) for r in R), 3))
    for m in range(1, M + 1):
        rr = abs(G[m]) ** (-mp.mpf(1) / m) if G[m] != 0 else None
        ratio = G[m - 1] / G[m] if m > 1 else None
        print(f'g_{m:2d} = {mp.nstr(G[m], 8):>34}   |g|^(-1/m) = {mp.nstr(rr, 6):>9}   g_(m-1)/g_m = {mp.nstr(ratio, 6) if ratio else ""}')


def pade_eval(c, z, m=None):
    """Diagonal Pade of the series c at z."""
    n = len(c) - 1; m = m or n // 2; rho = mp.mpf('0.0324')           # rescale by the radius (mpmath LU: absolute threshold)
    cs = [c[j] * rho ** j for j in range(n + 1)]
    p, q = mp.pade(cs, n - m, m)
    return mp.polyval(p[::-1], z / rho) / mp.polyval(q[::-1], z / rho)


def path(b, G, xs=(0.25, 0.333, 0.417, 0.5, 0.583, 0.667, 0.75, 0.833, 0.9, 0.95, 1.0)):
    """Along x in (0,1]: w = b x^{beta-1}; b_eff = b G(w)/w (compare with -log h/(k xi_N)^beta); psi' = V(w)."""
    M = len(G) - 1
    Gs = G; dG = [m * G[m] for m in range(M + 1)]
    Vs = [L] + [G[n] + (beta - 1) * dG[n] for n in range(1, M + 1)]
    Gw = G[1:]                                                  # G(w)/w series
    for x in xs:
        w = b * mp.mpf(x) ** (beta - 1)
        print(f'  x={x:5.3f}  w={mp.nstr(w, 5):>26} |w|={float(abs(w)):.4f}  b_eff={mp.nstr(b * pade_eval(Gw, w), 6):>26}'
              f'  psi\'=V(w)={mp.nstr(pade_eval(Vs, w), 6)}')
