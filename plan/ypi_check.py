#!/usr/bin/env python3
"""y < pi for the K = 3 class (LEMMA-P-GATE §17), 2026-12-06.

y = Theta(q) = theta + sum_i arg(e^q + rho_i). With theta < pi/2 (H1), y < pi <=> Im f'(q) > 0, and Im f'(q) = 0 forces theta in (pi/3, pi/2).
With a = c2 r, b = c3 r^2, kappa = cos(theta) in (0, 1/2), r = |e^q|:
  Im f'(q) = 0                <=>  b = (1 + 4 a kappa) / (3 (1 - 4 kappa^2))
  class  b <= a^2/3            <=>  a >= a_min = 1/(1 - 2 kappa)
  Im eq. theta = r sin(theta) B, B = (2 + 2 a kappa)/3   =>  r = 3 theta / (2 sin(theta) (1 + a kappa))
  Re eq. ln r = r E, E = -(8 kappa^3 + a p)/(3 (1 - 4 kappa^2)), p = 3 - 6 kappa^2 + 8 kappa^4
  => a = G(a, kappa) := [ (3 theta/(2 sin theta)) exp( theta (8 kappa^3 + a p) / (2 sin(theta) (1 + a kappa)(1 - 4 kappa^2)) ) - 1 ] / kappa.
G is increasing in a (p - 8 kappa^4 = 3 - 6 kappa^2 > 0), so a_{n+1} = G(a_n), a_0 = a_min, gives lower bounds for every root a* >= a_min.
On the curve: c2 = a/r = 2 a sin(theta)(1 + a kappa)/(3 theta) >= a (r < 1),   s = 3 c3/c2^2 = 3b/a^2 = (1 + 4 a kappa)/((1 - 4 kappa^2) a^2),
both monotone in a (c2 increasing, s decreasing). So lower bounds on a give c2 >= c2_low and s <= s_high on the whole curve.
Part 1 (CAP, mpmath interval arithmetic): kappa in [K0, 1/2 - K1] in boxes; per box, iterate with interval G and take lower endpoints.
Part 2 (NUM): y beyond the curve: y > pi at sample maps there, and y < pi on the e^z side.
Interval arithmetic: mpmath.iv (outward rounding), arccos enclosed via monotonicity with a 1e-25 margin. CAP level, not Arb.
RESULT (2026-12-06):
  Part 1: kappa in [0.001, 0.499], 4000 boxes: every point of the curve {Im f'(z) = 0 at a fixed point, theta in (pi/3, pi/2)}
          has s <= 8.81807e-5 and c2 >= 1.62009e8. (Ends kappa < 0.001 and kappa > 0.499: by hand, LEMMA-P-GATE §17.)
  Part 2: y >= pi occurs: s = 1e-6, c2 in [1e11, 1.8e13] (max y 3.187); s = 1e-5, c2 in [3.2e9, 5.6e10]; s = 3e-5, [5.6e8, 5.6e9];
          s = 8e-5, [1.8e8, 3.2e8]; none for s >= 1e-4 up to c2 = 1e14. With the exponent in the disc (|l - pi i| <= pi) and y >= pi:
          s = 1e-5 c2 = 3.2e9; s = 3e-5 c2 = 5.6e8; s = 8e-5 c2 = 1.8e8, 3.2e8.
"""
import sys
import mpmath as mp
from mpmath import iv

iv.dps = 30
K0, K1 = mp.mpf('1e-3'), mp.mpf('1e-3')


def acos_iv(k):
    """Enclosure of arccos on the interval k (arccos is decreasing); outward margin 1e-25."""
    eps = mp.mpf('1e-25')
    with mp.workdps(40):
        return iv.mpf([mp.acos(mp.mpf(k.b)) - eps, mp.acos(mp.mpf(k.a)) + eps])


