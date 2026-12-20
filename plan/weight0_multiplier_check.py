#!/usr/bin/env python3
"""Weight-0 transfer of Unal (Zenodo 25332789) to the matrix slog: the two checks that use numbers.

1. Multiplier of the n*t bounded case. With F = e^{eps v} Q, Q K-periodic, the rectangle identity gives
     0 = int |U(k)|^2 e^{-B} 2 m(k) dk,
     m = cos(pi eps) cosh(eps*sigma + k(tau-pi)) - cosh(k pi) cos(eps(tau-pi) - k sigma),   K = sigma + i tau.
   Needed: m > 0 for all real k, for ONE eps in (0, gamma), gamma < 1/2.
   Small eps: m ~ (eps^2 + k^2)(|K - i pi|^2 - pi^2)/2 > 0.
2. Non-singularity: det(M_N) >= 1 (Unal Lemma 3 with nodes 1..N instead of 0..n-1), exact.
"""
from fractions import Fraction
from math import factorial
import numpy as np
from mpmath import mp, lambertw, pi
mp.dps = 30
L = -lambertw(-1, -1); L = L if L.imag > 0 else L.conjugate()
K = 2j*pi/(1 - L/(2j*pi)); s, t = float(K.real), float(K.imag); D = K - 2j*pi
print("K =", mp.nstr(K, 12), " |K-i pi|^2 - pi^2 =", mp.nstr(abs(K-1j*pi)**2 - pi**2, 8),
      " |D|^2/Im D =", mp.nstr(abs(D)**2/D.imag, 8), "(times gamma must avoid 2 pi Z)")
k = np.linspace(-40, 40, 1600001)
for e in (0.01, 0.05, 0.1, 0.2, 0.25, 0.3, 0.4, 0.45, 0.49):
    B = e*s + k*(t-np.pi)
    r = np.cos(np.pi*e) - np.exp(np.logaddexp(k*np.pi, -k*np.pi) - np.logaddexp(B, -B))*np.cos(e*(t-np.pi) - k*s)
    i = r.argmin(); print(f"eps {e:5}: min m/cosh B = {r[i]: .6f} at k = {k[i]: .5f}", "OK" if r[i] > 0 else "FAILS")

def det(N):
    A = [[Fraction(kk**n, factorial(n)) - (kk == n) for kk in range(1, N+1)] for n in range(N)]
    d = Fraction(1)
    for c in range(N):
        p = next((r for r in range(c, N) if A[r][c] != 0), None)
        if p is None: return Fraction(0)
        if p != c: A[c], A[p] = A[p], A[c]; d = -d
        d *= A[c][c]
        for r in range(c+1, N):
            f = A[r][c]/A[c][c]
            if f: A[r] = [x - f*y for x, y in zip(A[r], A[c])]
    return d
ds = [det(N) for N in range(1, 31)]
print("det M_N, N=1..8:", [str(x) for x in ds[:8]], " all >= 1 for N <= 30:", all(x >= 1 for x in ds))
