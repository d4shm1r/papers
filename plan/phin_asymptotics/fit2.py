import numpy as np
from scipy.special import lambertw
from scipy.optimize import least_squares
L = complex(-lambertw(-1,0)); L = complex(L.real, abs(L.imag)); ath = 2+2j*np.pi/L
p = np.load('phin_r1.35_M16384.npy'); q = np.load('phin_r1.32_M8192.npy')
env = lambda n: np.abs(L**(-n)*n**(-ath.real))      # same weight for every alpha
def resid(a, n, J, data):
    cols=[]
    for j in range(J):
        z = L**(-n)*n**(-a-j); cols += [z.real, -z.imag]
    B = np.array(cols).T; w = 1/env(n)
    sol,*_ = np.linalg.lstsq(B*w[:,None], data[n]*w, rcond=None)
    return (B@sol-data[n])*w, sol
print("(1) free alpha, residual on the theory envelope:")
for J in (3,4,5):
    for lo,hi in [(30,90),(40,100),(50,110)]:
        n=np.arange(lo,hi+1)
        s=least_squares(lambda v: resid(v[0]+1j*v[1],n,J,p)[0],[6.4,1.0])
        print(f"  J={J} [{lo},{hi}]: alpha = {s.x[0]:.4f} + {s.x[1]:.4f}i   max resid {np.max(np.abs(s.fun)):.1e}")
print("   theory:", f"{ath.real:.4f} + {ath.imag:.4f}i")
# (2) model-free: local 3-term recurrence u_{n+1} = a u_n + b u_{n-1} (b = -|z|^2, a = 2 Re z), window of 8
print("\n(2) local recurrence: z_n = root, then n(1-|L z_n|^2)/2 -> Re alpha, and -n*arg(L z_n) -> Im alpha (leading order)")
est=[]
for n0 in range(20, 106, 5):
    n = np.arange(n0-4, n0+5)
    M = np.column_stack([p[n], p[n-1]]); a,b = np.linalg.lstsq(M, p[n+1], rcond=None)[0]
    z = (a + np.sqrt(complex(a*a+4*b)))/2
    if z.imag > 0: z = z.conjugate()          # root near 1/L has arg -arg L
    w = L*z
    est.append((n0, n0*(1-abs(w)**2)/2, -n0*np.angle(w)))
for e in est: print(f"  n={e[0]:3d}: Re-alpha est {e[1]:.3f}   Im-alpha est {e[2]:.3f}")
# Richardson in 1/n on the Re estimate (it has O(1/n) bias)
E = np.array(est); nn, ra, ia = E[:,0], E[:,1], E[:,2]
sel = nn>=40
for arr,name in [(ra,'Re'),(ia,'Im')]:
    c = np.polyfit(1/nn[sel], arr[sel], 2)
    print(f"  {name} alpha extrapolated (quadratic in 1/n, n>=40): {c[-1]:.3f}")
