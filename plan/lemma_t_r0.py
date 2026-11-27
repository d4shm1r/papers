"""Band on R0 = half-disk cut by the line through x* and L (the region of the Lean slanted frame), 2026-11-24. NOT rigorous.
Base coordinates. Boundary loop: L -> segment -> x* -> seam [x*, 1-d] -> semicircle |z-1| = d -> seam [1+d, |L|) -> arc |z| = |L|
back up to L. u = (arg chi - theta0)/y, unwrapped along the loop, anchored at u = 0 at the L-end of the segment. The corner at L
opens from theta0 = arg(x* - L) to y - pi/2 (arc tangent): u in [0, 1 + tilt/y] there, tilt = -pi/2 - theta0.
Certificate margin (Frame.lean form, band [theta0 - kappa, y - pi/2 + kappa], width y + tilt + 2 kappa < 2y):
kappa = max(-u_min, u_max - (1 + tilt/y)) * y, margin = min((y - tilt)/2, pi/4) - kappa."""
import numpy as np, mpmath as mp, sys
sys.path.insert(0, "/home/dashmir/papers/plan")
from lemma_t_slant import principal_L, chi
mp.mp.dps = 30

def run(b, xs, delta, n=3000, r_top_rel=0.03):
    lam = float(mp.log(b)); L = complex(principal_L(mp.mpf(lam))); y = float(np.angle(L)); R = abs(L)
    th0 = np.angle(xs - L); tilt = -np.pi / 2 - th0
    g = lambda m: np.unique(np.concatenate([np.geomspace(1e-7, .5, m), 1 - np.geomspace(1e-7, .5, m)]))
    eps = 1e-10 * L.imag
    seg = (L + g(n // 2) * (xs - L))                                     # L -> x*
    seamL = xs + g(n // 4) * (1 - delta - xs) + 1j * eps
    semi = 1 + delta * np.exp(1j * np.linspace(np.pi - 1e-7, 1e-7, n // 2))
    seamR = (1 + delta) + g(n // 4) * (R * (1 - 1e-12) - 1 - delta) + 1j * eps
    arc = R * (1 - 1e-12) * np.exp(1j * (g(n // 2) * y))                 # angle 0 -> y
    loop = [("line", seg), ("seamL", seamL), ("semi", semi), ("seamR", seamR), ("arc", arc)]
    rstop = 0.01 * y ** 1.5 * R; r_top = r_top_rel * abs(L - xs)
    prev, us = 0.0, {}
    for name, z in loop:
        c, _ = chi(z, lam, L, rstop)
        a = np.unwrap(np.angle(c * np.exp(-1j * th0))); a += 2 * np.pi * np.round((prev - a[0]) / (2 * np.pi)); prev = a[-1]
        us[name] = (a / y)[np.abs(z - L) >= r_top]
    allu = np.concatenate(list(us.values()))
    top = 1 + tilt / y
    kappa = max(0, -allu.min(), allu.max() - top) * y
    marg = min((y - tilt) / 2, np.pi / 4) - kappa
    print(f"b={b:<9.6g} x*={xs:<6} y={y:.4f} tilt={tilt:.4f} delta={delta:.2g} room(P-x*)={1-xs:.3f}  u in [{allu.min():+.3f},{allu.max():+.3f}] "
          f"(corner cone [0,{top:.3f}])  kappa={kappa:.4f}  margin={marg:+.4f}  "
          + " ".join(f"{k}:[{v.min():+.2f},{v.max():+.2f}]" for k, v in us.items()), flush=True)

print("vertical check (x* = Re L) at 1.9 -> should reproduce 0.1587:")
run(1.9, float(principal_L(mp.log(1.9)).real), 2.77e-4)
for b in (1.885, 1.88394, 1.89, 1.9):
    for xs in (0.9, 0.95):
        run(b, xs, 1e-3)
for b in (4.75, 4.78, float(mp.e ** (mp.pi / 2)) - 1e-6):
    for xs in (0.33, 0.5):
        run(b, xs, 0.04)
