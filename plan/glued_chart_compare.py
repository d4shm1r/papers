r"""
glued_chart_compare.py -- 2026-11-22.  The glued fundamental-arc chart A_Gamma of exp (LEMMA-P-GATE §9 Step 4, §10)
computed numerically and compared with Kneser's chart.

Domain: D = C ∪ (g x*, x*) ∪ conj C, with C bounded by [log x*, x*], Gamma = [x*, L] and log(Gamma).  Gluing: the
left edge log(Gamma) ∪ conj is identified with the right edge Gamma ∪ conj by exp; the chart must satisfy
alpha(w) = alpha(log w) + 1 for w ∈ Gamma.  Method as in ~/book/numerics/kneser_lean_window.py (strip coordinate
tau = log((L-z)/(z-Lbar)), Koenigs asymptotics tau/L and -tau/Lbar at the corners, real Fourier coefficients for
conjugation symmetry, one linear least-squares solve, box ends pinned).  Here the two edges are not circles, so
they are curves in tau; the band at each corner is (theta_r - y, theta_r), theta_r = arg(L - x*) - pi/2.

Nothing from Kneser's chart, TK or the Lean domain H enters.  Compared quantities are normalisation-free:
phi(0) = A^{-1}(A(0) + 1/2) and tet(1/2) = A^{-1}(A(1) + 1/2).

RESULT (2026-11-22, double precision; corner data in mpmath; K = 110-130 modes, |Re tau| <= 30-32, switch a = 0.45-0.5):
  x* = 1.5, 2.0, 2.5: gluing residual 1.5e-12 .. 2e-11; |Im A| on the window 2e-16; A increasing; seam 5e-11.
    phi(0)   = 0.4985632879408 / 0.4985632879413 / 0.4985632879415   TK 0.49856328794111443   |diff| <= 3.8e-13
    tet(1/2) = 1.646354233751  / 1.646354233752  / 1.646354233752    LEDGER 33b 1.64635423375119  |diff| <= 6.4e-13
  Real Abel function vs kneser_lean_window.py (Lean domain H): max |dA(x) - dA_K(x)| over x in [-3, 12] is 1.4e-12,
  1.7e-12, 1.6e-11.  So the glued chart is Kneser's chart, as Cor 9.4 predicts, for three different arcs.
  Pitfalls: (1) the tau-image of D is ~2.4 high (H: 1.34), so K/X must stay ~3.75 or the top modes reach e^{30};
  (2) e^L - L ~ 1e-16 in double precision corrupts the corner gluing once Re tau < -25: compute the edges in
  mpmath; (3) a steep switch (a >= 0.8) costs 4-6 digits; a = 0.5 is best.  NOT CERTIFIED.
Run: python3 glued_chart_compare.py        (about 2-3 min)
"""
import numpy as np
import mpmath as mp

mp.mp.dps = 30
LM = mp.findroot(lambda z: mp.exp(z) - z, mp.mpc(0.3, 1.3))
L = complex(LM)
Lb, y = L.conjugate(), L.imag
REF = {'phi0': 0.49856328794111443, 'tet_half': 1.64635423375119}   # TK Cauchy; LEDGER 33b


def tau_of(z):
    return np.log((L - z) / (z - Lb))


