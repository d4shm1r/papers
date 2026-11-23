# Separated fundamental arc for f(z) = e^z + eps e^{2z}, eps >= 0 (2026-11-22).  LEMMA-P-GATE §10 "The class", §11.
# g = inverse branch, g(w) = log u(w), u(w) = 2w/(1+sqrt(1+4 eps w)) (the root of eps u^2 + u = w with u ~ w), q = DW point
# of g in H, Gamma = [x*, q], w_t = x* + t d, d = q - x*, C = int J, J = [g x*, x*] ∪ Gamma ∪ g(Gamma),
# l = x* + R d, H0 = side of l containing 0.
# Separated arc: f(Cbar) ∩ Cbar = Gamma and opening y = Im log f'(q) < pi.  Line criterion (Lemma G):
#   (a) Im G(t) > 0 on [0,1),  G = (g(w_t) - x*)/d      [g Gamma in H0]       <- Im G' = Im g'(w_t) = -Im f'(g w_t)/|f'|^2
#   (b) Im F(t) < 0 on [0,1),  F = (f(w_t) - x*)/d      [f Gamma beyond l]    <- Im F' = Im f'(w_t)
# Pointwise sufficient conditions: (a') Im f'(g w_t) > 0, i.e. Re sqrt(1+4 eps w_t) > 1/2 (since f'(g w) = 2w - u(w));
#   (b') Im f'(w_t) = e^a sin b + 2 eps e^{2a} sin 2b > 0, true when 0 < b = t Im q < pi/2.
# Also: Gamma ⊂ B0 (g f = id on Gamma), and a direct grid test of f(C) ∩ C = ∅ and C ⊂ B0.
# RESULT (2026-11-22, 30 digits; 49 eps in [1e-6, 1e10] and eps = 0; x*/|q| in {0.05, 0.3, 1, 2, 10}; 5.5 min):
#   (a), (b) hold everywhere: min Im G/(1-t) = 0.0069 (eps = 1e10), min -Im F/(1-t) = 0.726 (eps = 0); Gamma ⊂ B0 to 4e-31.
#   0 < Im q < pi/2 for all eps (pi/2 - Im q from 0.234 to 0.072); y = Im Log f'(q) rises from 1.337 to 2.998 < pi.
#   Grid test (1.1e5-2.1e5 points of C per case, eps in {0, 1e-3, ..., 1e8}): f-hits 0, off-B0 0, opening of C at q = y to 1e-3.
#   (a') fails pointwise for tiny x* (eps = 1e4, x* = 1e-9: Re s - 1/2 = -0.10 at t0 = 2.5e-5, below the t-grid), while (a)
#   still holds there; with x* = |Re q| (Re q < 0) or any x* > 0 (Re q >= 0), (a') holds with E >= 3/4 (LEMMA-P-GATE §11).
#   Disc |l - pi i| <= pi for eps <= eps_diamond = 9.9775754508e10 (q = -11.44024 + 1.50538i); l_R = Log f'(q) (winding of
#   log chi along R; clean unwrap to eps = 1e4, coarse beyond).
import numpy as np
import mpmath as mp
from matplotlib.path import Path

mp.mp.dps = 30


def q_of(e):
    g = lambda w: mp.log(2 * w / (1 + mp.sqrt(1 + 4 * e * w)))
    q = mp.mpc(1, 1)
    for _ in range(2000): q = g(q)
    q = mp.findroot(lambda z: mp.exp(z) + e * mp.exp(2 * z) - z, q)
    assert abs(g(q) - q) < mp.mpf(10) ** -25 and q.imag > 0, (e, q)
    return q


def line_test(e, q, xs):
    f = lambda z: mp.exp(z) + e * mp.exp(2 * z)
    g = lambda w: mp.log(2 * w / (1 + mp.sqrt(1 + 4 * e * w)))
    d = q - xs
    ts = [mp.mpf(k) / 400 for k in range(1, 400)] + [1 - mp.mpf(10) ** -k for k in range(3, 12)]
    a = min(mp.im((g(xs + t * d) - xs) / d) / (1 - t) for t in ts)
    b = min(-mp.im((f(xs + t * d) - xs) / d) / (1 - t) for t in ts)
    ap = min(mp.re(mp.sqrt(1 + 4 * e * (xs + t * d))) - mp.mpf(1) / 2 for t in ts)   # (a') margin
    b0 = max(abs(g(f(xs + t * d)) - (xs + t * d)) for t in ts)                       # Gamma ⊂ B0
    return a, b, ap, b0


