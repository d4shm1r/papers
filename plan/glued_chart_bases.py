r"""
glued_chart_bases.py -- 2026-11-22.  The glued fundamental-arc chart A_Gamma of f(z) = e^{lam z}, lam = ln b, at bases where
the tile (machine) route fails: below beta_1 = 1.88394 (entry index n >= 2), in the uncertified window ends (1.88394, 1.9) and
(4.75, e^{pi/2}), and above beta_0 = e^{pi/2} (n = 0).  Generalises glued_chart_compare.py (exp only).  LEMMA-P-GATE §§10, 12.

Domain: C bounded by [g x*, x*], Gamma (from x* to L) and g(Gamma); D = C ∪ conj C ∪ (g x*, x*).  Gluing: g(Gamma) ~ Gamma by f.
Two kinds of arc:
  'seg'  Gamma = [x*, L]                                (Thm 10.1; Lemma G gives the separation)
  'tile' Gamma = the arc |z| = |L| from |L| to L; then g(Gamma) = the chord Re z = Re L, and D is Kneser's tile H
         (|e^{lam z}| = e^{lam Re L} = |L| on the chord).  Same code, different domain.
Chart: strip coordinate tau = log((L-z)/(z-Lbar)); Koenigs asymptotics tau/ell at L and -tau/conj(ell) at Lbar, ell = Log(lam L);
real Fourier coefficients (conjugation symmetry); one least-squares solve; box ends pinned.  Edges in mpmath.
Arc independence is the test: the chart is unique (Cor 9.4), so every arc must give the same phi.  No Kneser/TK data enter.
Compared quantities (normalisation-free): phi(0) = A^{-1}(A(0) + 1/2) and phi(2), for the base-b half-iterate.
Run: python3 glued_chart_bases.py [b ...]        (about 15 s per base)

RESULT (2026-11-22, double precision, corner data in mpmath; arcs seg x*/|L| in {0.6, 1, 1.6} (near e^{1/e}: {0.85, 0.93, 1,
1.07, 1.15}) and the tile; X in {26, 30}).  phi_b(0) = A^{-1}(A(0) + 1/2), spread = max - min over all arcs and X:
   b        n     y       phi_b(0)            spread    note
   1.4447   283   0.011   0.62207084          3e-8      only arcs near |L| converge (glue 1e-8); x* = 0.6, 1.6 |L| glue 4e-4: parabolic, unresolved
   1.446    42    0.040   0.621782472400      2e-12     five arcs
   1.45     20    0.141   0.620900626084      3e-12     five arcs (x* in {0.6, 1.6}|L|: 1.6e-9, glue 2e-9)
   1.5      5     0.439   0.6105216246997     4e-13
   1.7      2     0.839   0.5779085217744     1.3e-11
   1.88     2     1.008   0.5564330571141     1.2e-12   just below beta_1 = 1.88394
   1.89     1     1.016   0.5553914410396     3.8e-13   uncertified window end (1.88394, 1.9)
   e        1     1.337   0.4985632879411     1.5e-12   = TK 0.49856328794111 (validation)
   4.78     1     1.569   0.4419779840690     7e-11     uncertified window end (4.75, e^{pi/2}); tile vs x*=0.6|L|: 5e-13
   4.85     0     1.573   0.4408152114272     8e-11     just above beta_0 = e^{pi/2}; tile vs 0.6|L|: 2e-13
   10       0     1.728   0.3939269895501     6e-10     tile vs 0.6|L|: 3e-12
   30       0     1.862   0.34707790896       7e-9      tile glue 1e-10; segments 3e-9..5e-8
   100      0     1.952   0.31230110971       2e-8      tile glue 1e-9;  segments 2e-8..1.5e-7
 In every case: |Im A| on the window <= 2e-14, A increasing, seam C^0 to <= 4e-8.  The spread tracks the worst gluing residual:
 wide segments at large b have tall tau-images (2.8 at b = 10), where K/X must stay small (forcing K = 180-220 at b = 10 diverged).
 The tile (Kneser's own domain) converges best for b > e^{pi/2}, although 0, the singular point of the inverse branch, lies in its
 window there (n = 0): the tile is a valid fundamental domain off the window; the obstruction to the machine route is the proof
 technique, not the geometry.  NOT CERTIFIED; consistency (arc independence = Cor 9.4) only; no independent (Cauchy/TK) reference off b = e.
"""
import sys
import numpy as np
import mpmath as mp

mp.mp.dps = 30


