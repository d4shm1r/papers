"""A C-infinity ladder (proposed proof of E3), numerical check.  python3 smooth_ladder.py
Ranks [0,2]: affine strips.  [2,3]: regular iteration of A_s, H = y* + (a - y*) beta^(x-1).
w >= 3: rung over F = H_{w-1} with piece g_w(u) = (1-psi(u)) a^u + psi(u) F(a^(u-1)),
psi smooth step 0 -> 1 on [2-2d, 2-d].  Flat clock tau(z) = floor z + sigma(frac z)."""
from functools import lru_cache
from mpmath import mp, mpf, exp, log, nstr, floor, quad
mp.dps = 40
A = mp.e; D = mpf('0.1'); CAP = mpf(10)**30

def step(t):
    if t <= 0: return mpf(0)
    if t >= 1: return mpf(1)
    u, v = exp(-1/t), exp(-1/(1-t)); return u/(u+v)
def psi(u): return step((u - (2 - 2*D))/D)

def reg(s, x):                      # strip [2,3], s in [0,1]
    a = A; b = 1 + (a-1)*s; m = x - 1
    S = m if abs(b-1) < mpf(10)**-30 else (b**m - 1)/(b - 1)
    return a*b**m + a*(a - b)/(a - 1)*S

def inv(w, y):
    lo, hi = mpf(0), mpf(1)
    while H(w, hi) < y: hi *= 2
    for _ in range(140):
        mid = (lo+hi)/2
        if H(w, mid) < y: lo = mid
        else: hi = mid
    return (lo+hi)/2

def g(w, u):
    return (1 - psi(u))*A**u + psi(u)*H(w-1, A**(u-1))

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

def sig(t):
    f = lambda r: exp(-1/(r*(1-r))) if 0 < r < 1 else mpf(0)
    return quad(f, [0, t])/quad(f, [0, 1])
def Ht(z, x):
    z = mpf(z); n = floor(z); return H(n + sig(z - n), x)

if __name__ == '__main__':
    # 0. regular strip order (R): d/ds reg(s,x) >= 0 for x >= 2
    worst = min((reg(mpf(k+1)/40, x) - reg(mpf(k)/40, x)) for k in range(40) for x in [2, 2.3, 2.7, 3, 4])
    print("R: min forward difference in s of regular strip on x>=2:", nstr(worst, 5))
    print("   regular strip ends: s=0 ->", nstr(reg(0, mpf('1.7')), 12), "vs a*x", nstr(A*mpf('1.7'), 12),
          "; s=1 ->", nstr(reg(1, mpf('1.7')), 12), "vs a^x", nstr(A**mpf('1.7'), 12))
    # 1. recursion, pivot, H_3 = a^x
    ws = [mpf(k)/8 for k in range(8, 37)]; xs = [mpf(k)/8 for k in range(0, 21)]
    rec = 0; piv = 0
    for w in ws:
        if w >= 2: piv = max(piv, abs(H(w, 1) - A))
        for x in xs:
            h = H(w, x)
            if w >= 2 and h < 1e8: rec = max(rec, abs(H(w, x+1) - H(w-1, h))/max(1, abs(H(w, x+1))))
    print("recursion residual", nstr(rec, 3), " pivot err", nstr(piv, 3),
          " |H_3 - a^x| max", nstr(max(abs(H(3, x) - A**x) for x in xs), 3))
    # 2. rank order on [1, 2.5] for ranks >= 3 and on [2, 2.5] for ranks >= 2
    viol = 0
    for i in range(len(ws)-1):
        for x in xs:
            lo = 1 if ws[i] >= 3 else 2
            if x >= lo and ws[i] >= 2 and H(ws[i], x) > H(ws[i+1], x)*(1 + mpf(10)**-25): viol += 1
    print("rank-order violations:", viol)
    # 3. smoothness in x at the seams x = 1, 2: one-sided derivatives of order 1..3
    h = mpf(10)**-6
    for w in [mpf('3.5'), mpf('4.25')]:
        for x0 in [1, 2]:
            L = [(H(w, x0) - H(w, x0-h))/h, (H(w, x0) - 2*H(w, x0-h) + H(w, x0-2*h))/h**2]
            R = [(H(w, x0+h) - H(w, x0))/h, (H(w, x0+2*h) - 2*H(w, x0+h) + H(w, x0))/h**2]
            print(f"  w={w} x={x0}: H' L/R {nstr(L[0],8)}/{nstr(R[0],8)}  H'' L/R {nstr(L[1],6)}/{nstr(R[1],6)}")
    # 4. positivity of g'
    mg = min((g(w, mpf(1) + mpf(k+1)/400) - g(w, mpf(1) + mpf(k)/400)) for w in [3.25, 3.75, 4.5] for k in range(400))
    print("min increment of g_w on [1,2]:", nstr(mg, 4))
    # 5. rank kinks: before the clock at z=4 and on the old moving curve; after the clock
    dz = mpf(10)**-12
    for (z, x) in [(4, mpf('2.875')), (mpf('4.5'), mpf('0.31545164')), (mpf('3.5'), mpf('0.6'))]:
        z = mpf(z); l = (H(z, x) - H(z-dz, x))/dz; r = (H(z+dz, x) - H(z, x))/dz
        print(f"  before clock, dH/dz at ({nstr(z,4)},{nstr(x,6)}): L {nstr(l,8)} R {nstr(r,8)}")
    for z0 in [3, 4]:
        for e in ['1e-2', '1e-3']:
            e = mpf(e); x = mpf('1.9')
            print(f"  after clock, near z={z0}: (Ht(z+e)-Ht(z))/e = {nstr((Ht(z0+e, x)-Ht(z0, x))/e, 5)},"
                  f" (Ht(z)-Ht(z-e))/e = {nstr((Ht(z0, x)-Ht(z0-e, x))/e, 5)}")
