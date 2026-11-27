"""The three checks owed by lemma_t_slant.py (2026-11-24). Double precision, NOT rigorous.

Frame (base coordinates f = b^z = e^{lam z}, g = Log/lam): foot x*, Gamma = [x*, L], tile T bounded by Gamma, f(Gamma) and the
seam [x*, b^{x*}); puncture P = P_k = f^k(0) with P_{k-1} < x* < P_k.

(C) Q1 for the slanted frame, punctureNonzero_cross (Q1/Cross.lean) with the tile facts it uses replaced by measured ones:
    - T is not above the line through 0 and L:     max Im(z conj L) over the boundary <= 0   (not_aboveL_of_tile)
    - the tile radius R = max |z| over the boundary   (replaces ||L|| in etaB and in M > ||L||)
    - case (a): every t in B(P, delta_a) n H has g^{k+1}(t) above the line (sampled; Lean has an explicit form for k = 1 and
      Re L > 0, printed for comparison);
    - case (b): base-coordinate form of hdb: delta * prod_{i<k} 2 lam q_{i+1} < etaB = min(1/lam, q_1 - R), q_0 = P, q_{j+1} = f(q_j),
      k minimal with q_k > M + 1/lam, M admissible: M > R, M >= 1, M^2 > (ln M/lam)^2 + (pi/lam)^2, and, when y > pi/2,
      sqrt(M^2 - (pi/lam)^2) >= (pi/lam) * |cot y| (a far-left point beyond M is above the line).
    delta = min(delta_a, delta_b, roomL/2, roomR/4)  (the FParams room conditions, generalised).
(A) corner at L: f(Gamma) stays inside the cone [theta0, theta0 + y] near L (so does the tile); K = max |chi - (z - L)|/|z - L|^2
    on the corner disc; corner deviation asin(K r_top).
(B) band at the frame's delta: boundary loop at high resolution (unwrapped), collar strips of width eta, and an interior 2D grid
    (arg chi is harmonic on T minus the half-disc, so the interior must stay inside the boundary's range).  Reported:
    u-margin = 1/2 - dev_u (units of y) and the certificate's own margin min(y/2, pi/4) - kappa, kappa = dev_u * y (radians).
"""
import numpy as np, mpmath as mp, sys
sys.path.insert(0, "/home/dashmir/papers/plan")
from lemma_t_slant import principal_L, chi

mp.mp.dps = 30


def frame(lam, xs, k):
    LN = principal_L(mp.mpf(lam)); L = complex(LN); y = float(mp.arg(LN))
    P = [0.0]
    for _ in range(k + 1): P.append(float(mp.e ** (mp.mpf(lam) * P[-1])))
    p = P[k]; bx = float(mp.e ** (mp.mpf(lam) * xs))
    assert P[k - 1] < xs < p < bx, (P, xs, bx)
    return L, y, p, bx, P


