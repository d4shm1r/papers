import sys; import os; sys.path.insert(0, os.path.expanduser('~/book/lab'))  # helpers from the companion book (not public)
import mejdi_ladder as M
from mpmath import mpf, nstr, mp
mp.dps = 40
M.setbase(mp.e)
H = lambda w, x: M.H(mpf(w), mpf(x))
dz = mpf('1e-12'); out = []
for w in [mpf(k)/16 for k in range(33, 64) if k % 16]:   # non-integer ranks in (2,4)
    for x in [mpf(k)/16 for k in range(0, 41)]:          # x in [0, 2.5]
        h = H(w, x)
        if h > 1e8: continue
        r = (H(w+dz, x) - h)/dz; l = (h - H(w-dz, x))/dz
        if abs(r - l) > 1e-6*max(1, abs(r), abs(l)): out.append((float(w), float(x), float(l), float(r)))
print("non-integer-rank kinks found:", len(out))
for o in out[:12]: print("  w=%.4f x=%.4f left %.6g right %.6g" % o)
