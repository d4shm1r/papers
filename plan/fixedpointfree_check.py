#!/usr/bin/env python3
"""Problem 10(a) test (2026-12-05): fractional iterates of a map with no complex fixed point.

Test map: f(z) = z + e^z (real entire, increasing on R, f(z) = z has no solution in C).
Under v = e^z it is conjugate to G(v) = v e^v, which has a parabolic fixed point at v = 0
(G(v) = v + v^2 + v^3/2 + ...). So z = -oo is a fixed point "at infinity".

Canonical candidate: the regular (Ecalle / Szekeres) iteration at that parabolic point, i.e. the
Fatou coordinate of G on its repelling axis v > 0, reached through backward orbits
W^n(v) -> 0 (W = Lambert W = G^{-1}):
    alpha(v) = lim_n [ Phi_N(W^n v) + n ],   Phi_N(v) = -1/v + (1/2) log v + sum_{k<=N} c_k v^k.
Checks:
  (1) the coefficients c_k (exact rationals) and their Gevrey-1 growth (Borel singularities at 2 pi i Z);
  (2) alpha is independent of n and N (convergence);
  (3) half-iterate h = alpha^{-1}(alpha + 1/2), in z-coordinates, satisfies h(h(x)) = x + e^x on R;
  (4) Szekeres vector field X = 1/alpha' has X(v)/v^2 -> 1 (C^1 at the end, X'(0) = 0), while the
      dressed Abel function alpha + eps sin(2 pi alpha) gives X' that keeps oscillating as v -> 0
      (not C^1 at the end). So "C^1 at the end" selects alpha uniquely (Szekeres 1958 / Kopell).
"""
from fractions import Fraction
from math import factorial
import mpmath as mp

mp.mp.dps = 60
N = 24  # truncation order of the formal Fatou coordinate


def fatou_coefficients(N):
    """c_1..c_N with Phi(G v) - Phi(v) = 1 for Phi = -1/v + (1/2) log v + sum c_k v^k, G = v e^v.

    Uses log G(v) = log v + v exactly. Coefficient of v^m (m >= 2):
        sum_{k=1}^{m-1} c_k k^{m-k}/(m-k)!  =  -(-1)^m/(m+1)!
    """
    c = {}
    for m in range(2, N + 2):
        rhs = Fraction(-(-1) ** m, factorial(m + 1))
        s = sum(c[k] * Fraction(k ** (m - k), factorial(m - k)) for k in range(1, m - 1))
        c[m - 1] = (rhs - s) / (m - 1)
    return [c[k] for k in range(1, N + 1)]


C = fatou_coefficients(N)
Cmp = [mp.mpf(x.numerator) / x.denominator for x in C]


def Phi(v, n_terms=N):
    return -1 / v + mp.log(v) / 2 + sum(Cmp[k - 1] * v ** k for k in range(1, n_terms + 1))


def Phi_inv(T, n_terms=N):
    """Solve Phi(v) = T for T << 0 by v = -1/(T - (1/2)log v - sum c_k v^k) (a contraction for small v)."""
    v = -1 / T
    for _ in range(200):
        v_new = -1 / (T - mp.log(v) / 2 - sum(Cmp[k - 1] * v ** k for k in range(1, n_terms + 1)))
        if abs(v_new - v) < mp.mpf(10) ** (-mp.mp.dps + 5):
            return v_new
        v = v_new
    return v


def W(v):
    return mp.lambertw(v).real


def G(v):
    return v * mp.e ** v


def alpha(v, vstop=mp.mpf('0.004'), n_terms=N):
    n = 0
    while v > vstop:
        v = W(v)
        n += 1
    return Phi(v, n_terms) + n


def alpha_inv(s, n_terms=N):
    n = max(0, int(mp.ceil(s + 1 / mp.mpf('0.004'))) + 5)  # so that s - n is far negative
    v = Phi_inv(s - n, n_terms)
    for _ in range(n):
        v = G(v)
    return v


def f(x):
    return x + mp.e ** x


def h(x, t=mp.mpf(1) / 2):
    """Canonical f^t on R, in z-coordinates."""
    return mp.log(alpha_inv(alpha(mp.e ** x) + t))


def main():
    print("(1) first Fatou coefficients c_k:", [str(x) for x in C[:6]])
    print("    Gevrey-1 root test (|c_k|/(k-1)!)^(1/k) -> 1/(2 pi) = %.5f:" % (1 / (2 * mp.pi)))
    for k in (8, 12, 16, 20, 24):
        r = (abs(Cmp[k - 1]) / mp.factorial(k - 1)) ** (mp.mpf(1) / k)
        print("     k=%2d  %.5f   c_k = %s" % (k, r, mp.nstr(Cmp[k - 1], 5)))

    print("(2) convergence of alpha(1) in the stopping point and in N:")
    for vstop, nt in (('0.01', 16), ('0.004', 16), ('0.004', 24), ('0.002', 24)):
        print("     vstop=%s N=%d  alpha(1) = %s" % (vstop, nt, mp.nstr(alpha(mp.mpf(1), mp.mpf(vstop), nt), 30)))

    print("(3) half-iterate h of f(z) = z + e^z on R; residual |h(h(x)) - f(x)|:")
    for x in (-20, -8, -3, -1, 0, 1, 2, 3):
        x = mp.mpf(x)
        hx = h(x)
        print("     x=%3s  h(x) = %s   resid = %s" % (mp.nstr(x, 3), mp.nstr(hx, 20), mp.nstr(abs(h(hx) - f(x)), 3)))
    print("     monotone/real: h'(0) ~", mp.nstr(mp.diff(h, 0), 15))

    print("(4) Szekeres field X = 1/alpha' near the end v -> 0:")
    eps = mp.mpf('0.01')

    def X(v):
        return 1 / mp.diff(alpha, v)

    def Xt(v):  # dressed Abel function alpha + eps sin(2 pi alpha)
        a = alpha(v)
        return 1 / (mp.diff(alpha, v) * (1 + 2 * mp.pi * eps * mp.cos(2 * mp.pi * a)))

    for v in ('0.02', '0.01', '0.005'):
        v = mp.mpf(v)
        print("     v=%s  X/v^2 = %s   X'(v) = %s" % (v, mp.nstr(X(v) / v ** 2, 12), mp.nstr(mp.diff(X, v), 8)))
    print("     dressed (eps = 0.01): X~'(v) at points v spread over one alpha-period:")
    for v0 in (mp.mpf('0.01'), mp.mpf('0.001')):
        vals = []
        for j in range(8):
            v = Phi_inv(Phi(v0) + mp.mpf(j) / 8)  # step alpha by 1/8 near v0
            d = mp.diff(Xt, v)
            vals.append(d)
            print("       v=%s  X~'(v) = %s" % (mp.nstr(v, 10), mp.nstr(d, 6)))
        print("     v0=%s: spread of X~' over one period = %s  (2 x 4 pi^2 eps = %.3f; does not shrink as v -> 0)"
              % (v0, mp.nstr(max(vals) - min(vals), 4), float(8 * mp.pi ** 2 * eps)))


if __name__ == "__main__":
    main()
