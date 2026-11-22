# Lemma G check (2026-11-22).  f(z)=e^{lam z}, g=Log/lam, Gamma=[x*,L], C bounded by [g x*, x*], Gamma, g(Gamma).
# Claim: with H0 = open half-plane bounded by the line l through x*, L that contains 0,
#   (a) Im G(t) > 0 on [0,1), G(t) = (g(x*+t(L-x*)) - x*)/(L-x*)   [g Gamma \ {L} lies in H0], since G'(t) = 1/(lam w_t);
#   (b) f(Gamma) \ {L} lies strictly beyond l                       [Thm 9.3];
# hence C ⊂ H0 and f(C) ⊂ C \ closure(H0) complement, so f(C) ∩ C = ∅.  Also report r = 2*pi/y (need r > 2).
import mpmath as mp
mp.mp.dps = 40
def L_of(lam):
    # principal fixed point: zeta = lam L solves zeta = lam e^zeta, Im zeta in (0, pi); start from the asymptotic guess
    if lam > 3:   # zeta = lam L satisfies zeta = Log zeta - log lam, a contraction when |zeta| is large
        zeta = mp.mpc(-mp.log(lam), 2)
        for _ in range(400): zeta = mp.log(zeta) - mp.log(lam)
        z0 = zeta/lam
    else:
        z0 = mp.mpc(0.5, 1.2)
    z = mp.findroot(lambda z: mp.exp(lam*z) - z, z0)
    assert abs(mp.exp(lam*z) - z) < mp.mpf(10)**-30 and 0 < lam*z.imag < mp.pi, (lam, z)
    return z
worst_a = worst_b = mp.inf
for lam in [0.3679, 0.37, 0.38, 0.5, 1, 2, 5, 20, 62.535, 1e3, 1e6, 1e9, 1.99e11]:
    lam = mp.mpf(lam); L = L_of(lam); y = lam*L.imag
    for xr in [0.05, 0.3, 1, 2, 10]:
        xs = xr*abs(L); d = L - xs
        ts = [mp.mpf(k)/400 for k in range(400)] + [1 - mp.mpf(10)**-k for k in range(3, 12)]
        a = min(mp.im((mp.log(xs + t*d)/lam - xs)/d) / (1 - t) for t in ts)   # Im G(t)/(1-t): must stay > 0
        b = min(-mp.im((mp.exp(lam*(xs + t*d)) - xs)/d) / (1 - t) for t in ts)  # signed distance of f(w_t) beyond l
        worst_a = min(worst_a, a); worst_b = min(worst_b, b)
        assert a > 0 and b > 0, (lam, xr, a, b)
    print(f'lam={mp.nstr(lam,6):>10}  y={mp.nstr(y,6):>8}  r=2pi/y={mp.nstr(2*mp.pi/y,5):>7}  ok')
print('all cases: gGamma inside H0, fGamma beyond l;  min ratios', mp.nstr(worst_a, 3), mp.nstr(worst_b, 3))
