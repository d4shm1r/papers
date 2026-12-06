#!/usr/bin/env python3
"""Question (B_y) (LEMMA-P-GATE §20), 2026-12-06: a K = 3 map with admissible exponent and y > pi. Is there a separated fundamental arc,
once arcs may spiral into q?

Near q, in Koenigs coordinates zeta = log chi (chi(f z) = mu chi(z), mu = f'(q), l = ln|mu| + i y the forced exponent), an arc whose zeta-image
is a ray of direction delta = l (k + i) bounds, with its g-image, a strip of vertical (angular) width V(k) = |l|^2 / (y - k Re l).
Radial arcs (zeta-ray horizontal) have k = -Re l / y and V = y. Separation near q needs V < pi.
Arc tested: Gamma = [x*, z1] (straight) + spiral z = Psi(exp(zeta1 + s delta)), s >= 0, zeta1 = log chi(z1), Psi = chi^{-1} (Poincare function).
C = region bounded by [g x*, x*], Gamma, g Gamma and a rung near q (truncation at |chi| = eps); g Gamma by continuation of g along Gamma.
Checks: J = boundary of C is a simple closed curve; grid test of f(C) ∩ C and C ⊂ B0 (points within 3 eps of q excluded; there V decides);
local polar grid around q (600 log-spaced radii in [3 eps, 0.3] x 6000 angles) for f(C) ∩ C near q.
RESULT (2026-12-06), maps (c2, s) = (5.6e8, 3e-5) [y - pi = 0.0059, admissible] and (2.5e8, 8e-5) [y - pi = 0.0012, admissible];
x* = 0.05|q|, segment to t = 0.9, then the spiral, eps = 1e-4:
  radial arc (V = y > pi): J simple, global grid clean, but the local grid finds f(C) ∩ C near q: 3610 and 1101 points at |z - q| in [3e-4, 2.3e-2],
                          as the local theory predicts (overlap wedge of angle 2y - 2 pi).
  spiral arcs, V = 0.95 pi, 0.8 pi, 0.6 pi: J simple, no f-hits on the global grid (1.7-1.8e5 points of C) or the local grid (1.1-1.8e6 points), C ⊂ B0.
  So both maps have a separated fundamental arc (NUM): the y > pi obstruction is an artefact of arcs that reach q radially.
"""
import sys
import numpy as np
import mpmath as mp
from matplotlib.path import Path
from scipy import ndimage
sys.path.insert(0, '/home/dashmir/papers/plan')
from k3_arc_check import Fam, q_continued

mp.mp.dps = 40


class Map:
    def __init__(self, c2, s):
        self.fam = Fam(c2, s)
        self.c2, self.c3 = mp.mpf(c2), mp.mpf(s) * mp.mpf(c2) ** 2 / 3
        q0 = q_continued(s, np.array([c2]))[float(c2)]
        self.q = mp.findroot(lambda z: self.f(z) - z, mp.mpc(q0))
        self.mu = self.fp(self.q)
        disc = mp.sqrt(1 - mp.mpf(s))
        self.rho = [(1 + disc) / (mp.mpf(s) * c2), (1 - disc) / (mp.mpf(s) * c2)]
        u = mp.exp(self.q)
        self.y = mp.im(self.q) + sum(mp.arg(u + r) for r in self.rho)
        self.ell = mp.mpc(mp.log(abs(self.mu)), self.y)
        assert abs(mp.exp(self.ell) - self.mu) < 1e-25 * abs(self.mu)
        f2 = mp.exp(self.q) + 4 * self.c2 * mp.exp(2 * self.q) + 9 * self.c3 * mp.exp(3 * self.q)
        self.a2 = -f2 / (2 * self.mu * (self.mu - 1))      # chi(z) = (z-q) + a2 (z-q)^2 + ...

    def f(self, z):
        u = mp.exp(z)
        return u + self.c2 * u * u + self.c3 * u ** 3

    def fp(self, z):
        u = mp.exp(z)
        return u + 2 * self.c2 * u * u + 3 * self.c3 * u ** 3

    def g_near_q(self, w, u0):
        """g(w) for w in B0 near the orbit: Newton on P(U) = w from u0."""
        U = mp.mpc(u0)
        for _ in range(100):
            P = U + self.c2 * U ** 2 + self.c3 * U ** 3
            dP = 1 + 2 * self.c2 * U + 3 * self.c3 * U ** 2
            dU = (P - w) / dP
            U -= dU
            if abs(dU) < mp.mpf(10) ** (-mp.mp.dps + 8) * abs(U):
                break
        return mp.log(U), U

    def chi(self, z, u0):
        """Koenigs coordinate: chi(z) = lim mu^n chi_2(g^n z), chi_2(v) = (v-q) + a2 (v-q)^2."""
        w, U = mp.mpc(z), mp.mpc(u0)
        n = 0
        while abs(w - self.q) > mp.mpf('1e-14') and n < 200:
            w, U = self.g_near_q(w, U)
            n += 1
        h = w - self.q
        return self.mu ** n * (h + self.a2 * h * h)

    def Psi(self, t):
        """Poincare function chi^{-1}: f^n(q + tau - a2 tau^2), tau = t/mu^n small."""
        n = 0
        tau = mp.mpc(t)
        while abs(tau) > mp.mpf('1e-16'):
            tau /= self.mu
            n += 1
        z = self.q + tau - self.a2 * tau * tau
        for _ in range(n):
            z = self.f(z)
        return z


