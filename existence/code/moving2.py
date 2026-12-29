import sys; import os; sys.path.insert(0, os.path.expanduser('~/book/lab'))  # helpers from the companion book (not public)
import mejdi_ladder as M
from mpmath import mpf, nstr, mp, log
mp.dps = 40
H = lambda w, x: M.H(mpf(w), mpf(x))
for a, w in [(mpf(3), mpf('3.5')), (mp.e, mpf('4.5'))]:
    M.setbase(a)
    r = M.q(w-1)/a
    for k in [2]:
        xs = log(H(w-1, k)/a)/log(r)     # g_w(x+1) = a r^x hits the corner value H_{w-1}(k)
        h = mpf('1e-15'); dl = (H(w, xs)-H(w, xs-h))/h; dr = (H(w, xs+h)-H(w, xs))/h
        dz = mpf('1e-14'); l = (H(w, xs)-H(w-dz, xs))/dz; rr = (H(w+dz, xs)-H(w, xs))/dz
        print(f"a={nstr(a,4)} w={w}: corner of H_(w-1) at x={k} -> x*={nstr(xs,8)}; dH/dx L/R {nstr(dl,7)}/{nstr(dr,7)}; dH/dz L/R {nstr(l,7)}/{nstr(rr,7)}")
