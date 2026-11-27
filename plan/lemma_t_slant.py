"""Lemma T by a slanted chord (2026-11-24). Double precision, NOT rigorous.

Frame: f(z) = b^z, g = Log/lam, L principal fixed point, y = arg L = lam*Im L.  Lemma G (LEMMA-P-GATE §10): for every
x* > 0 the segment Gamma = [x*, L] is a fundamental arc, f(C) misses C.  The tile is bounded by Gamma (left), f(Gamma)
(right) and the seam [x*, b^{x*}) on R.  The puncture class {0, 1, b, b^b, ...} meets [x*, b^{x*}) exactly at 1 when
0 < x* < 1, at every base: entry index 1, no transition.

Band (CollarArg, slanted): chi(f z) = lam L chi(z), so arg chi turns by y across the tile.  Near L, on Gamma,
arg chi -> theta0 = arg(x* - L).  Renormalised u = (arg(chi e^{-i theta0}))/y must lie in (-1/2, 3/2) (kappa < y/2);
margin = min(min u + 1/2, 3/2 - max u).  For x* = Re L, Gamma is the vertical chord and this is entry_band_renorm.py's test.

Sampled: Gamma, f(Gamma), seam left [x*, 1-delta], seam right [1+delta, b^{x*}), semicircle |z-1| = delta; a corner disc of
radius corner*|L - x*| at L is left out (the corner is a theorem, exists_corner_arg, for the vertical chord; owed here).
Usage: python3 lemma_t_slant.py            (the sweep below)
"""
import numpy as np, mpmath as mp, sys
mp.mp.dps = 30


def principal_L(lam):
    for k in (0, -1, 1):
        L = -mp.lambertw(-lam, k) / lam
        if L.imag < 0: L = mp.conj(L)
        if 0 < lam * L.imag < mp.pi and abs(mp.e ** (lam * L) - L) < 1e-20: return L


def chi(z, lam, L, rstop):
    mu = 1 / (lam * L); g2 = -1 / (2 * lam * L * L); c2 = g2 / (mu - mu * mu)
    w = z.astype(complex).copy(); k = 0
    while True:
        v = w - L
        if np.max(np.abs(v)) < rstop: break
        w = np.log(w) / lam; k += 1
        if k > 3_000_000: raise RuntimeError("no convergence")
    v = w - L
    return np.exp(-k * np.log(mu)) * (v + c2 * v * v), k


def test(b, xs, npts=400, rel_delta=0.25, corner=0.03, verbose=True, lam=None):
    """Band test on the boundary of the slanted tile. arg chi is unwrapped CONTINUOUSLY around the boundary loop
    L -> Gamma -> x* -> seamL -> semicircle -> seamR -> b^{x*} -> f(Gamma) -> L, anchored at u = 0 at the L-end of Gamma
    (np.angle alone wraps once y > 2pi/3).  Check: u on f(Gamma) = u on Gamma + 1 (chi(fz) = lam L chi(z))."""
    lam = float(mp.log(b)) if lam is None else float(lam)
    LN = principal_L(mp.mpf(lam)); L = complex(LN); y = float(mp.arg(LN))
    bx = float(mp.e ** (mp.mpf(lam) * xs))
    room = min(1 - xs, bx - 1)
    if room <= 0: return None
    delta = rel_delta * room
    d = L - xs; th0 = np.angle(xs - L)
    t = np.linspace(0, 1, npts); eps = 1e-9 * L.imag
    gam = xs + (t * (1 - corner)) * d + 1j * eps * (1 - t)          # x* -> near L
    loop = [("Gamma", gam[::-1]),                                    # near L -> x*
            ("seamL", np.linspace(xs, 1 - delta, npts) + 1j * eps),
            ("semi", 1 + delta * np.exp(1j * np.linspace(np.pi - 1e-6, 1e-6, npts))),
            ("seamR", np.linspace(1 + delta, bx, npts) + 1j * eps),
            ("fGamma", np.exp(lam * gam))]                           # b^{x*} -> near L
    rstop = 0.01 * y ** 1.5 * abs(L)
    out, prev = {}, 0.0
    for name, z in loop:
        c, k = chi(z, lam, L, rstop)
        a = np.unwrap(np.angle(c * np.exp(-1j * th0)))
        a += 2 * np.pi * np.round((prev - a[0]) / (2 * np.pi))       # continue from the previous piece
        prev = a[-1]; out[name] = a / y
    fg_check = float(np.max(np.abs(out["fGamma"] - (out["Gamma"][::-1] + 1))))
    umin = min(v.min() for v in out.values()); umax = max(v.max() for v in out.values())
    marg = min(umin + 0.5, 1.5 - umax)
    if verbose:
        print(f"  lam={lam:<10.5g} b={b if b else float('nan'):<9.6g} x*={xs:<9.4g} room={room:.3f}  u in [{umin:+.3f},{umax:+.3f}]  "
              f"margin={marg:+.3f}  |u_fG - u_G - 1|={fg_check:.1e}  "
              + " ".join(f"{k}:[{v.min():+.2f},{v.max():+.2f}]" for k, v in out.items()), flush=True)
    return marg, room


def x_balanced(b):
    """x* with 1 - x* = b^x* - 1: the puncture in the middle of its interval."""
    return float(mp.findroot(lambda x: 1 - x - (mp.mpf(b) ** x - 1), 0.5))


if __name__ == "__main__":
    beta1 = 1.88394; beta0 = float(mp.e ** (mp.pi / 2))
    print("calibration: vertical chord x* = Re L (window, n = 1)")
    for b in (2.3, 3.0, 4.5):
        LN = principal_L(mp.log(b)); test(b, float(LN.real))
    print("slanted chords near beta_1 = 1.88394 and beta_0 = e^{pi/2} = %.5f, and off the window" % beta0)
    for b in (1.8, 1.86, beta1, 1.9, 2.3, float(mp.e), 4.75, beta0, 20.0, 100.0):
        for xs in sorted({0.5, round(x_balanced(b), 4), 0.9, 0.95}):
            test(b, xs)
    print("high bases (lam = ln b), feet near ln2/lam")
    for lam in (10.0, 62.535, 1e3, 1e6, 1e9, 1.99551e11):
        for xs in (0.5 * np.log(2) / lam, np.log(2) / lam, 2 * np.log(2) / lam):
            test(0, xs, lam=lam)
