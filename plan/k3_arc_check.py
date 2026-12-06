#!/usr/bin/env python3
"""Problem 1, K = 3 test (2026-12-05): is the segment [x*, q] a separated fundamental arc for
    f(z) = e^z + c2 e^{2z} + c3 e^{3z},  c2, c3 >= 0 ?
LEMMA-P-GATE §11 (Lemma G', the conditions AS1-AS4), compendium §8 "The test case". Companion of sep_arc_check.py (K = 2).

With u = e^z, f = P(u) = u + c2 u^2 + c3 u^3. The inverse branch g(w) = Log U(w), U(w) the root of P(u) = w in the component U0 of
{Im P > 0} adjacent to the positive real axis.

Class remark (by hand). If c2^2 < 3 c3, P' > 0 on all of R, so {Im P > 0} contains a strip just above the whole real axis; that
component reaches infinity in the two sectors arg u in (0, pi/3) and (2pi/3, pi), so P maps it onto H with degree 2, and the critical
point of P in H lies in it. No inverse branch g : H -> H with D3 exists, and f is NOT in the class. So the K = 3 family of the class is
    c2^2 >= 3 c3,   parametrised here as c3 = s c2^2 / 3, 0 < s <= 1.
(s = 1: P(u) = ((1 + c u)^3 - 1)/(3c), U(w) = ((1 + 3cw)^{1/3} - 1)/c, used as a check of the continuation.)
In particular e^z + c e^{3z} (c2 = 0) is not in the class.

Tests, for each (c2, s) and each x*:
  q        fixed point of f in H, continued in c2 from L = 0.318 + 1.337i, checked as the fixed point of g (g(q) = q via continuation);
  (a)      Im G(t) > 0 on [0,1), G = (g(w_t) - x*)/d          [g Gamma inside, integrated form of AS2]
  (b)      Im F(t) < 0 on [0,1), F = (f(w_t) - x*)/d          [f Gamma beyond l, integrated form of AS1]
  AS1-AS3  pointwise: arg f'(w_t), arg f'(g w_t), arg f(w_t) in (0, pi) for t in (0, 1]  (reported as min arg / t)
  AS4      g(f(w_t)) = w_t (continuation along f(Gamma))
  grid     f(C) ∩ C = ∅ and C ⊂ B0 (B0 = component of {Im f > 0} touching the real axis, by flood fill) on a grid of C
  y, disc  y = Im Log f'(q) < pi; |Log f'(q) - pi i| <= pi
Double precision (margins are O(1e-2) or larger); q refined in mpmath.
NOTE: the AS4 check (continuation of g along f(Gamma)) is meaningful only where AS3 holds: if f(Gamma) dips below R the continuation
leaves the branch g and still returns w_t. Where AS3 fails, Gamma ⊄ B0 is detected by the grid test (Im f < 0 on C).

RESULT (2026-12-05; s in {0.05, .25, .5, .75, .9, 1}, c2 in {1e-3, ..., 1e4} (11 values), x*/|q| in {0.05, 0.3, 1, 2, 10} and |Re q|):
  q: continued from L in c2; g(q) = q on the branch to 1e-15 in all 66 cases. Im q from 1.337 (c2 -> 0) down to ~1.0 (c2 = 1e4):
     Im q > pi/3 in 48 of 66 cases, so the termwise sign argument fails there.
  y = Im Log f'(q) from 1.339 to 2.992 < pi; disc |Log f'(q) - pi i| <= pi in every case.
  Line criterion and AS1-AS3 pointwise: hold in 65 of 66 cases for every x* tested, with min (a) = 0.0109, min AS2 = 0.0189;
     AS1 and AS3 margins (min arg / t) >= 1.34. The sign comes from the sum, not termwise.
  The exception is large x*: (c2, s) = (1e3, 0.05), x* = 10|q|: (b) = -21.6, AS1 fails (the cubic term dominates where t Im q
     passes pi/3). Grid test there: f(C) ∩ C = ∅ and C ⊂ B0 (1.4e6 points), so the segment is still separated but Lemma G' does
     not apply. x* = 20|q|: AS3 fails, Gamma leaves B0 (Im f < 0 on a patch of C near Re 0..3, Im 1.05..1.13): the segment is NOT
     a fundamental arc. Scan `--probe` (s in {.005, ..., .1}, c2 in {30, ..., 1e5}, x*/|q| in {3, 10, 20}): line criterion fails
     in 44 of 105 cases, all with x* >= 3|q| (and s <= 0.1). For x* in {0.05, 0.3, 1}|q| and |Re q| it holds everywhere: 192 further cases,
     s in {.001, .005, .01, .02, .05, .1}, c2 in {30, ..., 1e6}, no failure of (a), (b), AS1-AS3 (min (a) = 0.0037, min (b) = 0.835).
     This differs from K = 2 (Thm 11.1: AS1, AS3, AS4 for EVERY x* > 0). For K = 3 the choice of x* matters.
  Monotonicity (`--mono`): for x* in {0.05, 0.3, 1}|q| and |Re q|, arg f'(w_t) and arg f(w_t) increase in t in all 66 cases
     (min d/dt 0.85 and 0.63). So on that range AS1 <=> y < pi and AS3 holds since arg f(q) = arg q. It fails for x* = 10|q|.
     arg f'(g(w_t)) is not monotone (min d/dt -0.07 at x* = 0.05|q|) but stays positive.
  Grid test (s in {.05, .5, 1}, 7 values of c2, x*/|q| in {.05, 1, 10}; 4.4e4-1.1e5 points each): f-hits 0, off-B0 0, opening of
     C at q = y to 3e-4.
  Class: c2^2 >= 3 c3 (above). In the class, P' = 3 c3 (u - u1)(u - u2), u1 <= u2 < 0, so
     arg f'(w) = arg u + arg(u - u1) + arg(u - u2), each of the last two in (0, arg u).
"""
import sys
import numpy as np
import mpmath as mp
from matplotlib.path import Path
from scipy import ndimage

