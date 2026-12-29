"""C-infinity ladder at base 2 (proposed), numerical check.  python3 smooth_base2.py
Ranks [0,3] as in smooth_ladder.py (regular strip on [2,3]).  w > 3: rung over F = H_{w-1} with piece
g_w(u) = (1-psi(u)) m_w(u) + psi(u) F(m_w(u-1)),  m_w(t) = (1-theta(w)) 2^t + theta(w) (2 + kappa (t-1)),
psi = step on [2-2d, 2-d], theta = step on [3, 4].  Flat clock as before."""
from functools import lru_cache
from mpmath import mp, mpf, exp, nstr, diff
mp.dps = 40
A = mpf(2); D = mpf(1)/8; KAP = mpf(1)/4; CAP = mpf(10)**30
def step(t):
    if t <= 0: return mpf(0)
    if t >= 1: return mpf(1)
    u, v = exp(-1/t), exp(-1/(1-t)); return u/(u+v)
psi = lambda u: step((u - (2 - 2*D))/D)
theta = lambda w: step(w - 3)
def m(w, t): th = theta(w); return (1-th)*A**t + th*(A + KAP*(t-1))
def reg(s, x):
    a = A; b = 1 + (a-1)*s; mm = x - 1
    S = mm if abs(b-1) < mpf(10)**-30 else (b**mm - 1)/(b - 1)
    return a*b**mm + a*(a - b)/(a - 1)*S
def g(w, u): return (1 - psi(u))*m(w, u) + psi(u)*H(w-1, m(w, u-1))
def inv(w, y):
    lo, hi = mpf(0), mpf(1)
    while H(w, hi) < y: hi *= 2
    for _ in range(140):
        mid = (lo+hi)/2
        if H(w, mid) < y: lo = mid
        else: hi = mid
    return (lo+hi)/2
@lru_cache(maxsize=None)
def H(w, x):
    w = mpf(w); x = mpf(x); a = A
    if w <= 1: return x + 1 + (a-1)*w
    if w <= 2: s = w-1; return a*(1-s) + (1 + (a-1)*s)*x
    if w <= 3: return reg(w-2, x)
    if x < 1: return inv(w-1, g(w, x+1))
    if x <= 2: return g(w, x)
    n = int(mp.ceil(x)) - 2; y = g(w, x - n)
    for _ in range(n):
        if y > CAP: return mp.inf
        y = H(w-1, y)
    return y
if __name__ == '__main__':
    Psi1 = max(diff(step, mpf(k)/200) for k in range(1, 200)); print("max Psi' =", nstr(Psi1, 6))
    ws = [mpf(k)/8 for k in range(8, 49)]; xs = [mpf(k)/8 for k in range(0, 25)]
    rec = piv = two = 0
    for w in ws:
        if w >= 2: piv = max(piv, abs(H(w, 1) - 2)); two = max(two, abs(H(w, 2) - 4))
        for x in xs:
            h = H(w, x)
            if w >= 2 and h < 1e8: rec = max(rec, abs(H(w, x+1) - H(w-1, h))/max(1, abs(H(w, x+1))))
    print("ranks 1..6: recursion residual", nstr(rec, 3), " |H(1)-2|", nstr(piv, 3), " |H(2)-4|", nstr(two, 3))
    # monotone pieces and slope bound M_w on [1,2]
    for w in [3.25, 3.5, 3.75, 4, 4.5, 5, 5.5, 6]:
        w = mpf(w); us = [1 + mpf(k)/800 for k in range(801)]; vals = [g(w, u) for u in us]
        inc = min(vals[i+1] - vals[i] for i in range(800)); M = max((vals[i+1]-vals[i])*800 for i in range(800))
        print(f"  w={nstr(w,3)}: min increment of g_w {nstr(inc,4)}, max slope on [1,2] {nstr(M,5)}")
    # each rung increasing on [0, 3] and H(y) >= y + 1 on [2, 3]
    bad = sum(1 for w in ws if w > 3 for i in range(len(xs)-1) if H(w, xs[i+1]) <= H(w, xs[i]))
    low = min(H(w, x) - x - 1 for w in ws if w >= 2 for x in xs if x >= 2 and H(w, x) < 1e8)
    print("non-increasing steps on [0,3]:", bad, "  min H(y)-y-1 on [2,3]:", nstr(low, 4))
    # seams: one-sided derivatives of order 1..3 at x = 1, 2
    def d(f, x, k, side, h):
        t = [f(x + side*j*h) for j in range(k+3)]
        c = {1: [-mpf(3)/2, 2, -mpf(1)/2], 2: [2, -5, 4, -1], 3: [-mpf(5)/2, 9, -12, 7, -mpf(3)/2]}[k]
        return sum(ci*ti for ci, ti in zip(c, t))/(side*h)**k
    mp.dps = 60
    for w in [mpf('3.5'), mpf('4.5'), mpf('5.5')]:
        f = lambda x: H(w, x); out = []
        for x0 in [1, 2]:
            out.append(f"x={x0}: " + ", ".join(f"{nstr(d(f, mpf(x0), k, -1, mpf('1e-7')),8)}|{nstr(d(f, mpf(x0), k, 1, mpf('1e-7')),8)}" for k in [1, 2, 3]))
        print(f"  w={w} " + ";  ".join(out))