def L_of(lam):
    lam = mp.mpf(lam)
    if lam > 3:
        zeta = mp.mpc(-mp.log(lam), 2)
        for _ in range(400): zeta = mp.log(zeta) - mp.log(lam)
        z0 = zeta / lam
    else:
        z0 = mp.mpc(0.5, 1.2) if lam > 0.6 else mp.mpc(mp.e, 0.3)
        # continuation for lam near 1/e: iterate the inverse branch from i
        z = mp.mpc(1, 1)
        for _ in range(20000): z = mp.log(z) / lam
        z0 = z
    z = mp.findroot(lambda z: mp.exp(lam * z) - z, z0)
    assert abs(mp.exp(lam * z) - z) < mp.mpf(10) ** -25 and 0 < lam * z.imag < mp.pi
    return z


class Glued:
    def __init__(self, b, kind='seg', xs=None, K=None, X=30.0, a=None, tail=4.0, tmax=None):
        self.b = b; self.lam = lam = float(mp.log(b)); self.kind = kind
        self.lamm = mp.log(mp.mpf(b))
        self.LM = L_of(self.lamm); L = self.L = complex(self.LM); self.Lb = L.conjugate()
        self.ell = complex(mp.log(self.lamm * self.LM)); self.y = self.ell.imag
        if kind == 'tile': xs = abs(L)
        self.xs = xs; self.gx = float(mp.log(xs) / self.lamm)
        tmax = tmax or X + 4
        s_par = np.linspace(0, tmax, 4000)
        tl, tr = self.edges(s_par)
        ok = (tl.real > -X + 2) & (tr.real > -X + 2)
        ims = np.concatenate([tl.imag, tr.imag]); self.imrange = (ims.min(), ims.max())
        self.c = 0.5 * (ims.min() + ims.max()); h = 0.5 * (ims.max() - ims.min())
        self.a = a or min(0.5, 0.9 * np.pi / (2 * (h + 0.3)))
        self.K = K or int(min(140, 13.0 * X / (np.pi * h)))
        self.X = X
        self.theta_r = tr[-1].imag                       # height of Gamma at the corner L
        tl, tr = tl[ok], tr[ok]
        Bd = self.basis(tr) - self.basis(tl); rhs = 1 - (self.g(tr) - self.g(tl))
        te = np.concatenate([np.linspace(-X, -X + tail, 40), np.linspace(X - tail, X, 40)])
        hs = [self.theta_r - self.y + 0.1 * self.y, self.theta_r - self.y / 2, self.theta_r - 0.1 * self.y]
        Te = np.concatenate([te + 1j * hh for hh in hs]); De = self.dbasis(Te)
        x0 = np.array([0.5 * (self.gx + xs) + 0j])
        A = np.vstack([Bd.real, Bd.imag, De.real, De.imag, 50 * self.basis(self.tau(x0)).real])
        rh = np.concatenate([rhs.real, rhs.imag, np.zeros(2 * len(Te)), [-50 * self.g(self.tau(x0)).real[0]]])
        self.coef = np.linalg.lstsq(A, rh, rcond=None)[0]
        s2 = np.linspace(0.013, tmax - 4, 600)
        tl, tr = self.edges(s2); ok = (tl.real > -X + 2.5) & (tr.real > -X + 2.5)
        self.glue_resid = np.abs(self.alpha(tr[ok]) - self.alpha(tl[ok]) - 1).max()

    def tau(self, z): return np.log((self.L - z) / (z - self.Lb))

    def edges(self, s):
        LM = self.LM; lam = self.lamm; tl, tr = [], []
        for si in np.atleast_1d(s):
            om = mp.exp(-mp.mpf(si))
            if self.kind == 'seg':
                d = LM - mp.mpf(self.xs); w = self.xs + (1 - om) * d; Lw = om * d
            else:                                         # arc |z| = |L|, angle from 0 to arg L
                th = mp.arg(LM); w = abs(LM) * mp.exp(1j * (1 - om) * th)
                Lw = LM * (1 - mp.exp(-1j * om * th))
            tr.append(complex(mp.log(Lw / (w - mp.conj(LM)))))
            gw = mp.log(w) / lam
            tl.append(complex(mp.log((LM - gw) / (gw - mp.conj(LM)))))
        return np.array(tl), np.array(tr)

    def s(self, t):  return (1 + np.tanh(self.a * (t - 1j * self.c))) / 2
    def ds(self, t): return self.a / 2 / np.cosh(self.a * (t - 1j * self.c)) ** 2
    def g(self, t):  s = self.s(t); return t * ((1 - s) / self.ell - s / np.conj(self.ell))

    def basis(self, t):
        n = np.arange(-self.K, self.K + 1)
        B = np.exp(1j * np.pi * np.outer(t - 1j * self.c, n) / self.X)
        return np.hstack([B, (1j * (self.s(t) - 0.5))[:, None]])

    def dbasis(self, t):
        n = np.arange(-self.K, self.K + 1)
        B = (1j * np.pi * n / self.X) * np.exp(1j * np.pi * np.outer(t - 1j * self.c, n) / self.X)
        return np.hstack([B, (1j * self.ds(t))[:, None]])

    def alpha(self, t):
        t = np.atleast_1d(np.asarray(t, complex)); return self.g(t) + self.basis(t) @ self.coef

    def A_win(self, x): return self.alpha(np.array([self.tau(x + 0j)]))[0]

    def f(self, x): return np.exp(self.lam * x)
    def ginv(self, x): return np.log(x) / self.lam

    def A(self, x):
        k = 0
        while x >= self.xs: x = self.ginv(x); k += 1
        while x < self.gx: x = self.f(x); k -= 1
        return self.A_win(x).real + k

    def Ainv(self, u):
        a0 = self.A_win(self.gx).real
        n = int(np.floor(u - a0)); fr = u - n
        lo, hi = self.gx, self.xs
        for _ in range(100):
            mid = 0.5 * (lo + hi)
            if self.A_win(mid).real < fr: lo = mid
            else: hi = mid
        x = 0.5 * (lo + hi)
        for _ in range(n): x = self.f(x)
        for _ in range(-n): x = self.ginv(x)
        return x

    def phi(self, x): return self.Ainv(self.A(x) + 0.5)

    def checks(self):
        xw = np.linspace(self.gx, self.xs, 201)[1:-1]
        Aw = np.array([self.A_win(x) for x in xw])
        return dict(imA=np.abs(Aw.imag).max(), mono=bool(np.all(np.diff(Aw.real) > 0)),
                    seam=abs(self.A_win(self.xs - 1e-9).real - self.A_win(self.gx).real - 1))


