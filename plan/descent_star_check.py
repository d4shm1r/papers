# Numerical check (2026-11-28): D = C ∪ Γ° ∪ f(C) is star-convex about Γ° points; C and f(C) are convex.
# Part 1: star-convexity (from star.py). Part 2: convexity of C and f(C) (from convex.py).
import numpy as np, cmath, math
def fixed_point(lam):
    # principal fixed point of exp(lam z): solve via iteration of inverse branch g = log/lam
    z = 1+1j
    for _ in range(20000):
        z = cmath.log(z)/lam
    return z
def setup(lam, xs):
    L = fixed_point(lam); d = L - xs
    sig = lambda z: ((z - xs)*d.conjugate()).imag
    f = lambda z: cmath.exp(lam*z)
    g = lambda z: cmath.log(z)/lam
    def inC(z): return sig(z)>0 and 0<z.imag<L.imag and sig(f(z))<0
    def inG(z, tol=1e-12): return abs(sig(z))<tol and 0<z.imag<L.imag
    def infC(z): return not (z.imag==0 and z.real<=0) and inC(g(z))
    def inD(z): return inC(z) or infC(z) or inG(z)
    return L,d,sig,f,g,inC,infC,inD
def sample(lam, xs, n=60):
    L,d,sig,f,g,inC,infC,inD = setup(lam,xs)
    pts=[]
    for i in range(1,n):
        t=i/n
        a=g(xs+t*d)  # left end of slice at height Im a
        q_re = a.real + sig(a)/L.imag  # right end on l
        for j in range(1,n):
            z=complex(a.real+(q_re-a.real)*j/n, a.imag)
            if inC(z): pts.append(z); pts.append(f(z))
    return pts
def star_ok(lam, xs, p, pts, m=200):
    L,d,sig,f,g,inC,infC,inD = setup(lam,xs)
    bad=0
    for z in pts:
        for k in range(1,m):
            q=p+(z-p)*k/m
            if not (inC(q) or infC(q)):
                # crossing l exactly is measure zero; treat near-l as on Gamma if 0<Im<Im L
                if abs(sig(q))<1e-9 and 0<q.imag<L.imag: continue
                bad+=1; break
    return bad
for lam in [1/math.e+0.01, 0.5, 1.0, 2.0, 5.0, 20.0, 200.0]:
    L=fixed_point(lam)
    for xr in [0.1, 0.5, 1.0, 3.0]:
        xs = xr*abs(L)
        pts=sample(lam,xs,40)
        d=L-xs
        best=None
        for t in [0.1,0.3,0.5,0.7,0.9,0.97]:
            p=xs+t*d
            b=star_ok(lam,xs,p,pts,120)
            if best is None or b<best[1]: best=(t,b)
        print(f"lam={lam:7.3f} x*/|L|={xr:4.1f}  pts={len(pts)}  best centre t={best[0]} bad={best[1]}")
print("---- per centre, and controls")
for lam in [0.5, 2.0, 50.0]:
    L=fixed_point(lam)
    for xr in [0.3, 2.0]:
        xs=xr*abs(L); d=L-xs
        pts=sample(lam,xs,30)
        row=[]
        for t in [0.05,0.3,0.6,0.9,0.99]:
            row.append(star_ok(lam,xs,xs+t*d,pts,150))
        # controls: centre well inside C (should usually fail?) and outside D
        Lr,dd,sig,f,g,inC,infC,inD=setup(lam,xs)
        a=g(xs+0.5*d); cC=complex(a.real+0.1*sig(a)/L.imag, a.imag)
        ctrl=star_ok(lam,xs,cC,pts,150)
        out=star_ok(lam,xs,complex(xs+5*abs(L), -1.0),pts,150)
        print(f"lam={lam} x*/|L|={xr}: Γ-centres {row}  centre-in-C-near-gΓ {ctrl}  outside-control {out}")
