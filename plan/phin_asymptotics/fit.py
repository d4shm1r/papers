import numpy as np
from scipy.special import lambertw
from scipy.optimize import least_squares
L = complex(-lambertw(-1,0)); L = complex(L.real, abs(L.imag))
alpha_th = 2 + 2j*np.pi/L
print("L =", L, " |L| =", abs(L), " arg L =", np.angle(L))
print("theory alpha = 2 + 2 pi i/L =", alpha_th)
p = np.load('phin_r1.35_M16384.npy')
def model_lin(n, alpha, K_terms):
    # basis columns for Re(K_j L^-n n^-alpha n^-j)
    cols = []
    for j in range(K_terms):
        z = L**(-n) * n**(-alpha - j)
        cols += [z.real, -z.imag]          # Re(K z) = Kr Re z - Ki Im z
    return np.array(cols).T
def fitK(n, alpha, J):
    B = model_lin(n, alpha, J); y = p[n]
    w = 1/np.abs(L**(-n)*n**(-alpha.real))   # relative weighting
    sol, *_ = np.linalg.lstsq(B*w[:,None], y*w, rcond=None)
    res = (B@sol - y)*w
    K = sol[0::2] + 1j*sol[1::2]
    return K, np.max(np.abs(res))
print("\n(1) alpha FREE (4 real params alpha, K + two 1/n corrections), window fits:")
for lo, hi in [(20,60),(30,80),(40,100),(50,110)]:
    n = np.arange(lo, hi+1)
    def r(v):
        a = v[0]+1j*v[1]; K, _ = fitK(n, a, 3)
        B = model_lin(n, a, 3); sol = np.ravel(np.column_stack([K.real, K.imag]))
        return (B@sol - p[n]) / np.abs(L**(-n)*n**(-a.real))
    s = least_squares(r, [6.0, 1.0])
    print(f"  n in [{lo},{hi}]: alpha = {s.x[0]:.5f} + {s.x[1]:.5f} i   max rel resid {np.max(np.abs(s.fun)):.1e}")
print("\n(2) alpha FIXED at theory; K from windows (J = number of 1/n terms):")
for J in (1,2,3,4):
    for lo, hi in [(20,60),(40,90),(60,110)]:
        n = np.arange(lo, hi+1); K, res = fitK(n, alpha_th, J)
        print(f"  J={J} n in [{lo},{hi}]: K = {K[0]:.6f}  |K| = {abs(K[0]):.6f}  max rel resid {res:.1e}")
# envelope check: g_n = phi_n |L|^n n^{Re alpha}
n = np.arange(10, 111)
g = p[n]*abs(L)**n * n**alpha_th.real
np.save('g.npy', np.vstack([n, g]))
print("\n(3) normalised g_n = phi_n |L|^n n^{6.4466}: max over windows", [f"{np.max(np.abs(g[(n>=a)&(n<a+20)])):.4f}" for a in range(10,110,20)])