def entry_index(b):
    lam = mp.log(b); L = L_of(lam); Q = lam * L                       # normal form F(z) = a e^z, a = lam: tile [Re Q, |Q|)
    a = lam; x = mp.mpf(0); lo, hi = Q.real, abs(Q)
    for n in range(0, 100000):
        if lo <= x < hi: return n
        x = a * mp.exp(x)
    return None


def run(b, arcs):
    L = complex(L_of(mp.log(b)))
    print(f'\nb = {b}  ln b = {float(mp.log(b)):.6f}  L = {L:.8f}  y = Im ell = {float(mp.im(mp.log(mp.log(b) * L_of(mp.log(b))))):.5f}'
          f'  entry index n = {entry_index(b)}')
    res = []
    for kind, xr in arcs:
        for X in [26.0, 30.0]:
            try:
                ch = Glued(b, kind, None if kind == 'tile' else xr * abs(L), X=X)
            except AssertionError as e:
                print('   ', kind, xr, 'failed', e); continue
            c = ch.checks()
            p0, p2 = ch.phi(0.0), ch.phi(2.0)
            res.append((kind, xr, X, p0, p2))
            lab = 'tile' if kind == 'tile' else f'seg x*={xr}|L|'
            print(f'   {lab:<16} X={X:.0f} K={ch.K} a={ch.a:.2f} [{ch.gx:.4f},{ch.xs:.4f})  glue {ch.glue_resid:.1e}  '
                  f'|ImA| {c["imA"]:.0e}  incr {c["mono"]}  seam {c["seam"]:.0e}  phi(0)={p0:.13f}  phi(2)={p2:.12f}')
    p0s = np.array([r[3] for r in res]); p2s = np.array([r[4] for r in res])
    print(f'   spread over arcs and X: phi(0) {p0s.max() - p0s.min():.1e}   phi(2) {p2s.max() - p2s.min():.1e}')
    return res


def main():
    bases = [float(v) for v in sys.argv[1:]] or [np.e, 1.89, 1.88, 1.7, 1.5, 4.78, 4.85, 10.0]
    arcs = [('seg', 0.6), ('seg', 1.0), ('seg', 1.6), ('tile', None)]
    for b in bases:
        run(b, arcs)


if __name__ == '__main__':
    main()
