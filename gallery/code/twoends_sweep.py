"""First Fourier amplitude of the transition theta = A_upper - A_lower for b^x, 1<b<eta."""
import mpmath as mp, numpy as np, os, sys
out = []
for bf in [1.20, 1.24, 1.28, 1.32, 1.36, 1.38, 1.40, 1.414213562373095, 1.42, 1.43, 1.435, 1.44]:
    mp.mp.dps = 110
    b = mp.mpf(bf); lb = mp.log(b)
    xm = -mp.log(lb)/lb
    from scipy.optimize import brentq
    g = lambda z: bf**z - z; xmf = float(xm)
    p = mp.findroot(lambda z: b**z - z, mp.mpf(brentq(g, 1, xmf, xtol=1e-15)))
    q = mp.findroot(lambda z: b**z - z, mp.mpf(brentq(g, xmf, 60, xtol=1e-14)))
    lam = p*lb; mu = q*lb; eps = mp.mpf(10)**-50
    def a2(x):
        n = 0
        while abs(x-p) > eps: x = b**x; n += 1
        return mp.log((x-p)/lam**n)/mp.log(lam)
    def a4(x):
        n = 0
        while abs(x-q) > eps: x = mp.log(x)/lb; n += 1
        return mp.log(-(x-q)*mu**n)/mp.log(mu)
    x0 = (p+q)/2; x1 = b**x0
    us, ts = [], []
    for j in range(12):
        x = x1 + (x0-x1)*mp.mpf(j)/12
        u = a2(x); us.append(u); ts.append(a4(x) - u)
    A = mp.matrix([[1, mp.cos(2*mp.pi*u), mp.sin(2*mp.pi*u)] for u in us])
    c = mp.lu_solve(A.T*A, A.T*mp.matrix(ts))
    amp = mp.sqrt(c[1]**2 + c[2]**2)
    res = max(abs(ts[i] - (c[0] + c[1]*mp.cos(2*mp.pi*us[i]) + c[2]*mp.sin(2*mp.pi*us[i]))) for i in range(12))
    out.append((bf, float(p), float(q), float(lam), float(mu), float(mp.log10(amp)), float(mp.log10(res+mp.mpf(10)**-200))))
    print(out[-1], flush=True)
np.save(os.path.join(os.path.dirname(__file__), '..', 'data', 'twoends_sweep.npy'), np.array(out))