mp.mp.dps = 30


class Fam:
    def __init__(self, c2, s):
        self.c2 = float(c2)
        self.c3 = s * self.c2 ** 2 / 3.0
        self.s = s

    def P(self, u):
        return u + self.c2 * u * u + self.c3 * u ** 3

    def dP(self, u):
        return 1 + 2 * self.c2 * u + 3 * self.c3 * u * u

    def f(self, z):
        return self.P(np.exp(z))

    def fp(self, z):
        u = np.exp(z)
        return u * self.dP(u)

    def U_real(self, x):
        """Positive real root of P(u) = x, x > 0 (P increasing on (0, inf))."""
        r = np.roots([self.c3, self.c2, 1.0, -x]) if self.c3 > 0 else np.roots([self.c2, 1.0, -x]) if self.c2 > 0 else np.array([x])
        r = r[np.abs(r.imag) < 1e-9 * max(1, abs(x))].real
        r = r[r > 0]
        assert len(r) == 1, (x, r)
        return complex(r[0])

    def newton(self, u, w, it=60):
        for _ in range(it):
            du = (self.P(u) - w) / self.dP(u)
            u = u - du
            if abs(du) < 1e-15 * (1 + abs(u)):
                return u, True
        return u, abs(self.P(u) - w) < 1e-11 * (1 + abs(w))

    def g_path(self, ws):
        """g along a path ws (ws[0] real > 0), by continuation of the root U in U0. Returns g(ws)."""
        u = self.U_real(ws[0].real)
        out = np.empty(len(ws), complex)
        out[0] = np.log(u)
        for k in range(1, len(ws)):
            u = self._step(u, ws[k - 1], ws[k], 0)
            out[k] = np.log(u)
        return out

    def _step(self, u, w0, w1, depth):
        """Continue the root from w0 to w1, bisecting if Newton jumps."""
        un, ok = self.newton(u + (w1 - w0) / self.dP(u), w1)
        if ok and abs(un - u) < 0.2 * (abs(u) + 1e-3) or depth > 40:
            assert ok, (w0, w1)
            return un
        wm = (w0 + w1) / 2
        um = self._step(u, w0, wm, depth + 1)
        return self._step(um, wm, w1, depth + 1)


def find_q(fam, q0):
    c2, c3 = mp.mpf(fam.c2), mp.mpf(fam.c3)
    F = lambda z: mp.exp(z) + c2 * mp.exp(2 * z) + c3 * mp.exp(3 * z) - z
    return complex(mp.findroot(F, mp.mpc(q0)))


def q_continued(s, c_targets):
    """q along increasing c2 (fixed s), from L at c2 = 0."""
    qs = {}
    q = complex(mp.findroot(lambda z: mp.exp(z) - z, mp.mpc(0.3, 1.3)))
    cgrid = np.unique(np.concatenate([np.logspace(-6, np.log10(max(c_targets)), 400), c_targets]))
    for c in cgrid:
        q = find_q(Fam(c, s), q)
        if np.any(np.isclose(c, c_targets, rtol=1e-12)):
            qs[float(c)] = q
    return qs


