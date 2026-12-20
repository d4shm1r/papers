import sys, numpy as np
from scipy.special import lambertw
d = np.load('fsol.npz'); f, Y, W = d['f'], d['Y'], d['W']
L = complex(-lambertw(-1, 0)); L = complex(L.real, abs(L.imag)); Lb = L.conjugate(); A = 26.0
ef, lf = W*np.exp(f), W*np.log(f)
def edge(z):
    return L/(2j*np.pi)*(np.log(-1+1j*A-z)-np.log(1+1j*A-z)) + Lb/(2j*np.pi)*(np.log(1-1j*A-z)-np.log(-1-1j*A-z))
def F0(z):
    z = np.atleast_1d(np.asarray(z, complex))
    Kr = 1.0/((1+1j*Y)[None,:]-z[:,None]); Kl = 1.0/((-1+1j*Y)[None,:]-z[:,None])
    return (Kr@ef - Kl@lf)/(2*np.pi) + edge(z)
def F(z):
    z = np.atleast_1d(np.asarray(z, complex)); k = np.round(z.real).astype(int); v = F0(z-k)
    for i in range(len(z)):
        for _ in range(max(k[i],0)): v[i] = np.exp(v[i])
        for _ in range(max(-k[i],0)): v[i] = np.log(v[i])
    return v
def dF(z, h=1e-5):
    return (F(z+h)-F(z-h))/(2*h)
def phi_circle(r, M):
    th = np.pi*np.arange(M//2+1)/(M//2)          # upper half circle, conj symmetry
    xs = r*np.exp(1j*th); sig = np.zeros(len(xs), complex)
    s = 0.0+0j
    for i, x in enumerate(xs):
        for _ in range(30):
            ds = (F(s)[0]-x)/dF(s)[0]; s -= ds
            if abs(ds) < 1e-15: break
        sig[i] = s
    ph = F(sig+0.5)
    full = np.concatenate([ph, np.conj(ph[-2:0:-1])])
    return np.fft.fft(full)/M, sig
if __name__ == "__main__":
    r, M = float(sys.argv[1]), int(sys.argv[2])
    c, sig = phi_circle(r, M)
    n = np.arange(M); phin = (c/r**n).real
    print("max |Im c_n| =", np.max(np.abs(c.imag[:M//2])), " max Im sigma", sig.imag.max(), "Re range", sig.real.min(), sig.real.max())
    np.save(f'phin_r{r}_M{M}.npy', phin[:M//2])
    for k in range(13): print(k, f"{phin[k]:.15f}")
