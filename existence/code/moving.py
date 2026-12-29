import sys; import os; sys.path.insert(0, os.path.expanduser('~/book/lab'))  # helpers from the companion book (not public)
import mejdi_ladder as M
from mpmath import mpf, nstr, mp, log
mp.dps = 40
M.setbase(mp.e); a = mp.e
H = lambda w, x: M.H(mpf(w), mpf(x))
def xstar(w):
    r = M.q(mpf(w)-1)/a
    return log(H(mpf(w)-1, 2)/a)/log(r)
h = mpf('1e-15')
for w in ['3.25', '3.5', '3.75']:
    w = mpf(w); xs = xstar(w)
    dl = (H(w, xs) - H(w, xs-h))/h; dr = (H(w, xs+h) - H(w, xs))/h
    print(f"w={w}: x*={nstr(xs,10)}  dH/dx left {nstr(dl,8)} right {nstr(dr,8)}")
# rank kink at fixed x = x*(3.5): find w0 with x*(w0) = x0 near 3.5, compare one-sided rank derivatives there
x0 = xstar(mpf('3.5')); w0 = mpf('3.5')
dz = mpf('1e-14')
l = (H(w0, x0) - H(w0-dz, x0))/dz; r = (H(w0+dz, x0) - H(w0, x0))/dz
print(f"rank derivative at (3.5, x*): left {nstr(l,8)} right {nstr(r,8)}")
x1 = x0 + mpf('0.3')  # control point off the corner curve
l = (H(w0, x1) - H(w0-dz, x1))/dz; r = (H(w0+dz, x1) - H(w0, x1))/dz
print(f"control (3.5, x*+0.3): left {nstr(l,8)} right {nstr(r,8)}")
