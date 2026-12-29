"""Stress test of the existence theorem (standard ladder) and two no-go numbers."""
import sys; import os; sys.path.insert(0, os.path.expanduser('~/book/lab'))  # helpers from the companion book (not public)
import mejdi_ladder as M
from mpmath import mpf, log, nstr, mp
mp.dps = 30
def H(w, x): return M.H(mpf(w), mpf(x))
ws = [mpf(k)/8 for k in range(8, 37)]          # ranks 1 .. 4.5
xs = [mpf(k)/8 for k in range(0, 25)]          # x in [0, 3]
for a in ['2', 'e', '3', '1.9', '1.7']:
    av = mp.e if a == 'e' else mpf(a); M.setbase(av)
    rec = piv = 0; viol = []; jump = 0
    for w in ws:
        if w >= 2: piv = max(piv, abs(H(w, 1) - av))
        for x in xs:
            hx = H(w, x)
            if w >= 2 and hx < 1e6:
                r = abs(H(w, x+1) - H(w-1, hx)) / max(1, abs(H(w, x+1)))
                rec = max(rec, r)
            # continuity in rank: small step
            if hx < 1e6:
                d = abs(H(w+mpf('1e-6'), x) - hx) / max(1, hx); jump = max(jump, d)
    # rank order on [1, 3] for ranks >= 3, on [2,3] for ranks >= 2
    for i in range(len(ws)-1):
        w, w2 = ws[i], ws[i+1]
        lo = 1 if w >= 3 else (2 if w >= 2 else av)
        for x in xs:
            if x >= lo:
                h1, h2 = H(w, x), H(w2, x)
                if h1 < 1e6 and h1 > h2 * (1 + mpf('1e-20')): viol.append((float(w), float(x), float(h1-h2)))
    p = [float(H(w, 2)) for w in [2, 2.5, 3, 3.5, 4]]
    print(f"a={a}: max rec residual {nstr(rec,3)}, max pivot err {nstr(piv,3)}, max rel change over dz=1e-6 {nstr(jump,3)}")
    print(f"   H_z(2) at z=2,2.5,3,3.5,4: {[round(v,4) for v in p]}")
    print(f"   rank-order violations: {len(viol)}  first: {viol[:3]}")
# clock: q(s) = H_{2+s}(a), check q'(s) formula and monotonicity for 2<a<3
for a in [mpf('2.05'), mp.e, mpf('2.95')]:
    M.setbase(a); Dl = a**(a-1) - a*(a-1)
    worst = min(a**2*(a-2) + Dl*(1+2*(a-1)*s) for s in [mpf(k)/100 for k in range(101)])
    qs = [H(2+mpf(k)/50, a) for k in range(51)]
    mono = all(qs[i] < qs[i+1] for i in range(50))
    num = (H(2.5+1e-8, a)-H(2.5-1e-8, a))/2e-8; form = a**2*(a-2) + Dl*(1+2*(a-1)*mpf('0.5'))
    print(f"clock a={nstr(a,4)}: min q'(s) formula {nstr(worst,4)}, q increasing {mono}, q(0)={nstr(qs[0],6)} a^2={nstr(a*a,6)}, q(1)={nstr(qs[-1],6)} a^a={nstr(a**a,6)}, q'(1/2) num/formula {nstr(num,8)}/{nstr(form,8)}")
# N4 resonance coefficient at (1/2, 3/2)
m = lambda l: l/(l-1); l, u = mpf(1)/2, mpf(3)/2
qq = l*log(l)*m(u) + u*log(u)*m(l)
print("N4 resonant coefficient q/(lm-1) =", nstr(qq/(l*u-1), 8), " m(1/2)m(3/2) =", m(l)*m(u), " m(3/4) =", m(l*u))