def grid_test(e, q, xs, n=500):
    """Direct test: sample C on a grid, count points with f(z) in C or g(f(z)) != z."""
    q = complex(q); f = lambda z: np.exp(z) + e * np.exp(2 * z)
    g = lambda w: np.log(2 * w / (1 + np.sqrt(1 + 4 * e * w)))
    t = 1 - np.exp(-np.linspace(0, 30, 3000))
    G = xs + t * (q - xs)
    gx = g(xs + 0j).real
    J = np.concatenate([np.linspace(gx, xs, 400) + 0j, G, g(G)[::-1]])
    P = Path(np.c_[J.real, J.imag])
    X, Y = np.meshgrid(np.linspace(J.real.min(), J.real.max(), n), np.linspace(0, J.imag.max(), n))
    Z = (X + 1j * Y).ravel()
    Z = Z[P.contains_points(np.c_[Z.real, Z.imag])]
    FZ = f(Z)
    hit = P.contains_points(np.c_[FZ.real, FZ.imag]).sum()
    notB0 = (np.abs(g(FZ) - Z) > 1e-8).sum()
    # opening angle of C at q: between the directions of Gamma and g(Gamma) at q, measured inside C
    ang = np.angle((g(G[-200]) - q) / (G[-200] - q))  # g Gamma direction relative to Gamma direction
    return len(Z), hit, notB0, -ang


def main():
    eps_list = [0] + [float(v) for v in np.logspace(-6, 10, 49)]
    worst = dict(a=mp.inf, b=mp.inf, ap=mp.inf)
    fails = []
    print(f'{"eps":>10} {"q":>28} {"y":>7} {"pi/2-Imq":>9} {"disc":>5} | min over x*: (a) (b) (a\') Gamma⊂B0')
    for e in eps_list:
        e = mp.mpf(e); q = q_of(e)
        ell = mp.log(mp.exp(q) + 2 * e * mp.exp(2 * q)); y = ell.imag
        indisc = abs(ell - mp.pi * 1j) <= mp.pi
        row = []
        for xr in [0.05, 0.3, 1, 2, 10]:
            xs = mp.mpf(xr) * abs(q)
            a, b, ap, b0 = line_test(e, q, xs)
            row.append((a, b, ap, b0))
            worst['a'] = min(worst['a'], a); worst['b'] = min(worst['b'], b)
            worst['ap'] = min(worst['ap'], ap)
            if not (a > 0 and b > 0 and b0 < 1e-20): fails.append((e, xr, a, b, b0))
        mn = [min(r[k] for r in row) for k in range(3)]
        print(f'{mp.nstr(e, 3):>10} {mp.nstr(q, 8):>28} {mp.nstr(y, 4):>7} {mp.nstr(mp.pi / 2 - q.imag, 3):>9} '
              f'{str(bool(indisc)):>5} | {mp.nstr(mn[0], 3)} {mp.nstr(mn[1], 3)} {mp.nstr(mn[2], 3)} '
              f'{mp.nstr(max(r[3] for r in row), 2)}')
    print('line criterion fails:', fails if fails else 'none')
    print('worst (a), (b), (a\') margins:', {k: mp.nstr(v, 3) for k, v in worst.items()})
    print('\n--- direct grid test (f(C) ∩ C, C ⊂ B0, opening of C at q vs y) ---')
    for e in [0, 1e-3, 0.1, 0.5, 1, 3, 10, 100, 1e4, 1e8]:
        q = q_of(mp.mpf(e)); y = float(mp.im(mp.log(mp.exp(q) + 2 * e * mp.exp(2 * q))))
        out = []
        for xr in [0.05, 0.3, 1, 2, 10]:
            xs = xr * abs(complex(q))
            npts, hit, nb0, op = grid_test(e, q, xs)
            out.append(f'{xr}: {npts} pts, f-hits {hit}, off-B0 {nb0}, opening {op:.4f}')
        print(f'eps={e:g} y={y:.4f}:', ' | '.join(out))


if __name__ == '__main__':
    main()
