# Fundamental-arc test: is the segment S=[x*,q] in B0=g(H) with f(S) ∩ S = {q}?
import numpy as np
def make(eps):
    if eps==0:
        f=lambda z: np.exp(z); g=lambda w: np.log(w)
    else:
        f=lambda z: np.exp(z)+eps*np.exp(2*z)
        g=lambda w: np.log((-1+np.sqrt(1+4*eps*w))/(2*eps))
    return f,g
def segs_intersect(p1,p2,q1,q2):
    d=lambda a,b,c: np.sign((b-a).real*(c-a).imag-(b-a).imag*(c-a).real)
    return d(p1,p2,q1)*d(p1,p2,q2)<0 and d(q1,q2,p1)*d(q1,q2,p2)<0
for eps in [0,0.01,0.1,0.5,2.0]:
    f,g=make(eps)
    q=1+1j
    for _ in range(4000): q=g(q)
    ell=np.log((f(q+1e-7)-f(q-1e-7))/2e-7)
    res=[]
    for xs in [0.05,0.2,0.5,1.0]:
        t=np.linspace(0,1,4001)[1:]
        S=xs+t*(q-xs)
        inB0=np.all(np.abs(g(f(S))-S)<1e-9) and np.all(f(S).imag>-1e-12)
        FS=f(S); Sp=np.concatenate([[xs],S])
        FSp=np.concatenate([[f(xs)],FS])
        m=len(Sp)-40   # exclude the last 1% near q (local picture: rotation by Im ell)
        hits=0
        # coarse grid intersection check
        for i in range(0,m,4):
            a,b=Sp[i],Sp[min(i+4,m)]
            for j in range(0,m,4):
                c,d=FSp[j],FSp[min(j+4,m)]
                if segs_intersect(a,b,c,d): hits+=1
        mind=np.min(np.abs(FS[:m][:,None]-S[:m][None,::8]))
        res.append((xs,inB0,hits,round(float(mind),4)))
    print(f'eps={eps}: q={q:.5f}, Im ell={ell.imag:.4f}', res)
