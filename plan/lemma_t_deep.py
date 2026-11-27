"""Band on the puncture semicircle at the TRUE case-(b) Q1 radius for high bases (2026-11-24). NOT rigorous.
k = 1 slanted frame, foot x* = ln 2/lam, puncture 1.  delta_b = etaB/(2 lam q_1) with q_1 = e^lam, etaB = min(1/lam, dist(tile, q_j))
(M = 2, k_q = 1, as lemma_t_checks.py finds for every lam >= 2).  t = 1 + h, |h| = delta: w = g^2(t) = log(log1p(h)/lam)/lam in
mpmath (1 + h is not representable in double), chi(t) = mu^{-2} chi(w), mu = 1/(lam L); w is an ordinary point, chi(w) in double.
The semicircle is followed continuously in phi from pi to 0 and its ends are matched to seam points t = 1 -/+ 10 delta (same route);
u = (arg chi - theta0)/y as in lemma_t_slant.py, anchored by the seam value from the boundary loop at moderate distance."""
import numpy as np, mpmath as mp, sys
sys.path.insert(0, "/home/dashmir/papers/plan")
from lemma_t_slant import principal_L, chi
mp.mp.dps = 60

def u_near_puncture(lam, L, y, th0, hs):
    """continuous u along points 1 + h (h list of mp complex), via w = g^2(1+h)."""
    mu = 1 / (lam * L)
    W = np.array([complex(mp.log(mp.log1p(h) / lam) / lam) for h in hs])
    c, _ = chi(W, lam, L, 0.01 * y ** 1.5 * abs(L))
    c = c * mu ** -2
    return np.unwrap(np.angle(c * np.exp(-1j * th0))) / y

for lam in (2.0, 10.0, 62.535, 1e3, 1e6, 1e9, 1.99551e11):
    LN = principal_L(mp.mpf(lam)); L = complex(LN); y = float(mp.arg(LN))
    xs = mp.log(2) / lam; th0 = np.angle(complex(xs) - L)
    etaB = min(1 / lam, 0.5)                      # dist(tile, q_j) >= q_1 - R with q_1 = e^lam >> R ~ 2 (lemma_t_checks); 1/lam binds
    lndelta = mp.log(etaB) - mp.log(2 * lam) - lam
    delta = mp.e ** lndelta
    # path: seam left at 1 - D (moderate), down the seam to 1 - delta, semicircle pi -> 0, seam right 1 + delta -> 1 + D
    D = mp.mpf("0.05")
    left = [-(D * (delta / D) ** (mp.mpf(j) / 200)) for j in range(201)]           # h from -D to -delta (geometric)
    semi = [delta * mp.expjpi(mp.mpf(1) - mp.mpf(j) / 400) for j in range(401)]     # pi -> 0
    right = [delta * (D / delta) ** (mp.mpf(j) / 200) for j in range(201)]          # +delta -> +D
    tiny = mp.mpf(10) ** -30                         # seam points just above R, offset RELATIVE to |h| (an absolute one swamps |h| = e^-1000)
    hs = [h * (1 - 1j * tiny) for h in left] + semi + [h * (1 + 1j * tiny) for h in right]
    u = u_near_puncture(lam, L, y, th0, hs)
    # anchor: the moderate seam point 1 - D computed directly in double, continuous branch from the boundary loop of lemma_t_slant
    from lemma_t_slant import test
    import io, contextlib
    zD = np.array([complex(1 - D) + 1e-12j])
    cD, _ = chi(zD, lam, L, 0.01 * y ** 1.5 * abs(L)); uD_principal = np.angle(cD * np.exp(-1j * th0))[0] / y
    u = u - u[0] + uD_principal                    # same principal branch at 1 - D (seam values there are in (-1/2, 3/2), see lemma_t_checks)
    seg = {"seam-left": u[:201], "semicircle": u[201:602], "seam-right": u[602:]}
    print(f"lam={lam:<11.6g} y={y:.4f} delta=e^{float(lndelta):.4g}  X=ln ln(1/delta)={float(mp.log(-lndelta)):.3f}  "
          + "  ".join(f"{k}:[{v.min():+.3f},{v.max():+.3f}]" for k, v in seg.items())
          + f"   joins: {abs(u[200]-u[201]):.1e},{abs(u[601]-u[602]):.1e}   band (-1/2,3/2): {'OK' if u.min() > -0.5 and u.max() < 1.5 else 'FAILS'}  u-margin {min(u.min()+0.5, 1.5-u.max()):+.3f}", flush=True)
