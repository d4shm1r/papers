import numpy as np
from scipy.special import gamma
import deriveC as d            # reuses P, dP, chi, pi0, pi1 (reruns ~1 min)
L = d.L; b = 2j*np.pi/L; g = 1+b
C, A, pi0, pi1 = np.load('C_derived.npy'); th = pi1/pi0
pref = -2*th*np.exp(-b*np.log(pi0))*np.exp(L/2)*np.exp(b*np.log(-L))
def G1_of_u(u):                 # G1 = (-L)^b e^b * Psi_t(chi,0),  Psi_t(zeta,0) = -2 th pi0^-b e^{L/2} zeta P'(e^{L/2} zeta)
    z = L*(1-u); ch = d.chi(z); e = ch/(z-L)
    return pref*np.exp(b*np.log(e))*ch*d.dP(np.exp(L/2)*ch)
M = 64; r = 0.05; us = r*np.exp(2j*np.pi*np.arange(M)/M)
c = np.fft.fft([G1_of_u(u) for u in us])/M/r**np.arange(M)
g1, g2, g3 = c[1], c[2], c[3]
print("g0 (should be 0):", abs(c[0]))
print("g1 =", g1, "  vs A from deriveC:", A)
print("g2 =", g2, " g3 =", g3)
K1K0 = g*(g+1)/2 - (g+1)*g2/g1
print("predicted K1/K0 = gamma(gamma+1)/2 - (gamma+1) g2/g1 =", K1K0, "   fit: 8.33 + 12.9i")
np.save('g123.npy', np.array([g1,g2,g3]))
