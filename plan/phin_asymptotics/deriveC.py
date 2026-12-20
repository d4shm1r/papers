import numpy as np
from scipy.special import gamma
from coeffs import F, dF, L
beta = 2j*np.pi/L; gam = 1+beta
# Poincare function P at L: P(L z) = exp P(z), P(0)=L, P'(0)=1 ; p_k = L R_k/(L^k - L)
K = 80
p = np.zeros(K, complex); p[1] = 1
def expser(a):                     # exp of a power series with a[0]=0
    e = np.zeros(K, complex); e[0] = 1
    for k in range(1, K):          # e' = a' e  => k e_k = sum_j j a_j e_{k-j}
        e[k] = sum(j*a[j]*e[k-j] for j in range(1, k+1))/k
    return e
for k in range(2, K):
    p[k] = 0; R = expser(p)[k]     # with p_k = 0, [z^k] exp(Q) = R_k
    p[k] = L*R/(L**k - L)
print("max |p_k| for k>=60:", np.max(np.abs(p[60:])))
P  = lambda z: L + np.polyval(p[::-1], z) - p[0]
dP = lambda z: np.polyval((np.arange(K)*p)[:0:-1], z)
def chi(z, z0=None):
    s = z - L if z0 is None else z0
    for _ in range(60):
        ds = (P(s)-z)/dP(s); s -= ds
        if abs(ds) < 1e-16: break
    return s
# check P(Lz) = exp P(z)
t = 0.3+0.2j; print("Poincare check:", abs(P(L*t)-np.exp(P(t))))
# Pi(q) from tet at height y: G(x) = chi(F(x+iy)) e^{-L(x+iy)} = sum pi_k q^k
for y in (0.8, 1.0, 1.3):
    M = 64; x = np.arange(M)/M - 0.5; w = x + 1j*y
    Fw = F(w); G = np.array([chi(v) for v in Fw])*np.exp(-L*w)
    g = np.fft.fft(G*np.exp(-2j*np.pi*0)) / M
    # G(x) = sum_k pi_k e^{-2 pi k y} e^{2 pi i k x}; x starts at -0.5 -> phase (-1)^k
    k = np.fft.fftfreq(M, 1/M).astype(int)
    pik = g*np.exp(2*np.pi*k*y)*(-1.0)**k
    print(f"y={y}: pi0 = {pik[0]:.12f}  pi1 = {pik[1]:.12f}  pi2 = {pik[2]:.8f}  |pi_-1 e^-2piy| = {abs(g[-1]):.1e}")
pi0, pi1 = pik[0], pik[1]
print("theta1 = pi1/pi0 =", pi1/pi0)
# branch constant: ell = log zeta on the w-branch, lam = Log(1 - z/L); c = ell - lam
def slog_path(z0, steps=400):
    s = -1.0+0j
    for t in np.linspace(0, 1, steps+1)[1:]:
        z = t*z0
        for _ in range(40):
            ds = (F(s)[0]-z)/dF(s)[0]; s -= ds
            if abs(ds) < 1e-15: break
    return s
D = -2*np.exp(L/2)*(pi1/pi0)*np.exp(-beta*np.log(pi0))
for z0 in [0.9*L, 0.96*L, L - 0.06*L/abs(L)*np.exp(0.7j), L - 0.06*L/abs(L)*np.exp(-0.7j)]:
    w0 = slog_path(z0); q0 = np.exp(2j*np.pi*w0)
    ze = chi(z0)
    Piq = pi0 + pi1*q0 + pik[2]*q0**2
    ell = L*w0 + np.log(Piq)              # log zeta on the branch of w
    ell_chk = np.log(ze)                  # principal, to see the 2 pi i offset
    c = ell - np.log(ze/(z0-L)) - np.log(1 - z0/L)
    m = (c - np.log(-L))/(2j*np.pi)
    print(f"z0={z0:.4f}: Im w0={w0.imag:.3f} |q0|={abs(q0):.1e}  c = {c:.10f}  (c - Log(-L))/2pi i = {m:.6f}")
mm = np.round(m.real)
c = np.log(-L) + 2j*np.pi*mm
A = D*np.exp(gam*c)
C = A/gamma(-gam)
print(f"\nD = {D:.10f}\nA (coefficient of (1-z/L)^gamma) = {A:.10f}\nC = A/Gamma(-gamma) = {C:.8f}   |C| = {abs(C):.6f}  arg = {np.angle(C):.6f}")
np.save('C_derived.npy', np.array([C, A, pi0, pi1]))
