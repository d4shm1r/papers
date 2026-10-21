r"""
kneser_halfiterate_shape.py -- the SHAPE of Kneser's half-iterate f, f(f(x)) = e^x.
2026-08-31.  Builds on kneser_value_at_zero.py (which derives tet from scratch).

f(x) := tet(tet^{-1}(x) + 1/2),  tet = Kneser's F: F(z+1)=exp F(z), F(0)=1, real on R.

Everything below is computed, not quoted.  The exact-value column comes from the fact
that the half-iterate's orbit of 1 is exactly tet on the HALF-integers:

        f^{(n)}(1) = tet(n/2),      f(tet(t)) = tet(t + 1/2).

Structural facts proved on paper and CHECKED here (they are what the numbers must obey):

  (S1) f has no real fixed point: f(x)=x would force e^x = f(f(x)) = x.  So f(x)-x has
       one sign; it is + at 0, hence  x < f(x)  for ALL real x.
  (S2) e^x - f(x) = f(f(x)) - f(x) > 0 by (S1) applied at f(x).  So  x < f(x) < e^x.
  (S3) tet^{-1} maps R onto (-2, +inf), so f maps R onto (tet(-3/2), +inf) and
       a := tet(-3/2) = log kappa(0) = -0.6960247... is a HORIZONTAL ASYMPTOTE at -inf.
       f(a) = tet(-1) = 0 exactly.
  (S4) f(a+g) = f'(a) g + O(g^2) with f(x) -> a, so  f(x) - a ~ e^x / f'(a)  at -inf,
       and differentiating f(f)=e^x at a gives the exact identity  f'(0) f'(a) = kappa(0).

REDUCTION.  tet, tet' and tet'' are taken from the Cauchy solve on the base window
|t| <= 1/2 (derivatives by a Cauchy circle of radius 0.1, 64 nodes) and pushed by the
functional equation, which differentiates in closed form:

        F(t+1) = e^{F(t)} :  F'(t+1) = F(t+1) F'(t),   F''(t+1) = F(t+1)(F'(t)^2 + F''(t))
        F(t-1) = log F(t) :  F'(t-1) = F'(t)/F(t),     F''(t-1) = F''(t)/F(t) - (F'(t)/F(t))^2

Downward recursion is legal on all of (-2, inf): t < -1/2 needs F(t+1) > 0, i.e. t > -2,
and it bottoms out after at most two steps.  Upward it is unconditional.
"""
import sys
import numpy as np
from kneser_value_at_zero import solve, normalise

CIRC_R, CIRC_N = 0.1, 64
CHUNK = 2048


class Tet:
    """tet, tet', tet'' on (-2, inf) from the Cauchy solve."""

    def __init__(self, **kw):
        S, h = solve(**kw)
        self.s, self.S, self.h = *normalise(S, h)[:1], S, h
        th = 2j * np.pi * np.arange(CIRC_N) / CIRC_N
        self.ring = CIRC_R * np.exp(th)
        self.dec = np.exp(-np.outer(np.arange(3), th))          # e^{-i k theta}

    def _base(self, t):
        """(F, F', F'') for t in [-1/2, 1/2], by Cauchy differentiation."""
        t = np.atleast_1d(np.asarray(t, dtype=float))
        Z = (self.s + t[:, None] + self.ring[None, :]).ravel()
        out = np.empty(Z.size, dtype=complex)
        for i in range(0, Z.size, CHUNK):                       # keeps the kernel blocks
            out[i:i + CHUNK] = self.S.eval_at(self.h, Z[i:i + CHUNK])   # O(100 MB)
        vals = out.reshape(-1, CIRC_N)
        c = np.einsum('ij,kj->ik', vals, self.dec) / CIRC_N
        return (c[:, 0].real,
                (c[:, 1] / CIRC_R).real,
                (2 * c[:, 2] / CIRC_R ** 2).real)

    def __call__(self, t):
        """(F, F', F'') at any real t > -2, vectorised."""
        t = np.atleast_1d(np.asarray(t, dtype=float))
        if np.any(t <= -2 + 1e-13):
            raise ValueError("tet is -inf at t = -2")
        n = np.where(t > 0.5, np.ceil(t - 0.5), 0.0)            # steps to take upward
        n = np.where(t < -0.5, np.floor(t + 0.5), n)            # (negative) downward
        r = t - n
        F, F1, F2 = self._base(r)
        for _ in range(int(np.abs(n).max()) if len(n) else 0):
            up, dn = n > 0, n < 0
            if up.any():
                e = np.exp(F[up])
                F2[up] = e * (F1[up] ** 2 + F2[up]); F1[up] = e * F1[up]; F[up] = e
                n[up] -= 1
            if dn.any():
                q = F1[dn] / F[dn]
                F2[dn] = F2[dn] / F[dn] - q ** 2; F1[dn] = q; F[dn] = np.log(F[dn])
                n[dn] += 1
        return F, F1, F2

    def inv(self, x):
        """tet^{-1} on R, Newton from a monotone bracket."""
        x = np.atleast_1d(np.asarray(x, dtype=float))
        y, k = x.astype(float).copy(), np.zeros_like(x, dtype=float)
        for _ in range(64):                                     # log down into [k0, t5]
            m = y > 1.6464
            if not m.any():
                break
            y[m], k[m] = np.log(y[m]), k[m] + 1
        for _ in range(64):                                     # exp up into it
            m = y < 0.4986
            if not m.any():
                break
            y[m], k[m] = np.exp(y[m]), k[m] - 1
        t = np.clip(k + (y - 1.0) / 1.1, -2 + 1e-11, 8.0)
        for _ in range(60):
            F, F1, _ = self(t)
            if np.abs(F - x).max() < 1e-13 * np.maximum(1.0, np.abs(x)).max():
                break
            step = np.clip((F - x) / F1, -0.4, 0.4)
            t = np.clip(t - step, -2 + 1e-11, 8.0)
        return t

    def half(self, x):
        """(f, f', f'') for the half-iterate f(f(x)) = e^x."""
        t = self.inv(x)
        F, F1, F2 = self(t)
        G, G1, G2 = self(t + 0.5)
        return G, G1 / F1, (G2 * F1 - G1 * F2) / F1 ** 3


