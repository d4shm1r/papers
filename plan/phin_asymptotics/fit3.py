import numpy as np
from scipy.special import lambertw, gamma
L = complex(-lambertw(-1,0)); L = complex(L.real, abs(L.imag)); a = 2+2j*np.pi/L; g = a-1
p = np.load('phin_r1.35_M16384.npy')
n = np.arange(40, 101); J = 4; cols=[]
for j in range(J):
    z = L**(-n)*n**(-a-j); cols += [z.real, -z.imag]
B = np.array(cols).T; w = 1/np.abs(L**(-n)*n**(-a.real))
sol,*_ = np.linalg.lstsq(B*w[:,None], p[n]*w, rcond=None); K = sol[0::2]+1j*sol[1::2]
C = K[0]/2
print("K_j (phi_n ~ Re sum K_j L^-n n^{-alpha-j}):", np.round(K,3))
print(f"C = K0/2 = {C:.4f}   |C| = {abs(C):.4f}  arg C = {np.angle(C):.4f}")
print(f"relative corrections K1/K0 = {K[1]/K[0]:.3f}, K2/K0 = {K[2]/K[0]:.2f}")
s = C*gamma(-g)   # phi ~ s (1 - z/L)^gamma + conj, since [z^n](1-z/L)^g ~ L^-n n^{-g-1}/Gamma(-g)
print(f"singular term at L: phi(z) = regular + s (1 - z/L)^gamma + ...,  gamma = 1 + 2 pi i/L = {g:.4f},  s = {s:.4e}")
print("\n n   phi_n            leading term only    rel err   with 4 terms rel err")
for m in [10,20,30,50,70,100]:
    lead = 2*(C*L**(-m)*m**(-a)).real
    full = sum((K[j]*L**(-m)*m**(-a-j)).real for j in range(J))
    sc = abs(L**(-m)*m**(-a.real))*abs(K[0])
    print(f"{m:3d}  {p[m]: .6e}   {lead: .6e}   {abs(lead-p[m])/sc:.1e}     {abs(full-p[m])/sc:.1e}")
