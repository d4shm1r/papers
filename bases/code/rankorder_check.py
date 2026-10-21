"""rankorder_check.py -- numerical checks for Bases §§4-5 (rank order, propagation, below eta).  2026-09-29.
Rungs H_n of base a on x >= 0 from seeds h_n on [0,1] (h(0)=1, h(1)=a):  H_n(k+u) = H_{n-1}^{k}(h_n(u)).
Floating point, evidence only."""
import numpy as np, math
rng = np.random.default_rng(1)
BIG = 1e6

def ladder(a, seeds):
    """seeds: dict n -> callable on [0,1]; returns dict n -> callable H_n on [0, inf) (n >= 3)."""
    H = {3: lambda x: a ** x if x < 60 else BIG}
    for n in sorted(seeds):
        def make(n):
            def Hn(x):
                k = int(math.floor(x)); u = x - k
                v = seeds[n](u)
                for _ in range(k):
                    v = H[n - 1](v)
                    if v >= BIG: return BIG
                return v
            return Hn
        H[n] = make(n)
    return H

def random_seed(a):
    """a random continuous increasing map [0,1] -> [1,a]: piecewise linear with random knots."""
    ys = np.sort(rng.uniform(1, a, 6)); xs = np.sort(rng.uniform(0, 1, 6))
    X = np.concatenate([[0], xs, [1]]); Y = np.concatenate([[1], ys, [a]])
    return lambda u: float(np.interp(u, X, Y))

def least_fixed_point_above_1(F, hi=6.0, N=6000):
    xs = np.linspace(1, hi, N); prev = F(xs[0]) - xs[0]
    for x in xs[1:]:
        cur = F(x) - x
        if cur <= 0 < prev or cur == 0: return x
        prev = cur
    return None

print("(A) sign of H_n(2) - H_{n-1}(2) over 200 random ladders, ranks 4..7")
for a in [1.7, 1.9, 2.0, 2.3, math.e]:
    signs = set()
    for _ in range(200):
        H = ladder(a, {n: random_seed(a) for n in range(4, 8)})
        for n in range(4, 8):
            d = H[n](2) - H[n - 1](2); signs.add(0 if abs(d) < 1e-12 else int(np.sign(d)))
    print(f"   a = {a:.4f}: signs seen {sorted(signs)}   (sign(a-2) = {int(np.sign(round(a-2,12)))})")

print("(B) propagation: least fixed point s_n > 1, ranks 4..8 (None = no fixed point in (1,6])")
for a in [1.4, 1.62, 1.8]:
    for trial in range(3):
        seeds = {n: random_seed(a) for n in range(4, 9)}
        if a == 1.8:   # the bad seed of Prop badseed at rank 4: through (0,1),(u,v),(1,a)
            u = (a - 1 + 1) / 2; v = (1 + math.log(1 + u, a)) / 2
            seeds[4] = lambda x, u=u, v=v: float(np.interp(x, [0, u, 1], [1, v, a]))
        H = ladder(a, seeds)
        s = [least_fixed_point_above_1(H[n]) for n in range(3, 9)]
        print(f"   a = {a}: s_3..s_8 =", ["-" if t is None else f"{t:.4f}" for t in s])

print("(C) the rank-order construction: H_4 above the successor with margin c, H_n = H_{n-1} o phi_n,")
print("    phi_n(u) = u(1 - eps_n(1-u)), eps_n = c/(2(1+c)) (margins halve)")
for a in [2.3, 2.1, 2.0]:
    c = (a - 2) if a > 2 else 0.4
    seeds = {4: (lambda u: 1 + (a - 1) * u) if a > 2 else (lambda u: 1 + u + 0.4 * u * (1 - u))}
    Hp = {}
    for n in range(5, 9):
        eps = c / (2 * (1 + c)); c = (1 + c) * (1 - eps) - 1
        seeds[n] = (lambda n, eps: (lambda u: Hp[n - 1](u * (1 - eps * (1 - u)))))(n, eps)
    H = ladder(a, seeds); Hp.update(H)
    xs_up = np.linspace(1.0005, 5.0, 8000); xs_lo = np.linspace(0.0005, 0.9995, 1999)
    for n in range(4, 9):
        up = min(H[n](x) - H[n-1](x) for x in xs_up if H[n-1](x) < BIG and H[n](x) < BIG)
        lo = max(H[n](x) - H[n-1](x) for x in xs_lo)
        print(f"   a={a} n={n}: min_(1,5] (H_n - H_n-1) = {up:+.2e}   max_(0,1) (H_n - H_n-1) = {lo:+.2e}")

print("(D) parabolic base: tet_eta(n) = e - 2e/n + O(log n / n^2)")
eta = math.e ** (1 / math.e); x = 1.0
for n in range(1, 10**6 + 1):
    x = eta ** x
    if n in (10, 100, 1000, 10**4, 10**5, 10**6):
        print(f"   n = {n:>7d}: n(e - tet(n))/(2e) = {n * (math.e - x) / (2 * math.e):.6f}")