def G_iv(a, k):
    """Interval G(a, kappa) for a a point (lower bound), k an interval."""
    th = acos_iv(k)
    sn = iv.sqrt(1 - k ** 2)
    p = 3 - 6 * k ** 2 + 8 * k ** 4
    ex = th * (8 * k ** 3 + a * p) / (2 * sn * (1 + a * k) * (1 - 4 * k ** 2))
    return ((3 * th / (2 * sn)) * iv.exp(ex) - 1) / k


def box_bounds(k0, k1, iters=60):
    k = iv.mpf([k0, k1])
    a = iv.mpf(1) / (1 - 2 * iv.mpf(k0))       # a_min is increasing in kappa: its value at k0 is a lower bound on the box
    alow = mp.mpf(a.a)
    for _ in range(iters):
        nxt = G_iv(iv.mpf(alow), k)
        new = max(alow, mp.mpf(nxt.a))
        if new <= alow * (1 + mp.mpf('1e-12')):
            alow = new
            break
        alow = new
    # c2 >= a (r < 1);  s <= (1 + 4 a kappa)/((1 - 4 kappa^2) a^2) evaluated with a = alow and kappa in the box (upper endpoint)
    A = iv.mpf(alow)
    s_hi = mp.mpf(((1 + 4 * A * k) / ((1 - 4 * k ** 2) * A ** 2)).b)
    th = acos_iv(k)
    c2_lo = mp.mpf((2 * A * iv.sqrt(1 - k ** 2) * (1 + A * k) / (3 * th)).a)
    return alow, c2_lo, s_hi


def part1(nbox=4000):
    # boxes uniform in kappa on [K0, 0.5 - K1]
    lo, hi = K0, mp.mpf('0.5') - K1
    worst_s, worst_c2 = mp.mpf(0), mp.inf
    where_s = where_c2 = None
    for i in range(nbox):
        k0 = lo + (hi - lo) * i / nbox
        k1 = lo + (hi - lo) * (i + 1) / nbox
        alow, c2lo, shi = box_bounds(k0, k1)
        if shi > worst_s:
            worst_s, where_s = shi, (k0, k1, alow)
        if c2lo < worst_c2:
            worst_c2, where_c2 = c2lo, (k0, k1, alow)
    print(f'Part 1 (CAP): kappa in [{K0}, {hi}], {nbox} boxes:')
    print(f'  on the curve y = pi:  s <= {mp.nstr(worst_s, 6)}  (worst box kappa ~ {mp.nstr(where_s[0], 4)}, a >= {mp.nstr(where_s[2], 6)})')
    print(f'                         c2 >= {mp.nstr(worst_c2, 6)}  (worst box kappa ~ {mp.nstr(where_c2[0], 4)}, a >= {mp.nstr(where_c2[2], 6)})')


def part2():
    import numpy as np
    sys.path.insert(0, '/home/dashmir/papers/plan')
    from k3_arc_check import q_continued
    print('Part 2 (NUM): y = theta + sum arg(e^q + rho_i) along c2 at fixed s:')
    for s in [1e-6, 1e-5, 3e-5, 8e-5, 1e-4, 1e-3]:
        C = np.logspace(6, 14, 33)
        qs = q_continued(s, C)
        out = []
        for c in C:
            q = qs[float(c)]
            d = np.sqrt(1 - s)
            rho = np.array([(1 + d) / (s * c), (1 - d) / (s * c)])
            u = np.exp(q)
            y = q.imag + np.sum(np.angle(u + rho))
            fp = u + 2 * c * u * u + s * c * c * u ** 3
            ell = complex(np.log(abs(fp)), y)
            out.append((c, y, abs(ell - 1j * np.pi) <= np.pi))
        cross = [c for (c, y, _) in out if y >= np.pi]
        print(f'  s = {s:g}: max y = {max(o[1] for o in out):.4f};  y >= pi for c2 in '
              f'{"[%.2e, %.2e]" % (min(cross), max(cross)) if cross else "none (c2 <= 1e14)"};  '
              f'admissible (disc) with y >= pi at c2 = {[f"{c:.1e}" for (c, y, dk) in out if y >= np.pi and dk]}')


if __name__ == '__main__':
    part1()
    part2()