def simple_curve(J):
    """Number of proper self-intersections of the closed polyline J (vectorised segment test)."""
    A = np.c_[J.real, J.imag]
    B = np.roll(A, -1, axis=0)
    n = len(A)
    cnt = 0
    for i in range(0, n, 400):
        P1, P2 = A[i:i + 400, None, :], B[i:i + 400, None, :]
        Q1, Q2 = A[None, :, :], B[None, :, :]

        def orient(a, b, c):
            return np.sign((b[..., 0] - a[..., 0]) * (c[..., 1] - a[..., 1]) - (b[..., 1] - a[..., 1]) * (c[..., 0] - a[..., 0]))
        o1, o2 = orient(P1, P2, Q1), orient(P1, P2, Q2)
        o3, o4 = orient(Q1, Q2, P1), orient(Q1, Q2, P2)
        hit = (o1 * o2 < 0) & (o3 * o4 < 0)
        idx = np.arange(i, min(i + 400, n))[:, None]
        jdx = np.arange(n)[None, :]
        adj = (np.abs(idx - jdx) <= 1) | (np.abs(idx - jdx) >= n - 1)
        cnt += int(np.sum(hit & ~adj))
    return cnt // 2


def build(M, xs, t1, k, eps=1e-4, nseg=1500, nsp=4000):
    q = complex(M.q)
    d = q - xs
    t = np.linspace(0, t1, nseg)
    t[0] = 0.0
    seg = xs + t * d
    z1 = mp.mpc(seg[-1])
    zeta1 = mp.log(M.chi(z1, mp.exp(z1)))
    delta = M.ell * (k + 1j)
    delta /= abs(delta)
    assert mp.re(delta) < 0
    S = (mp.log(eps) - mp.re(zeta1)) / mp.re(delta)
    ss = [S * j / (nsp - 1) for j in range(nsp)]
    zetas = [zeta1 + sj * delta for sj in ss]
    spiral = np.array([complex(M.Psi(mp.exp(zt))) for zt in zetas])
    junction = abs(spiral[0] - seg[-1])
    Gam = np.concatenate([seg, spiral[1:]])
    gG = M.fam.g_path(Gam)                                   # continuation of g along Gamma from the real point x*
    psi_g = complex(M.Psi(mp.exp(zetas[-1] - M.ell)))        # consistency at the inner end
    end_err = abs(gG[-1] - psi_g)
    rung = np.array([complex(M.Psi(mp.exp(zetas[-1] - M.ell + tau * M.ell))) for tau in np.linspace(0, 1, 200)])
    J = np.concatenate([np.linspace(gG[0].real, xs, 400) + 0j, Gam, rung[::-1][1:-1], gG[::-1]])
    return J, Gam, gG, junction, end_err