class GluedChart:
    def __init__(self, xs, K=300, X=40.0, a=0.8, S=None, tail=4.0):
        self.xs, self.K, self.X, self.a = xs, K, X, a
        self.gx = np.log(xs)
        d = L - xs
        self.theta_r = np.angle(d) - np.pi / 2
        # vertical centre of the tau-image of D: midpoint of its Im range (edges sampled below)
        s_par = np.linspace(0, X + 4, 6000)
        tl, tr = self.edges(s_par)
        ok = (tl.real > -X + 2) & (tr.real > -X + 2)
        ims = np.concatenate([tl.imag, tr.imag])
        self.c = 0.5 * (ims.min() + ims.max())
        self.imrange = (ims.min(), ims.max())
        assert (ims.max() - ims.min()) / 2 < np.pi / (2 * a) - 0.15, 'switch pole too close'
        tl, tr = tl[ok], tr[ok]
        Bd = self.basis(tr) - self.basis(tl)
        rhs = 1 - (self.g(tr) - self.g(tl))
        te = np.concatenate([np.linspace(-X, -X + tail, 40), np.linspace(X - tail, X, 40)])
        hs = [self.theta_r - y + 0.05, self.theta_r - y / 2, self.theta_r - 0.05]
        Te = np.concatenate([te + 1j * h for h in hs])
        De = self.dbasis(Te)
        x0 = np.array([0.5 * (self.gx + xs) + 0j])
        A = np.vstack([Bd.real, Bd.imag, De.real, De.imag, 50 * self.basis(tau_of(x0)).real])
        b = np.concatenate([rhs.real, rhs.imag, np.zeros(2 * len(Te)), [-50 * self.g(tau_of(x0)).real[0]]])
        self.coef = np.linalg.lstsq(A, b, rcond=None)[0]
        s2 = np.linspace(0.013, X - 3, 997)
        tl, tr = self.edges(s2); ok = (tl.real > -X + 2.5) & (tr.real > -X + 2.5)
        self.glue_resid = np.abs(self.alpha(tr[ok]) - self.alpha(tl[ok]) - 1).max()

    def edges(self, s):
        """Upper edges, parametrised by t = 1 - e^{-s}: right w_t = x* + t(L - x*), left log w_t.
        Computed in mpmath (30 digits, L to 30 digits): in double precision e^L - L ~ 1e-16 corrupts the
        corner data once |z - L| < 1e-12 (Re tau < -25).  Only the resulting tau values are rounded."""
        Lm = LM; d = Lm - mp.mpf(self.xs)
        tl, tr = [], []
        for si in np.atleast_1d(s):
            om = mp.exp(-mp.mpf(si)); w = self.xs + (1 - om) * d
            tr.append(complex(mp.log(om * d / (w - mp.conj(Lm)))))
            lw = mp.log(w)
            tl.append(complex(mp.log((Lm - lw) / (lw - mp.conj(Lm)))))
        return np.array(tl), np.array(tr)

    def s(self, t):  return (1 + np.tanh(self.a * (t - 1j * self.c))) / 2
    def ds(self, t): return self.a / 2 / np.cosh(self.a * (t - 1j * self.c)) ** 2
    def g(self, t):  s = self.s(t); return t * ((1 - s) / L - s / Lb)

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

    def A_win(self, x): return self.alpha(np.array([tau_of(x + 0j)]))[0]

    def A(self, x):
        k = 0
        while x >= self.xs: x = np.log(x); k += 1
        while x < self.gx: x = np.exp(x); k -= 1
        return self.A_win(x).real + k

    def Ainv(self, u):
        a0 = self.A_win(self.gx).real                     # the window's A-values are [a0, a0 + 1)
        n = int(np.floor(u - a0)); f = u - n
        lo, hi = self.gx, self.xs
        for _ in range(200):                              # bisection: robust, A increasing on the window
            mid = 0.5 * (lo + hi)
            if self.A_win(mid).real < f: lo = mid
            else: hi = mid
        x = 0.5 * (lo + hi)
        for _ in range(n): x = np.exp(x)
        for _ in range(-n): x = np.log(x)
        return x

    def phi(self, x): return self.Ainv(self.A(x) + 0.5)


def main():
    print(f'L = {L}')
    allv = []
    for xs in [1.5, 2.0, 2.5]:
        vals = []
        for K, X, a in [(110, 30.0, 0.5), (120, 32.0, 0.5), (130, 32.0, 0.45)]:
            ch = GluedChart(xs, K, X, a)
            v = dict(phi0=ch.phi(0.0), tet_half=ch.Ainv(ch.A(1.0) + 0.5), glue=ch.glue_resid)
            xw = np.linspace(ch.gx, xs, 301)[1:-1]
            v['imA'] = max(abs(ch.A_win(x).imag) for x in xw)
            Aw = np.array([ch.A_win(x).real for x in xw]); v['mono'] = np.all(np.diff(Aw) > 0)
            v['seam'] = abs(ch.A_win(xs - 1e-10).real - ch.A_win(ch.gx).real - 1)
            vals.append(v)
            print(f'  x*={xs} [g x*, x*)=[{ch.gx:.4f},{xs}) K={K} X={X:.0f} a={a}: glue {v["glue"]:.1e}  '
                  f'phi(0)={v["phi0"]:.14f}  tet(1/2)={v["tet_half"]:.13f}  |Im A|win {v["imA"]:.0e}  '
                  f'increasing {v["mono"]}  seam {v["seam"]:.0e}  Im tau-range ({ch.imrange[0]:.2f},{ch.imrange[1]:.2f})')
        allv.append((xs, vals))
    print('\n--- comparison with Kneser (TK Cauchy integral; LEDGER 33b) ---')
    for xs, vals in allv:
        b = vals[1]; sp = max(abs(v['phi0'] - b['phi0']) for v in vals)
        print(f'  x*={xs}: phi(0) {b["phi0"]:.13f} (spread {sp:.0e})  |diff| {abs(b["phi0"]-REF["phi0"]):.1e};  '
              f'tet(1/2) {b["tet_half"]:.12f}  |diff| {abs(b["tet_half"]-REF["tet_half"]):.1e}')
    print('  Szekeres phi(0) = 0.497832 and the height chart 1/2 differ from Kneser by 7e-4 and 1.4e-3.')


if __name__ == '__main__':
    main()
