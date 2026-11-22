# Is the glued fundamental-arc chart (T1)-consistent for b^x?  Test f(C) ∩ C = ∅ and f^2(C) ∩ C = ∅,
# C = region bounded by [g x*, x*], Gamma=[x*,L], g(Gamma).  f(z)=e^{lam z}, g(w)=Log(w)/lam.
import numpy as np, mpmath as mp
from matplotlib.path import Path
def fixed(lam):
    z=mp.findroot(lambda z: z*mp.e**(-z)-lam, mp.mpc(1,2) if lam<3 else mp.mpc(-1,2.5))
    for _ in range(200): z=mp.log(z)  # converge to principal zeta? (zeta = lam*L satisfies zeta = log(zeta/lam)+... ) fallback
    return None
def L_of(lam):
    # principal fixed point via g-iteration (g = Log/lam is attracting to L in H)
    z=1+1j
    for _ in range(20000): z=np.log(z)/lam
    return z
for lam in [0.38,0.45,0.6,1.0,1.5,2.5,5.0,20.0,62.5,100.0,1e3]:
    L=L_of(lam); f=lambda z: np.exp(lam*z); g=lambda w: np.log(w)/lam
    out=[]
    for xs_rel in [0.3,1.0,2.0]:
        xs=xs_rel*abs(L)
        if xs<=0: continue
        t=np.linspace(0,1,3000)
        G=xs+t*(L-xs); gG=g(G[1:]); gG=np.concatenate([[np.log(xs)/lam],gG])
        poly=np.concatenate([[np.log(xs)/lam],np.linspace(np.log(xs)/lam,xs,50),G,gG[::-1]])
        P=Path(np.c_[poly.real,poly.imag])
        # sample interior of C
        xr=(poly.real.min(),poly.real.max()); yr=(1e-6,poly.imag.max())
        X,Y=np.meshgrid(np.linspace(*xr,500),np.linspace(*yr,500)); Z=(X+1j*Y).ravel()
        inC=P.contains_points(np.c_[Z.real,Z.imag]); Zc=Z[inC]
        Zc=Zc[np.abs(Zc-L)>1e-3*abs(L)]
        F1=f(Zc); F2=f(F1)
        h1=P.contains_points(np.c_[F1.real,F1.imag]).sum(); h2=P.contains_points(np.c_[F2.real,F2.imag]).sum()
        out.append((xs_rel,len(Zc),int(h1),int(h2)))
    ell=np.log(lam*L)
    print(f'ln b={lam:<8} L={L:.4f} Re tau={ (2j*np.pi/ell).real:.3f}  (x*/|L|, #C, f(C)∩C, f²(C)∩C):',out)
