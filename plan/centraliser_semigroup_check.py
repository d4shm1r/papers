# Does the inverse branch g of b^x, as a self-map of the upper half-plane H, sit in a continuous semigroup?
# (Literature pass 2026-11-30, LITERATURE-2026-10.md §15: Mino arXiv:2611.08944; Contreras–Díaz-Madrigal–Gumenyuk
# arXiv:2610.19225.)
#
# Let tau be the DW point of g (tau = L for b = e, elliptic; tau = q real for 1 < b < eta, hyperbolic) and h the Koenigs
# function, h∘g = lambda·h.  Every continuous semigroup commuting with g has generator G = -v·h/h' for some v != 0
# (Mino Thm 3.4 elliptic, CDMG non-elliptic). G generates self-maps of H only if Im G(x) >= 0 at boundary points x.
# R := h/h' satisfies R(z) = z·(ln b)·R(g(z)). For x > 0, g(x) is real; for x < 0, g(x) = (ln|x| + i*pi)/ln b. So the
# boundary condition reduces to:  arg(v·R) stays in [0, pi] on the line Im z = pi/ln b.
# If arg R on that line covers more than pi, no v works: no continuous semigroup, so the identity is isolated in the
# centraliser of g (Mino Thm 3.4 / CDMG), and in particular no branch mu_k is admissible (Mino Thm 3.5).
import mpmath as mp

mp.mp.dps = 50


def R_factory(b, tau, lam):
    lb = mp.log(b)
    n = int(45 / (-mp.log10(abs(lam)))) + 5

    def R(z):
        p, w = mp.mpc(1), mp.mpc(z)
        for _ in range(n):
            p *= w * lb
            w = mp.log(w) / lb
        return (w - tau) * p
    return R


def arg_cover(vals):
    a = sorted(float(mp.arg(r)) for r in vals)
    gaps = [a[i + 1] - a[i] for i in range(len(a) - 1)] + [a[0] + 2 * float(mp.pi) - a[-1]]
    return 2 * float(mp.pi) - max(gaps)


def run(b, tau, lam, label):
    R = R_factory(b, tau, lam)
    y = mp.pi / mp.log(b)
    ss = ([-mp.mpf(10) ** (e / 4) for e in range(28, -9, -1)] + [mp.mpf(j) / 10 for j in range(-30, 31)]
          + [mp.mpf(10) ** (e / 4) for e in range(-8, 29)])
    vals = [R(s + 1j * y) for s in ss]
    cov = arg_cover(vals)
    print(f"{label}: arg R on Im z = pi/ln b covers {cov:.3f} rad ({cov / float(mp.pi):.3f} pi); "
          f"semigroup possible only if <= pi -> {'POSSIBLE' if cov <= float(mp.pi) else 'excluded'}")
    return R, y


if __name__ == "__main__":
    e = mp.e
    L = mp.findroot(lambda z: mp.exp(z) - z, mp.mpc(0.318, 1.337))
    R, y = run(e, L, 1 / L, "b = e   (Log, DW point L)")
    # three-point witness: 0 inside the triangle of three values => no closed half-plane contains them
    pts = [R(s + 1j * y) for s in (mp.mpf(-10), mp.mpf('0.5'), mp.mpf(100))]
    cr = lambda u, v: mp.im(mp.conj(u) * v)
    signs = [cr(pts[i], pts[(i + 1) % 3]) for i in range(3)]
    print("   witness R(-10+i pi), R(0.5+i pi), R(100+i pi):", [mp.nstr(p, 8) for p in pts],
          "| 0 strictly inside:", all(s > 0 for s in signs) or all(s < 0 for s in signs))
    for b in (mp.mpf('1.3'), mp.sqrt(2), mp.mpf('1.44')):
        lb = mp.log(b)
        q = -mp.lambertw(-lb, -1) / lb          # upper real fixed point
        run(b, q, 1 / (q * lb), f"b = {float(b):.4f} (log_b, DW point q = {float(q):.5f})")
