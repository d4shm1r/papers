# T1 at the top: for f = exp^n, chart A/n on tet(S), S a vertical strip of width n (image width 1).
# Find z = tet(w) in U and w' in S with tet(w') = exp^n(tet(w)) but w' != w + n.
import sys, numpy as np
sys.path.insert(0, '/home/dashmir/book/numerics')
import kneser_normalized_c7 as K
tet, dtet, L = K.tet, K.dtet, K.L
tau = 2j*np.pi/L
print('tau =', tau, ' Re tau/2 =', tau.real/2)
a = -1.9
for n in [2, 3, 4]:
    S = (a, a+n)
    for Y in [2.0, 3.0, 4.0]:
        best=None
        for x in np.linspace(a+0.05, a+n-0.05, 60):
            w = x + 1j*Y
            z = tet(w)[0]
            fz = z
            for _ in range(n): fz = np.exp(fz)
            wp = w + n - tau          # seed for the collision
            for _ in range(40):
                wp = wp - (tet(wp)[0]-fz)/dtet(wp)[0]
            res = abs(tet(wp)[0]-fz)
            inside = S[0] < wp.real < S[1]
            if res < 1e-9 and inside:
                best=(x, wp, res); break
        if best:
            x, wp, res = best
            print(f'n={n} Y={Y}: w={x:.3f}+{Y}i in S, f(tet w)=tet(w\') with w\'={wp.real:.4f}{wp.imag:+.4f}i in S, |res|={res:.1e}; A(fz)-A(z)-n = {(wp-(x+1j*Y)-n)/n:.4f} (chart A/n)')
        else:
            print(f'n={n} Y={Y}: no collision found in S')