def main():
    sys.stdout.reconfigure(line_buffering=True)
    np.set_printoptions(linewidth=120)
    T = Tet()
    kappa = T(-0.5)[0][0]
    a = T(-1.5)[0][0]
    print(f"kappa(0) = tet(-1/2) = {kappa:.13f}")
    print(f"a        = tet(-3/2) = {a:.13f}   = log kappa(0) ? "
          f"|diff| = {abs(a - np.log(kappa)):.2e}\n")

    print("--- sanity: f(f(x)) = e^x, and (S1)/(S2) ---")
    xs = np.array([-8., -3., -1., -0.696, 0., 0.5, 1., 2., 4., 8.])
    f, f1, f2 = T.half(xs)
    ff = T.half(f)[0]
    print(f"  max |f(f(x)) - e^x| / e^x           : {np.abs(ff / np.exp(xs) - 1).max():.2e}")
    print(f"  min over x of (f(x) - x)            : {(f - xs).min():.6f}  (S1: > 0)")
    print(f"  min over x of (e^x - f(x))          : {(np.exp(xs) - f).min():.6f}  (S2: > 0)")
    print(f"  f(a) with a = {a:.6f}          : {T.half(np.array([a]))[0][0]:.2e}  (S3: = 0)")

    print("\n--- 1. f'' : convexity ---")
    grid = np.concatenate([np.linspace(-15, -6, 46), np.linspace(-6, 6, 481),
                           np.linspace(6, 40, 341), np.linspace(40, 400, 181)])
    F, F1, F2 = T.half(grid)
    print(f"  grid {grid.size} pts on [-15, 400]:  min f'' = {F2.min():.6e} at x = "
          f"{grid[F2.argmin()]:.3f}")
    print(f"  f'' > 0 everywhere on the grid      : {bool((F2 > 0).all())}")
    print("     x        f(x)            f'(x)           f''(x)")
    for x in (-10., -4., -2., -1., a, 0., 1., 2., 4., 10., 40.):
        v, d, dd = (q[0] for q in T.half(np.array([x])))
        print(f"  {x:7.3f}  {v:15.10f}  {d:15.10f}  {dd:15.10f}")

    print("\n--- 2. f' : limits ---")
    f1a = T.half(np.array([a]))[1][0]
    f10 = T.half(np.array([0.]))[1][0]
    print(f"  f'(a) = {f1a:.12f},  f'(0) = {f10:.12f}")
    print(f"  identity f'(0) f'(a) = kappa(0)     : {f10 * f1a:.13f} vs {kappa:.13f}"
          f"   |diff| = {abs(f10 * f1a - kappa):.2e}")
    for x in (-6., -10., -14.):
        d = T.half(np.array([x]))[1][0]
        print(f"  x = {x:6.1f}:  f'(x) = {d:.6e},  f'(x) e^{{-x}} = {d * np.exp(-x):.10f}"
              f"   (-> 1/f'(a) = {1 / f1a:.10f})")
    for x in (10., 40., 100., 400.):
        d = T.half(np.array([x]))[1][0]
        print(f"  x = {x:6.1f}:  f'(x) = {d:.6e}")

    print("\n--- 3. f(x) - x ---")
    g = np.linspace(-4, 4, 1601)
    d = T.half(g)[0] - g
    i = d.argmin()
    lo, hi = g[i] - 0.01, g[i] + 0.01                            # golden-section refine
    phi = (np.sqrt(5) - 1) / 2
    for _ in range(60):
        p, q = hi - phi * (hi - lo), lo + phi * (hi - lo)
        vp, vq = (T.half(np.array([p, q]))[0] - np.array([p, q]))
        lo, hi = (lo, q) if vp < vq else (p, hi)
    xm = 0.5 * (lo + hi)
    print(f"  inf (f - x) = {float(T.half(np.array([xm]))[0][0] - xm):.10f} at x = {xm:.8f}"
          f"   (positive: no fixed point)")
    print(f"  f(x) - x at x = -15, 0, 40 : "
          f"{[float(T.half(np.array([q]))[0][0] - q) for q in (-15., 0., 40.)]}")

    print("\n--- 4. f vs e^x ---")
    for x in (2., 10., 40., 100., 400.):
        v = T.half(np.array([x]))[0][0]
        print(f"  x = {x:6.1f}:  f = {v:.6e}   log f / x = {np.log(v) / x:.6f}"
              f"   log f / log x = {np.log(v) / np.log(x):.4f}")
    for x in (-4., -10.):
        v = T.half(np.array([x]))[0][0]
        print(f"  x = {x:6.1f}:  e^x - f(x) = {np.exp(x) - v:.10f}   (-> -a = {-a:.10f})")

    print("\n--- 5. exact values: the half-integer ladder f^{(n)}(1) = tet(n/2) ---")
    for n in range(-3, 6):
        print(f"  tet({n}/2) = {T(np.array([n / 2.0]))[0][0]:.13f}")

    print("\n--- 6. smoothness: tet' > 0 on (-2, inf) => f real-analytic ---")
    tt = np.concatenate([np.linspace(-1.99, -0.5, 400), np.linspace(-0.5, 3, 400)])
    print(f"  min tet' on [-1.99, 3] = {T(tt)[1].min():.6e}  (> 0)")


if __name__ == "__main__":
    main()