def line_test(fam, q, xs, n=800):
    d = q - xs
    ts = np.concatenate([np.arange(1, n) / n, 1 - 10.0 ** -np.arange(4, 12)])
    ts.sort()
    tt = np.concatenate([[0.0], ts, [1.0]])
    W = xs + tt * d
    gW = fam.g_path(W)
    end_err = abs(gW[-1] - q)                      # g(q) = q on this branch
    gW, Wi = gW[1:-1], W[1:-1]
    G = (gW - xs) / d
    F = (fam.f(Wi) - xs) / d
    a = np.min(G.imag / (1 - ts))
    b = np.min(-F.imag / (1 - ts))
    as1 = np.min(np.angle(fam.fp(Wi)) / ts)
    as2 = np.min(np.angle(fam.fp(gW)) / ts)
    as3 = np.min(np.angle(fam.f(Wi)) / ts)
    # AS4: g(f(w_t)) = w_t, by continuation along f(Gamma) from f(x*) (real)
    fW = fam.f(W[:-1])
    fW[0] = fW[0].real
    as4 = np.max(np.abs(fam.g_path(fW) - W[:-1]))
    return dict(a=a, b=b, as1=as1, as2=as2, as3=as3, as4=as4, end=end_err)


def grid_test(fam, q, xs, n=700):
    """Grid test of f(C) ∩ C = ∅ and C ⊂ B0; also the opening of C at q."""
    t = 1 - np.exp(-np.linspace(0, 30, 3000))
    t[0] = 0.0
    G = xs + t * (q - xs)
    gG = fam.g_path(G)
    J = np.concatenate([np.linspace(gG[0].real, xs, 400) + 0j, G, gG[::-1]])
    path = Path(np.c_[J.real, J.imag])
    x0, x1 = J.real.min() - 1, J.real.max() + 1
    X, Y = np.meshgrid(np.linspace(x0, x1, n), np.linspace(1e-4, np.pi - 1e-4, n))
    Z = X + 1j * Y
    FZ = fam.f(Z)
    lab, _ = ndimage.label(FZ.imag > 0)
    b0_labels = set(np.unique(lab[0][lab[0] > 0]))
    B0 = np.isin(lab, list(b0_labels))
    inC = path.contains_points(np.c_[Z.real.ravel(), Z.imag.ravel()]).reshape(Z.shape)
    hit = inC & path.contains_points(np.c_[FZ.real.ravel(), FZ.imag.ravel()]).reshape(Z.shape)
    off = inC & ~B0
    k = len(G) - 300
    opening = -np.angle((gG[k] - q) / (G[k] - q))
    return int(inC.sum()), int(hit.sum()), int(off.sum()), float(opening)