def boundary(lam, L, xs, bx, p, delta, n=4000):
    """loop: near L -> Gamma -> x* -> seam -> semicircle -> seam -> b^{x*} -> f(Gamma) -> L; geometric spacing at both ends."""
    s = np.concatenate([np.geomspace(1e-7, 0.5, n // 2), 1 - np.geomspace(1e-7, 0.5, n // 2)[::-1]])
    s = np.unique(np.clip(s, 0, 1))
    eps = 1e-10 * L.imag
    gam = xs + s * (L - xs) + 1j * eps * (1 - s)                  # x* -> L
    seamL = xs + (p - delta - xs) * np.unique(np.concatenate([np.geomspace(1e-7, .5, n // 4), 1 - np.geomspace(1e-7, .5, n // 4)])) + 1j * eps
    semi = p + delta * np.exp(1j * np.linspace(np.pi - 1e-7, 1e-7, n // 2))
    seamR = (p + delta) + (bx - p - delta) * np.unique(np.concatenate([np.geomspace(1e-7, .5, n // 4), 1 - np.geomspace(1e-7, .5, n // 4)])) + 1j * eps
    fgam = np.exp(lam * gam)
    return [("Gamma", gam[::-1]), ("seamL", seamL), ("semi", semi), ("seamR", seamR), ("fGamma", fgam)]


def above(z, L):
    return (z * np.conj(L)).imag > 0


def in_poly(z, poly):
    """even-odd test, vectorised over z."""
    x, y = z.real[:, None], z.imag[:, None]
    px, py = poly.real[None, :], poly.imag[None, :]
    qx, qy = np.roll(px, -1, axis=1), np.roll(py, -1, axis=1)
    c = ((py > y) != (qy > y)) & (x < (qx - px) * (y - py) / (qy - py + 1e-300) + px)
    return (np.count_nonzero(c, axis=1) % 2) == 1


def check_q1(lam, L, y, xs, bx, p, P, k, loop):
    Lb = np.concatenate([z for _, z in loop])
    upper = Lb[Lb.imag > 0]
    above_max = float(np.max((upper * np.conj(L)).imag)) / abs(L)
    R = float(np.max(np.abs(Lb)))
    q1 = P[k + 1]                                        # f(P_k)
    # Lean's etaB = min(1, q_1 - ||L||) in normal form uses ||t|| < q_1 - etaB for tile points t (step hrk). What hrk needs is
    # only dist(tile, {q_j : j >= 1}) >= etaB.  Both are reported; etaB' (the distance form) is the one used.
    qs = [q1]
    while qs[-1] < R + 2 / lam and len(qs) < 40: qs.append(float(np.exp(lam * qs[-1])))
    dq = min(float(np.min(np.abs(Lb - qj))) for qj in qs)
    etaB_radius = min(1 / lam, q1 - R)
    etaB = min(1 / lam, dq)
    # case (a): sample the half-disc B(p, d) for decreasing d until all g^{k+1} t are above the line
    def case_a_ok(d):
        r = d * np.sqrt(np.random.default_rng(1).random(3000)); th = np.pi * np.random.default_rng(2).random(3000)
        t = np.concatenate([p + r * np.exp(1j * th), p + d * np.exp(1j * np.linspace(1e-6, np.pi - 1e-6, 400))])
        w = t.copy()
        for _ in range(k + 1): w = np.log(w) / lam
        return bool(np.all(above(w, L)))
    da = 0.5
    while not case_a_ok(da): da /= 1.25
    da_lean = min(0.5, 2 * lam / 3) if (k == 1 and L.real > 0) else float("nan")
    # case (b)
    def adm(M):
        ok = M > R and M >= 1 and M * M > (np.log(M) / lam) ** 2 + (np.pi / lam) ** 2
        if ok and y > np.pi / 2:
            ok = np.sqrt(M * M - (np.pi / lam) ** 2) >= (np.pi / lam) * abs(1 / np.tan(y))
        return ok
    best = None
    for M in np.geomspace(max(R, 1.0) * 1.0001, max(R, 1.0) * 60, 400):
        if not adm(M): continue
        q = [p]
        while not q[-1] > M + 1 / lam:
            q.append(float(np.exp(lam * q[-1])))
            if len(q) > 60: break
        kk = len(q) - 1
        prod = float(np.prod([2 * lam * q[i + 1] for i in range(kk)]))
        db = etaB / prod if etaB > 0 else 0.0
        if best is None or db > best[0]: best = (db, M, kk)
    db, M, kk = best
    roomL, roomR = p - xs, bx - p
    delta = min(da, db, roomL / 2, roomR / 4)
    return dict(above_max=above_max, R=R, q1=q1, etaB=etaB, etaB_radius=etaB_radius, dq=dq, da=da, da_lean=da_lean, db=db, M=M, kq=kk, delta=delta,
                binding=min([("case a", da), ("case b", db), ("roomL/2", roomL / 2), ("roomR/4", roomR / 4)], key=lambda t: t[1])[0])


def check_corner(lam, L, y, xs, r_top):
    th0 = np.angle(xs - L); d = L - xs
    s = np.geomspace(1e-8, 1, 2000) * min(1.0, r_top / abs(d))      # 1 - t
    w = -lam * s * d                                                # f(L - s d) - L = L (e^w - 1), since e^{lam L} = L
    em1 = np.where(np.abs(w) < 1e-3, w + w * w / 2 + w ** 3 / 6 + w ** 4 / 24, np.exp(w) - 1)
    dev = np.angle(L * em1 * np.exp(-1j * (th0 + y)))               # < 0: inside the cone
    inside = bool(np.all(dev < 0))
    # K on the tile part of the corner disc: sector points
    rr = np.geomspace(1e-6, r_top, 60)[:, None]; aa = np.linspace(0, 1, 41)[None, :]
    z = (L + rr * np.exp(1j * (th0 + aa * y))).ravel()
    c, _ = chi(z, lam, L, 1e-3 * abs(L) * min(1, y))
    Kc = float(np.max(np.abs(c - (z - L)) / np.abs(z - L) ** 2))
    cdev = float(np.arcsin(min(1.0, Kc * r_top)))
    return dict(cone_inside=inside, cone_dev_max=float(dev.max()), K=Kc, corner_dev=cdev)


def check_band(lam, L, y, xs, bx, p, loop, eta, r_top):
    th0 = np.angle(xs - L); ctr = th0 + y / 2
    rstop = 0.01 * y ** 1.5 * abs(L)
    out, prev = {}, 0.0
    for name, z in loop:
        keep = np.abs(z - L) >= r_top
        c, _ = chi(z, lam, L, rstop)
        a = np.unwrap(np.angle(c * np.exp(-1j * th0)))
        a += 2 * np.pi * np.round((prev - a[0]) / (2 * np.pi)); prev = a[-1]
        out[name] = (a / y)[keep]
    ub = np.concatenate(list(out.values()))
    # collar strips of width eta (inner side), and an interior grid; centred branch (valid while |u - 1/2| < pi/y)
    poly = np.concatenate([z for _, z in loop])
    pts = []
    for name, z in loop:
        if name in ("Gamma", "fGamma"):
            tz = np.gradient(z); nrm = 1j * tz / np.abs(tz)
            for sgn in (1, -1):
                w = z + sgn * eta * nrm; pts.append(w)
        elif name in ("seamL", "seamR"): pts.append(z + 1j * eta)
        else: pts.append(p + (abs(z[0] - p) + eta) * np.exp(1j * np.angle(z - p)))
    col = np.concatenate(pts); col = col[in_poly(col, poly) & (np.abs(col - L) >= r_top)]
    xmin, xmax = poly.real.min(), poly.real.max(); ymax = poly.imag.max()
    X, Y = np.meshgrid(np.linspace(xmin, xmax, 160), np.linspace(1e-6, ymax, 160))
    G = (X + 1j * Y).ravel(); G = G[in_poly(G, poly) & (np.abs(G - p) > abs(loop[2][1][0] - p)) & (np.abs(G - L) >= r_top)]
    def ucent(z):
        c, _ = chi(z, lam, L, rstop); return (np.angle(c * np.exp(-1j * ctr)) + y / 2) / y
    uc, ug = ucent(col), ucent(G)
    dev_u = max(0.0, -ub.min(), ub.max() - 1, -uc.min(), uc.max() - 1)
    return dict(ub=(float(ub.min()), float(ub.max())), uc=(float(uc.min()), float(uc.max())), ug=(float(ug.min()), float(ug.max())),
                ncol=len(col), ngrid=len(G), dev_u=dev_u, margin_u=0.5 - dev_u,
                kappa=dev_u * y, margin_rad=min(y / 2, np.pi / 4) - dev_u * y,
                interior_ok=bool(ug.min() >= ub.min() - 1e-6 and ug.max() <= ub.max() + 1e-6))


def run(label, lam, xs, k, eta=1e-5, r_top_rel=0.03):
    L, y, p, bx, P = frame(lam, xs, k)
    r_top = r_top_rel * abs(L - xs)
    loop0 = boundary(lam, L, xs, bx, p, 0.25 * min(p - xs, bx - p), n=1200)
    q = check_q1(lam, L, y, xs, bx, p, P, k, loop0)
    loop = boundary(lam, L, xs, bx, p, q["delta"])
    cr = check_corner(lam, L, y, xs, r_top)
    bd = check_band(lam, L, y, xs, bx, p, loop, eta, r_top)
    print(f"{label:<26} lam={lam:<9.5g} y={y:.4f} k={k} x*={xs:<8.4g} P={p:.4f}")
    print(f"   (C) Q1: max Im(z conjL)/|L| = {q['above_max']:+.2e} ({'not above: OK' if q['above_max'] <= 0 else 'ABOVE: FAILS'});"
          f" R = {q['R']:.4f} vs |L| = {abs(L):.4f}; q1 = {q['q1']:.4f}; etaB radius form {q['etaB_radius']:+.3g}, distance form {q['etaB']:.3g}")
    print(f"       delta_a = {q['da']:.3g} (Lean k=1 explicit {q['da_lean']:.3g}); delta_b = {q['db']:.3g} (M = {q['M']:.4g}, k = {q['kq']});"
          f" frame delta = {q['delta']:.3g} [{q['binding']}]")
    print(f"   (A) corner: f(Gamma) inside the cone: {cr['cone_inside']} (max dev {cr['cone_dev_max']:+.1e} rad); K = {cr['K']:.3g};"
          f" r_top = {r_top:.3g}: corner deviation {cr['corner_dev']:.3g} rad")
    print(f"   (B) band at delta: boundary u in [{bd['ub'][0]:+.3f},{bd['ub'][1]:+.3f}], collar(eta) [{bd['uc'][0]:+.3f},{bd['uc'][1]:+.3f}] "
          f"({bd['ncol']} pts), interior [{bd['ug'][0]:+.3f},{bd['ug'][1]:+.3f}] ({bd['ngrid']} pts, inside boundary range: {bd['interior_ok']})")
    print(f"       u-margin {bd['margin_u']:+.3f}; certificate margin min(y/2, pi/4) - kappa = {bd['margin_rad']:+.4f} "
          f"(kappa = {bd['kappa']:.4f}; corner dev {'<' if cr['corner_dev'] < min(y/2, np.pi/4) - 0.02 else '>='} limit)", flush=True)
    return q, cr, bd


if __name__ == "__main__":
    ln = lambda b: float(mp.log(b))
    b19 = 1.9
    run("calibration: vertical 1.9", ln(b19), float(principal_L(mp.log(b19)).real), 1)
    for b in (1.86, 1.88394, 1.9):
        for xs in (0.9, 0.95):
            run(f"k=1 slanted b={b}", ln(b), xs, 1)
    for b in (1.85, 1.88394, 1.9):
        run(f"k=2 slanted b={b}", ln(b), 1.40, 2)
    for b in (4.75, float(mp.e ** (mp.pi / 2)), 4.9):
        for xs in (0.33, 0.5):
            run(f"k=1 slanted b={b:.5g}", ln(b), xs, 1)
    for lam in (2.0, 10.0, 62.535):
        run("k=1 slanted high", lam, float(np.log(2) / lam), 1)
