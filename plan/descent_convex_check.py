import random, math, cmath
exec(open(__file__.replace('descent_convex_check.py','descent_star_check.py')).read().split('for lam in')[0])
random.seed(1)
def conv_test(lam, xr, n=1500, m=60):
    L=fixed_point(lam); xs=xr*abs(L); d=L-xs
    Lr,dd,sig,f,g,inC,infC,inD=setup(lam,xs)
    pts=sample(lam,xs,40)
    C=[z for z in pts if inC(z)]; FC=[z for z in pts if infC(z)]
    def bad(S, mem):
        b=0
        for _ in range(n):
            a,c=random.choice(S),random.choice(S)
            for k in range(1,m):
                q=a+(c-a)*k/m
                if not mem(q): b+=1; break
        return b
    return bad(C,inC), bad(FC,infC)
for lam in [1/math.e+1e-3, 0.4, 1.0, 3.0, 30.0, 1e3, 1e5]:
    for xr in [0.05, 0.5, 2.0, 10.0]:
        print(f"lam={lam:9.4g} x*/|L|={xr:5.2f}: non-convex pairs  C {conv_test(lam,xr)[0]:4d}   f(C) {conv_test(lam,xr)[1]:4d}")
