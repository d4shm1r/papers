#!/usr/bin/env python3
"""H1 (LEMMA-P-GATE §15), numerical side-checks, 2026-12-06. K = 3 class: c2 >= 0, 0 <= c3 <= c2^2/3.
(1) |R(u)| on the closed first quadrant, R = 1 + c2 u + c3 u^2 (the proof uses >= 3/4).
(2) the band lemma: no fixed point of f = e^z + c2 e^{2z} + c3 e^{3z} with Im z in [pi/2, 2pi/3].
RESULT: (1) min |R| = 1.000 over 3000 random classes (so >= 1 appears true; >= 3/4 is proved).
        (2) 1,032,665 converged Newton fixed points (300 random classes, c2 in [1e-3, 1e6]): none in the band.
            Fixed points with Im z in (2pi/3, pi) do exist (e.g. c2 = 40.4, s = 0.95: z = -1.566 + 2.830i); they are not in B0.
"""
import numpy as np
rng=np.random.default_rng(7)
# (1) |R(u)| >= 1/2 on the closed first quadrant, R = 1 + c2 u + c3 u^2, c3 <= c2^2/3
worst=np.inf
for _ in range(3000):
    c2=10**rng.uniform(-4,6); c3=rng.uniform(0,1)*c2*c2/3
    rr=np.logspace(-8,8,400)[:,None]; ph=np.linspace(0,np.pi/2,200)[None,:]
    u=rr*np.exp(1j*ph); worst=min(worst,np.abs(1+c2*u+c3*u*u).min())
print('min |R| on first quadrant:',worst)
# (2) band lemma: no fixed point with Im z in [pi/2, 2pi/3]; Newton from a dense start grid
hits=0; tot=0
for _ in range(300):
    c2=10**rng.uniform(-3,6); c3=rng.uniform(0,1)*c2*c2/3
    F=lambda z: np.exp(z)+c2*np.exp(2*z)+c3*np.exp(3*z)-z
    dF=lambda z: np.exp(z)+2*c2*np.exp(2*z)+3*c3*np.exp(3*z)-1
    with np.errstate(all='ignore'):
        Z=(np.linspace(-30,4,120)[:,None]+1j*np.linspace(0.05,3.1,60)[None,:]).ravel()
        for _ in range(100): Z=Z-F(Z)/dF(Z)
        ok=np.isfinite(Z)&(np.abs(F(Z))<1e-9)
        tot+=ok.sum(); hits+=(ok&(Z.imag>=np.pi/2-1e-9)&(Z.imag<=2*np.pi/3+1e-9)).sum()
print('converged fixed points:',tot,' with Im in [pi/2, 2pi/3]:',hits)
