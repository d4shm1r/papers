r"""
halfiterate_selection.py -- how much do the real-variable shape properties of
construction.tex Section 6 pin down a smooth solution of f(f(x)) = e^x ?  2026-09-14.

PARAMETRISATION (construction.tex Thm 4.1).  Every smooth solution g has a smooth Abel
coordinate A_g, and A_g o tet = tau is an increasing map with tau(s+1) = tau(s)+1, i.e.
tau = id + theta with theta 1-periodic.  Hence

        g = tet o rho o slog,        rho = tau^{-1} o (tau + 1/2),

and theta = 0 is Kneser's rung.  Every solution's value at 0 is g(0) = tet(tau^{-1}(tau(-1) + 1/2)).

WHAT IS MEASURED.  For each shape property P in
    convex        (f'' > 0 on R)
    schwarz       (Sf < 0 on R, equivalently -1/2 < Sf < 0)
    logconcave    ((log f')' strictly decreasing; implies both of the above)
the script maximises and minimises g(0) over trigonometric theta of degree J subject to P,
checked on (-inf, U].  The check covers the whole left half-line exactly: every x <= g^{-1}(U)
is g^{-1}(u) for a grid point u in (a, U], and its (f', k, Sf) come from those at u by the
pre-image laws of construction.tex (6.3), (6.5):
        f'(x) = g(u)/g'(u),  k(x) = 1 - f'(x) k(u),  Sf(x) = -1/2 - f'(x)^2 Sf(u).

The inner approximation of the feasible range grows with J, so these are LOWER bounds on how
far P lets g(0) move from kappa(0).  NUMERICS: grid checks on a finite range, not proofs.
"""
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import minimize

import os
TAB = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tet_table.npz')   # built by make_tet_table.py


class TetQ:
    """tet, tet', tet'', S_tet from base-interval splines plus the exact recurrences."""

    def __init__(self, path=TAB):
        d = np.load(path)
        m = (d['t'] >= -0.62) & (d['t'] <= 0.62)
        self.sp = [CubicSpline(d['t'][m], d[k][m]) for k in ('F', 'F1', 'F2', 'S')]

    def __call__(self, t):
        t = np.asarray(t, dtype=float)
        bad = ~np.isfinite(t) | (t < -1.95) | (t > 3.6)
        t = np.where(bad, 0.0, t)
        n = np.where(t > 0.5, np.ceil(t - 0.5), 0.0)
        n = np.where(t < -0.5, np.floor(t + 0.5), n)
        r = t - n
        F, F1, F2, S = (sp(r) for sp in self.sp)
        for _ in range(int(np.abs(n).max()) if n.size else 0):
            up, dn = n > 0, n < 0
            if up.any():
                S[up] = S[up] - 0.5 * F1[up] ** 2
                e = np.exp(F[up])
                F2[up] = e * (F1[up] ** 2 + F2[up]); F1[up] = e * F1[up]; F[up] = e
                n[up] -= 1
            if dn.any():
                S[dn] = S[dn] + 0.5 * (F1[dn] / F[dn]) ** 2
                q = F1[dn] / F[dn]
                F2[dn] = F2[dn] / F[dn] - q ** 2; F1[dn] = q; F[dn] = np.log(F[dn])
                n[dn] += 1
        return tuple(np.where(bad, np.nan, v) for v in (F, F1, F2, S))


TQ = TetQ()
TWO_PI = 2 * np.pi