def grid_test(M, J, eps, n=900):
    q = complex(M.q)
    path = Path(np.c_[J.real, J.imag])
    x0, x1 = J.real.min() - 0.5, J.real.max() + 0.5
    X, Y = np.meshgrid(np.linspace(x0, x1, n), np.linspace(1e-4, np.pi - 1e-4, n))
    Z = X + 1j * Y
    with np.errstate(all='ignore'):
        FZ = M.fam.f(Z)
    inC = path.contains_points(np.c_[Z.real.ravel(), Z.imag.ravel()]).reshape(Z.shape) & (np.abs(Z - q) > 3 * eps)
    lab, _ = ndimage.label(FZ.imag > 0)
    B0 = np.isin(lab, list(set(np.unique(lab[0][lab[0] > 0]))))
    ok = np.isfinite(FZ)
    hit = inC & ok & path.contains_points(np.c_[np.nan_to_num(FZ.real).ravel(), np.nan_to_num(FZ.imag).ravel()]).reshape(Z.shape)
    return int(inC.sum()), int(hit.sum()), int((inC & ~B0).sum()), Z[hit]


def local_test(M, J, eps, nr=600, nphi=6000, rmax=0.3):
    """Polar grid around q (log-spaced radii in [3 eps, rmax], nphi angles): points of C whose f-image lies in C."""
    q = complex(M.q)
    path = Path(np.c_[J.real, J.imag])
    r = np.exp(np.linspace(np.log(3 * eps), np.log(rmax), nr))[:, None]
    ph = np.linspace(0, 2 * np.pi, nphi, endpoint=False)[None, :]
    Z = (q + r * np.exp(1j * ph)).ravel()
    inC = path.contains_points(np.c_[Z.real, Z.imag])
    FZ = M.fam.f(Z[inC])
    hit = path.contains_points(np.c_[FZ.real, FZ.imag])
    Zh = Z[inC][hit]
    return int(inC.sum()), int(hit.sum()), (np.abs(Zh - q).min(), np.abs(Zh - q).max()) if hit.any() else None


def main():
    for c2, s in [(5.6e8, 3e-5), (2.5e8, 8e-5)]:
        M = Map(c2, s)
        ell, y, rho = M.ell, M.y, mp.re(M.ell)
        disc = abs(ell - 1j * mp.pi)
        print(f'\nmap c2 = {c2:g}, s = {s:g}: q = {mp.nstr(M.q, 10)}, l = {mp.nstr(ell, 8)}, y - pi = {mp.nstr(y - mp.pi, 4)}, '
              f'|l - pi i| - pi = {mp.nstr(disc - mp.pi, 4)}  (admissible iff <= 0)')
        kr = -rho / y
        kV = (y - abs(ell) ** 2 / mp.pi) / rho     # V(k) = pi
        print(f'  radial k = {mp.nstr(kr, 5)} (V = y = {mp.nstr(y, 5)});  V < pi iff k < {mp.nstr(kV, 5)}')
        q = complex(M.q)
        xs, t1, eps = 0.05 * abs(q), 0.9, 1e-4
        for lab, k in [('radial', kr), ('V=0.95pi', (y - abs(ell) ** 2 / (0.95 * mp.pi)) / rho),
                       ('V=0.8pi', (y - abs(ell) ** 2 / (0.8 * mp.pi)) / rho), ('V=0.6pi', (y - abs(ell) ** 2 / (0.6 * mp.pi)) / rho)]:
            V = abs(ell) ** 2 / (y - k * rho)
            J, Gam, gG, junc, end_err = build(M, xs, t1, float(k), eps)
            nint = simple_curve(J)
            npts, hits, off, Zh = grid_test(M, J, eps)
            where = (f'hits at |z-q| in [{np.abs(Zh - q).min():.2e}, {np.abs(Zh - q).max():.2e}]' if hits else '')
            lp, lh, lr = local_test(M, J, eps)
            where += f' | local polar grid: {lp} pts of C near q, f-hits {lh}' + (f' at |z-q| in [{lr[0]:.1e}, {lr[1]:.1e}]' if lr else '')
            print(f'  {lab:>9}: k = {float(k):8.4f}, V/pi = {float(V / mp.pi):.4f} | junction {junc:.1e}, g-end check {end_err:.1e}, '
                  f'self-intersections {nint} | C: {npts} pts, f-hits {hits}, off-B0 {off} {where}', flush=True)


if __name__ == '__main__':
    main()
