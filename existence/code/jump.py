import sys; import os; sys.path.insert(0, os.path.expanduser('~/book/lab'))  # helpers from the companion book (not public)
import mejdi_ladder as M
from mpmath import mpf, nstr, mp
mp.dps = 30
M.setbase(mp.e)
H = lambda w, x: M.H(mpf(w), mpf(x))
ws = [mpf(k)/8 for k in range(8, 37)]; xs = [mpf(k)/8 for k in range(0, 25)]
best = []
for w in ws:
    for x in xs:
        hx = H(w, x)
        if hx < 1e6:
            d = abs(H(w+mpf('1e-6'), x) - hx)/max(1, hx); best.append((d, w, x, hx))
best.sort(reverse=True)
for d, w, x, hx in best[:6]:
    row = [nstr((H(w+dz, x)-hx)/max(1,hx), 4) for dz in [mpf('1e-4'), mpf('1e-6'), mpf('1e-8'), mpf('1e-10'), mpf('1e-12')]]
    left = [nstr((H(w-dz, x)-hx)/max(1,hx), 4) for dz in [mpf('1e-6'), mpf('1e-10')]]
    print(f"w={nstr(w,5)} x={nstr(x,5)} H={nstr(hx,8)}  right rel change dz=1e-4..1e-12: {row}  left 1e-6,1e-10: {left}")