def theta_derivs(s, c):
    """theta and three derivatives; c = [alpha_1, beta_1, ..., alpha_J, beta_J]."""
    th = np.zeros_like(s); d1 = np.zeros_like(s); d2 = np.zeros_like(s); d3 = np.zeros_like(s)
    for j in range(len(c) // 2):
        w = TWO_PI * (j + 1)
        al, be = c[2 * j], c[2 * j + 1]
        sn, cs = np.sin(w * s), np.cos(w * s)
        th += al * sn + be * cs
        d1 += w * (al * cs - be * sn)
        d2 += -w**2 * (al * sn + be * cs)
        d3 += -w**3 * (al * cs - be * sn)
    return th, d1, d2, d3


def tau_inv(s, c):
    t = np.asarray(s, dtype=float).copy()
    for _ in range(60):
        th, d1, _, _ = theta_derivs(t, c)
        step = (t + th - s) / (1 + d1)
        t -= step
        if np.abs(step).max() < 1e-15:
            break
    return t


def solution(c, s_grid):
    """(u, g, g', k, Sf) at the points u with A_g(u) = s + theta(0), and g(0).

    A_g = tau o slog sends 0 to tau(-1) = -1 + theta(0) and a to -3/2 + theta(0), so the grid is
    anchored at theta(0); forgetting this makes a 1/2-periodic theta look like a new solution."""
    s0 = theta_derivs(np.array([0.0]), c)[0][0]
    s_grid = s_grid + s0
    t = tau_inv(s_grid, c)
    rho = tau_inv(s_grid + 0.5, c)
    _, t1, t2, t3 = theta_derivs(t, c)
    _, r1, r2, r3 = theta_derivs(rho, c)
    tp_t, tp_r = 1 + t1, 1 + r1
    S_tau_t = t3 / tp_t - 1.5 * (t2 / tp_t) ** 2
    S_tau_r = r3 / tp_r - 1.5 * (r2 / tp_r) ** 2
    rp = tp_t / tp_r
    rpp = (t2 - r2 * rp ** 2) / tp_r
    S_rho = S_tau_t - S_tau_r * rp ** 2
    F_t, F1_t, F2_t, S_t = TQ(t)
    F_r, F1_r, F2_r, S_r = TQ(rho)
    u = F_t
    g = F_r
    g1 = F1_r * rp / F1_t
    k = ((F2_r / F1_r) * rp + rpp / rp - F2_t / F1_t) / F1_t
    Sg = (S_r * rp ** 2 + S_rho - S_t) / F1_t ** 2
    g0 = TQ(tau_inv(np.array([-0.5 + s0]), c))[0][0]
    return u, g, g1, k, Sg, g0


S_GRID = np.concatenate([-1.5 + np.logspace(-5, -0.3, 300), np.linspace(-1.0, 2.4, 3700)[1:]])


def margins(c, prop):
    u, g, g1, k, Sg, g0 = solution(c, S_GRID)
    d = g / g1                          # f' at the pre-image x = g^{-1}(u)
    km = 1 - d * k
    Sm = -0.5 - d ** 2 * Sg
    out = []
    if prop in ('convex', 'all'):
        out += [km, k]
    if prop in ('schwarz', 'all'):
        out += [-Sm, -Sg]
    if prop in ('logconcave', 'all'):
        kpm, kp = Sm + 0.5 * km ** 2, Sg + 0.5 * k ** 2
        out += [-kpm / np.abs(km * (1 - km)), -kp / np.abs(k * (1 - k))]
    _, d1, _, _ = theta_derivs(np.linspace(0, 1, 400), c)
    out += [1 + d1 - 0.05]
    return np.concatenate(out), g0


def safe_margins(c, prop):
    with np.errstate(all='ignore'):
        m, g0 = margins(c, prop)
    m = np.where(np.isfinite(m), m, -1.0)
    return m, (g0 if np.isfinite(g0) else 0.4985632879)


def extreme(prop, J, sign, eps=1e-4, box=0.08):
    c0 = np.zeros(2 * J)
    cons = {'type': 'ineq', 'fun': lambda c: safe_margins(c, prop)[0] - eps}
    res = minimize(lambda c: sign * safe_margins(c, prop)[1], c0, method='SLSQP',
                   bounds=[(-box, box)] * (2 * J), constraints=[cons],
                   options={'maxiter': 200, 'ftol': 1e-12})
    m, g0 = safe_margins(res.x, prop)
    return g0, m.min(), res


def main():
    m, g0 = margins(np.zeros(2), 'all')
    print(f"Kneser (theta = 0): g(0) = {g0:.12f}, min margin over all properties = {m.min():.4f}")
    k0 = g0
    for prop in ('convex', 'schwarz', 'logconcave'):
        for J in (1, 2, 4):
            lo, mlo, rlo = extreme(prop, J, +1)
            hi, mhi, rhi = extreme(prop, J, -1)
            print(f"{prop:10s} J={J}:  g(0) in [{lo:.6f}, {hi:.6f}]   "
                  f"(kappa {k0:.6f};  width {hi - lo:.2e};  min margins {mlo:.1e}, {mhi:.1e})")


if __name__ == "__main__":
    main()


def scaled(v):
    J = len(v) // 2
    return v / np.repeat(np.arange(1, J + 1) ** 3, 2)


def extreme_chain(prop, Jmax, sign, eps=1e-4, box=0.15):
    """Warm-started over J = 1..Jmax in 1/j^3-scaled coordinates; every accepted point feasible."""
    v = np.zeros(0)
    best = []
    for J in range(1, Jmax + 1):
        v0 = np.concatenate([v, [0.0, 0.0]])
        cons = {'type': 'ineq', 'fun': lambda w: safe_margins(scaled(w), prop)[0] - eps}
        res = minimize(lambda w: sign * safe_margins(scaled(w), prop)[1], v0, method='SLSQP',
                       bounds=[(-box, box)] * (2 * J), constraints=[cons],
                       options={'maxiter': 400, 'ftol': 1e-13})
        m, g0 = safe_margins(scaled(res.x), prop)
        g_prev = safe_margins(scaled(v0), prop)[1]
        if m.min() >= 0 and sign * g0 <= sign * g_prev:
            v = res.x
        else:
            v = v0                                  # keep the last feasible, better point
        m, g0 = safe_margins(scaled(v), prop)
        best.append((J, g0, m.min(), np.abs(v).max() > box - 1e-3))
    return best, scaled(v)


FINE = np.concatenate([-1.5 + np.logspace(-7, -0.3, 2000), np.linspace(-1.0, 2.45, 40000)[1:]])


def fine_margin(c, prop, grid=FINE):
    with np.errstate(all='ignore'):
        u, g, g1, k, Sg, g0 = solution(c, grid)
        d = g / g1; km = 1 - d * k; Sm = -0.5 - d ** 2 * Sg
        parts = []
        if prop in ('convex', 'all'):
            parts += [km, k]
        if prop in ('schwarz', 'all'):
            parts += [-Sm, -Sg]
        if prop in ('logconcave', 'all'):
            parts += [-(Sm + 0.5 * km ** 2) / np.abs(km * (1 - km)), -(Sg + 0.5 * k ** 2) / np.abs(k * (1 - k))]
        m = np.concatenate(parts)
    tp = 1 + theta_derivs(np.linspace(0, 1, 2001), c)[1]
    m = np.where(np.isfinite(m), m, -1.0)
    return min(m.min(), tp.min() - 0.05), g0


def verified_extreme(prop, Jmax, sign, robust=5e-4):
    """Optimise, then shrink theta towards 0 until the 42000-point margin is >= robust."""
    _, c = extreme_chain(prop, Jmax, sign, eps=robust)
    a, b = 0.0, 1.0
    if fine_margin(c, prop)[0] >= robust:
        a = 1.0
    else:
        for _ in range(40):
            mid = 0.5 * (a + b)
            if fine_margin(mid * c, prop)[0] >= robust:
                a = mid
            else:
                b = mid
    m, g0 = fine_margin(a * c, prop)
    return g0, m, a, a * c


def study(Jmax=4):
    kappa = solution(np.zeros(2), np.array([-1.0]))[5]
    print(f"kappa(0) = {kappa:.10f};  Kneser fine margins: " +
          ", ".join(f"{p} {fine_margin(np.zeros(2), p)[0]:.4f}" for p in ('convex', 'schwarz', 'logconcave')))
    out = {}
    for prop in ('convex', 'schwarz', 'logconcave'):
        lo = verified_extreme(prop, Jmax, +1)
        hi = verified_extreme(prop, Jmax, -1)
        out[prop] = (lo, hi)
        print(f"{prop:10s}: verified g(0) in [{lo[0]:.6f}, {hi[0]:.6f}]  width {hi[0]-lo[0]:.3e}  "
              f"(fine margins {lo[1]:.1e}, {hi[1]:.1e}; shrink {lo[2]:.3f}, {hi[2]:.3f})")
    return out


CORE = FINE[FINE <= 1.0]


def core_and_far(c, prop):
    return fine_margin(c, prop, CORE)[0], fine_margin(c, prop, FINE)[0]


def verified_extreme2(prop, Jmax, sign, robust=5e-4):
    """Optimise on the working grid; accept the largest shrink lambda with core margin >= robust
    and whole-fine-grid margin >= 0 (the far range is covered by the asymptotic dominance argument)."""
    _, c = extreme_chain(prop, Jmax, sign, eps=robust)
    ok = lambda lam: (lambda cm, fm: cm >= robust and fm >= 0)(*core_and_far(lam * c, prop))
    a = 1.0 if ok(1.0) else 0.0
    if a == 0.0:
        b = 1.0
        for _ in range(40):
            mid = 0.5 * (a + b)
            a, b = (mid, b) if ok(mid) else (a, mid)
    cm, fm = core_and_far(a * c, prop)
    return fine_margin(a * c, prop)[1], cm, fm, a, a * c
