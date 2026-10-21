r"""
certify_regular_nonreal.py -- a rigorous enclosure of the boundary values g_b(1/2 + i0) of the two
regular half-iterates of exp at L (construction.tex, Prop. "regular"), b = +sqrt(L), -sqrt(L).
2026-09-14.

WHAT IS PROVED.  Both enclosures exclude the real axis, so neither regular half-iterate is real at
x = 1/2.  construction.tex uses this to show that no solution real on R satisfies (H) with L in
Omega.

THE CHAIN, with every step an explicit disc D(c, r) = {|z - c| <= r}:
  z_1 = log(1/2) < 0,  z_2 = log|z_1| + i pi  (the boundary value from the upper half-plane),
  z_{j+1} = Log z_j   (principal; every disc stays inside the upper half-plane),
  chi(z_2) = L^n chi~(z_{n+2} - L),     G_b(1/2) = Psi(b L^2 chi(z_2)) = exp^N( Psi(b L^2 chi(z_2) / L^N) ).

TWO ANALYTIC BOUNDS (derived in the docstrings of koenigs_K and psi_disc, not quoted):
  (K) phi(v) := Log(L+v) - L = log(1 + v/L).  On |v| <= r with rho = r/|L| < 1,
      |phi(v) - v/L| <= rho^2 / (2(1-rho)) ,  |phi(v)| <= q r,  q = 1/|L| + rho/(2(1-rho)) ,
      and if q^2 |L| < 1 the Koenigs function chi~ = lim L^m phi^m satisfies
      |chi~(v) - v| <= K |v|^2,  K = 1 / (2 |L| (1-rho) (1 - q^2 |L|)) .
  (P) Psi(u) = L + psi~(u), psi~ the local inverse of chi~; for |u| + 3K|u|^2 <= r/2, K|u| <= 1/5,
      psi~(u) lies in D(u, 3K|u|^2)  (Brouwer on v -> u - (chi~(v) - v), plus univalence of chi~).

DISC RULES:  exp D(c,r) in D(e^c, |e^c| (e^r - 1));   Log D(c,r) in D(Log c, -log(1 - r/|c|))
when the disc lies in the open upper half-plane (no branch cut met).  Centres are computed in
mpmath at DPS digits and every radius is padded by PAD per operation, which dominates rounding
at that precision -- rigorous up to that (standard) padding convention.
"""
from mpmath import mp, mpf, mpc, exp, log, sqrt, pi, lambertw, fabs, nstr

mp.dps = 80
PAD = mpf(10) ** -60


def fixed_point():
    L = -lambertw(-1, -1)
    L = mpc(L.real, fabs(L.imag))
    for _ in range(5):                                   # polish: L = e^L
        L = L - (exp(L) - L) / (exp(L) - 1)
    assert fabs(exp(L) - L) < mpf(10) ** -70
    return L


L = fixed_point()
AL = abs(L)


def koenigs_K(r):
    """(K): phi(v) = log(1 + v/L); |log(1+u) - u| <= |u|^2/(2(1-|u|)) for |u| < 1.
    With |v| <= r, rho = r/|L|:  |phi(v)| <= r/|L| + rho^2/(2(1-rho)) = q r.
    chi~_m = L^m phi^m, chi~_{m+1} - chi~_m = L^{m+1} E(v_m), |v_m| <= q^m |v|,
    |E(v_m)| <= |v_m|^2 / (2 |L|^2 (1-rho)), so the increments are
    <= |L|^{m-1} q^{2m} |v|^2 / (2(1-rho)) and sum to K |v|^2 when q^2 |L| < 1."""
    rho = r / AL
    q = 1 / AL + rho / (2 * (1 - rho))
    assert q < 1 and q * q * AL < 1
    return 1 / (2 * AL * (1 - rho) * (1 - q * q * AL)), q


def d_exp(c, r):
    e = exp(c)
    return e, abs(e) * (exp(r) - 1) + PAD


def d_log(c, r):
    assert c.imag > r, "disc must lie in the upper half-plane"
    return log(c), -log(1 - r / abs(c)) + PAD


def d_mul(c1, r1, c2, r2):
    return c1 * c2, abs(c1) * r2 + abs(c2) * r1 + r1 * r2 + PAD


def psi_disc(u, K, r):
    """(P): v = psi~(u) solves v = u - (chi~(v) - v).  On D(u, 3K|u|^2) the right side stays in
    the disc when K|u| <= 1/5, since K(|u| + 3K|u|^2)^2 <= K|u|^2 (1 + 3/5)^2 < 3K|u|^2; Brouwer
    gives a solution there, and it is THE local inverse because chi~ is univalent on |v| <= r/2
    (|chi~'(v) - 1| <= K r^2 / (r/2) = 2K r < 1 by Cauchy's estimate on discs of radius r/2 inside
    |v| <= r), and the solution satisfies |v| <= |u| + 3K|u|^2 <= r/2."""
    au = abs(u)
    assert au + 3 * K * au * au <= r / 2 and K * au <= mpf(1) / 5 and 2 * K * r < 1
    return L + u, 3 * K * au * au + PAD


def certify(sign):
    b = sign * sqrt(L)
    # boundary chain: exact to rounding for the first two steps
    c, rad = log(mpf(1) / 2), PAD                        # z_1 < 0
    c, rad = mpc(log(-c), pi), PAD + rad / abs(c)        # z_2 = log|z_1| + i pi
    n = 0
    r_target = mpf(10) ** -14
    while abs(c - L) > r_target / 2:
        c, rad = d_log(c, rad)
        n += 1
        assert n < 400
    v, vrad = c - L, rad
    r = abs(v) + vrad
    K, q = koenigs_K(mpf(10) ** -13)
    assert r <= mpf(10) ** -13
    # chi(z_2) = L^n chi~(v),  chi~(v) in D(v, K r^2 + vrad)
    chi_c, chi_r = v, K * r * r + vrad
    Ln = L ** (n + 2)
    w_c, w_r = d_mul(b * Ln, PAD, chi_c, chi_r)          # w = b L^2 chi(z_2)
    # Psi(w) = exp^N(Psi(w / L^N)):  choose N so that |w/L^N| is tiny
    N = 0
    while abs(w_c) / AL ** N > mpf(10) ** -20:
        N += 1
    u_c, u_r = w_c / L ** N, w_r / AL ** N + PAD
    # Psi on the disc D(u_c, u_r):  Psi(u) in D(L + u, 3K|u|^2), and |Psi(u) - Psi(u_c)| <= 2 u_r
    # (psi~ is 2-Lipschitz there by the same Cauchy estimate), so
    p_c, p_r = psi_disc(u_c, K, mpf(10) ** -13)
    p_r = p_r + 3 * K * (abs(u_c) + u_r) ** 2 + 2 * u_r
    for _ in range(N):
        p_c, p_r = d_exp(p_c, p_r)
    return n, N, p_c, p_r


if __name__ == "__main__":
    print(f"L = {nstr(L, 25)},  |L| = {nstr(AL, 12)}")
    for sign, name in ((1, "+sqrt(L)"), (-1, "-sqrt(L)")):
        n, N, c, r = certify(sign)
        verdict = "EXCLUDES the real axis" if abs(c.imag) > r else "does NOT exclude the real axis"
        print(f"b = {name}:  log steps n = {n}, exp steps N = {N}")
        print(f"   G_b(1/2) in D({nstr(c, 20)}, {nstr(r, 3)})   |Im| - r = {nstr(abs(c.imag) - r, 6)}  -> {verdict}")