def main(quick=False):
    S = [0.05, 0.25, 0.5, 0.75, 0.9, 1.0]
    C = [1e-3, 1e-2, 0.1, 0.3, 1.0, 3.0, 10.0, 30.0, 100.0, 1e3, 1e4] if not quick else [0.1, 1.0, 10.0]
    XR = [0.05, 0.3, 1.0, 2.0, 10.0]
    worst = {}
    fails = []
    rows = []
    # s = 1 check: the continued root agrees with the closed form U(w) = ((1+3cw)^{1/3} - 1)/c
    fam = Fam(2.0, 1.0)
    w = np.linspace(1, 1 + 3j, 50)
    w[0] = 1.0
    closed = np.log(((1 + 3 * 2.0 * w) ** (1 / 3) - 1) / 2.0)
    print('s = 1 closed-form check, max |g_cont - g_closed| =', f'{np.max(np.abs(fam.g_path(w) - closed)):.1e}')
    print(f'{"c2":>7} {"s":>5} {"q":>24} {"Imq>pi/3":>8} {"y":>6} {"disc":>5} | min over x*: (a) (b) AS1 AS2 AS3 | AS4 g(q)-q')
    for s in S:
        qs = q_continued(s, np.array(C))
        for c in C:
            fam = Fam(c, s)
            q = qs[float(c)]
            ell = np.log(fam.fp(q))
            y = ell.imag
            disc = abs(ell - 1j * np.pi) <= np.pi
            xlist = [xr * abs(q) for xr in XR] + ([abs(q.real)] if q.real < 0 else [])
            res = []
            for xs in xlist:
                r = line_test(fam, q, xs)
                res.append(r)
                ok = r['a'] > 0 and r['b'] > 0 and r['as4'] < 1e-8 and r['end'] < 1e-8
                if not ok:
                    fails.append((c, s, xs / abs(q), {k: float(v) for k, v in r.items()}))
            mn = {k: min(r[k] for r in res) for k in ['a', 'b', 'as1', 'as2', 'as3']}
            mx = {k: max(r[k] for r in res) for k in ['as4', 'end']}
            for k, v in mn.items():
                worst[k] = min(worst.get(k, np.inf), v)
            rows.append((c, s, q, y, disc, mn, mx))
            print(f'{c:7.0e} {s:5.2f} {q.real:11.6f}{q.imag:+11.6f}i {str(q.imag > np.pi / 3):>8} {y:6.3f} {str(disc):>5} | '
                  f'{mn["a"]:.3g} {mn["b"]:.3g} {mn["as1"]:.3g} {mn["as2"]:.3g} {mn["as3"]:.3g} | {mx["as4"]:.0e} {mx["end"]:.0e}',
                  flush=True)
    print('\nline criterion (a), (b), AS4, g(q) = q fails:', fails if fails else 'none')
    print('worst margins over all cases:', {k: f'{v:.3g}' for k, v in worst.items()})
    neg = [(c, s) for (c, s, q, y, disc, mn, mx) in rows if min(mn['as1'], mn['as2'], mn['as3']) <= 0]
    print('cases where some pointwise AS1-AS3 fails for some x*:', neg if neg else 'none')
    print('\n--- direct grid test (f(C) ∩ C, C ⊂ B0, opening at q vs y) ---')
    for s in ([0.25, 1.0] if quick else [0.05, 0.5, 1.0]):
        qs = q_continued(s, np.array(C))
        for c in (C if quick else [1e-2, 0.3, 1.0, 3.0, 10.0, 100.0, 1e4]):
            fam = Fam(c, s)
            q = qs[float(c)]
            y = np.log(fam.fp(q)).imag
            out = []
            for xr in [0.05, 1.0, 10.0]:
                npts, hit, off, op = grid_test(fam, q, xr * abs(q))
                out.append(f'{xr}: {npts} pts, f-hits {hit}, off-B0 {off}, opening {op:.4f}')
            print(f'c2={c:g} s={s} y={y:.4f}:', ' | '.join(out), flush=True)


def mono(xrs=(0.05, 0.3, 1.0)):
    """min over cases of d/dt of arg f'(w_t), arg f(w_t), arg f'(g w_t) (positive = increasing)."""
    C = [1e-3, 1e-2, 0.1, 0.3, 1.0, 3.0, 10.0, 30.0, 100.0, 1e3, 1e4]
    worst = {}
    for s in [0.05, 0.25, 0.5, 0.75, 0.9, 1.0]:
        qs = q_continued(s, np.array(C))
        for c in C:
            fam, q = Fam(c, s), qs[c]
            for xs in [r * abs(q) for r in xrs] + ([abs(q.real)] if q.real < 0 else []):
                t = np.linspace(0, 1, 4001)
                W = xs + t * (q - xs)
                gW = fam.g_path(W)
                for name, z in (("arg f'", fam.fp(W)), ('arg f', fam.f(W)), ("arg f'(g)", fam.fp(gW))):
                    dmin = np.min(np.diff(np.unwrap(np.angle(z)))) * 4000
                    if dmin < worst.get(name, (np.inf,))[0]:
                        worst[name] = (dmin, c, s, xs / abs(q))
    print('min d/dt (value, c2, s, x*/|q|):', worst)


def probe():
    """Large x*: where the line criterion fails, for small s and large c2."""
    bad, n = [], 0
    for s in [0.005, 0.01, 0.02, 0.05, 0.1]:
        C = np.array([30., 100., 300., 1e3, 3e3, 1e4, 1e5])
        qs = q_continued(s, C)
        for c in C:
            for xr in (3, 10, 20):
                r = line_test(Fam(c, s), qs[c], xr * abs(qs[c]))
                n += 1
                if r['b'] <= 0 or r['a'] <= 0:
                    bad.append((s, c, xr, round(r['a'], 4), float(f"{r['b']:.3g}")))
    print(f'line-criterion failures ({len(bad)} of {n}):', bad)


if __name__ == '__main__':
    if '--mono' in sys.argv:
        mono()
        mono(xrs=(10.0,))
    elif '--probe' in sys.argv:
        probe()
    else:
        main(quick='--quick' in sys.argv)
