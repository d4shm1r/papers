"""One-sided derivatives of orders 1-3 at the seams x = 1, 2, 3 (second-order stencils, h = 1e-7, 60 digits)."""
from mpmath import mp, mpf, nstr
import smooth_ladder as S
mp.dps = 60
def d(f, x, k, side, h):
    # one-sided finite differences of order k with O(h^2) error (side = -1 left, +1 right)
    t = [f(x + side*j*h) for j in range(k+3)]
    c = {1: [-3/mpf(2), 2, -1/mpf(2)], 2: [2, -5, 4, -1], 3: [-5/mpf(2), 9, -12, 7, -3/mpf(2)]}[k]
    return sum(ci*ti for ci, ti in zip(c, t))/(side*h)**k
for w in [mpf('3.5'), mpf('4.25')]:
    f = lambda x: S.H(w, x)
    for x0 in [1, 2, 3]:
        if w > 4 and x0 == 3: continue
        out = []
        for k in [1, 2, 3]:
            L, R = d(f, mpf(x0), k, -1, mpf('1e-7')), d(f, mpf(x0), k, 1, mpf('1e-7'))
            out.append(f"k={k}: {nstr(L,9)} | {nstr(R,9)}")
        print(f"w={w} x={x0}: " + ";  ".join(out))
