import numpy as np
from coeffs import F, dF, L
b = 2j*np.pi/L
C, A_, pi0, pi1 = np.load('C_derived.npy')
tau_pred = np.exp(b*(np.log(-L) - np.log(pi0)))
def slog_path(z0, steps=600):
    s = -1.0+0j
    for t in np.linspace(0, 1, steps+1)[1:]:
        z = t*z0
        for _ in range(40):
            ds = (F(s)[0]-z)/dF(s)[0]; s -= ds
            if abs(ds) < 1e-15: break
    return s
print("predicted tau = (-L/pi0)^beta (principal) =", tau_pred, " |tau| =", abs(tau_pred))
print("tau for m = +-1 would have modulus", abs(tau_pred*np.exp(2j*np.pi*b)), abs(tau_pred*np.exp(-2j*np.pi*b)))
for phi in (0.0, 0.6, -0.6):
    rows = []
    for eps in (0.16, 0.08, 0.04, 0.02, 0.01):
        z = L*(1 - eps*np.exp(1j*phi)); assert abs(z) < abs(L)
        w = slog_path(z); u = 1 - z/L
        val = np.exp(2j*np.pi*w)*np.exp(-b*np.log(u))
        rows.append((eps, w, val))
    print(f"\nphi = {phi}:")
    for eps, w, val in rows:
        print(f"  eps={eps:5.2f}  A(z)={w:.6f}   e^(2 pi i A) u^-beta = {val:.8f}   rel diff to pred {abs(val/tau_pred-1):.2e}")
    # Richardson (error is O(z-L) = O(eps)) on last two
    e1, v1 = rows[-2][0], rows[-2][2]; e2, v2 = rows[-1][0], rows[-1][2]
    ext = (e1*v2 - e2*v1)/(e1 - e2)
    print(f"  linear extrapolation to eps=0: {ext:.10f}   rel diff {abs(ext/tau_pred-1):.1e}")
