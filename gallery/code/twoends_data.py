"""b = sqrt2: Koenigs-Abel functions at the attracting point 2 and repelling point 4; transition theta(u)."""
import mpmath as mp, numpy as np, os
mp.mp.dps = 80
b = mp.sqrt(2); lb = mp.log(b); lam = 2*lb; mu = 4*lb
eps = mp.mpf(10)**-40
def sig2(x):
    n = 0
    while abs(x-2) > eps: x = b**x; n += 1
    # second-order: sigma ~ (w-2) - c (w-2)^2 ; c from f''/ (2 lam(1-lam))
    return (x-2)/lam**n
def sig4(x):
    n = 0
    while abs(x-4) > eps: x = mp.log(x)/lb; n += 1
    return (x-4)*mu**n
def a2(x): return mp.log(sig2(x))/mp.log(lam)
def a4(x): return mp.log(-sig4(x))/mp.log(mu)
x0 = mp.mpf(3); x1 = b**x0
N = 64
U, TH, X = [], [], []
# invert a2 on the fundamental interval by bisection to get uniform u
u0 = a2(x0)
for j in range(N):
    u = u0 + mp.mpf(j)/N
    lo, hi = x1, x0
    for _ in range(170):
        m = (lo+hi)/2
        if a2(m) < u: hi = m      # a2 increases as x -> 2 (orbit direction), i.e. decreasing in x
        else: lo = m
    x = (lo+hi)/2
    U.append(float(u)); X.append(float(x)); TH.append(a4(x) - a2(x))
mean = sum(TH)/N
TH = np.array([float((t-mean)*mp.mpf(10)**20) for t in TH])  # units of 1e-20
print('mean', mean)
np.savez(os.path.join(os.path.dirname(__file__), '..', 'data', 'twoends_sqrt2.npz'), u=np.array(U), x=np.array(X), th=TH)
F = np.fft.rfft(TH - TH.mean())/N
print('mean', TH.mean(), 'amp', TH.max()-TH.min(), '|F_k|', np.abs(F[:8]))
