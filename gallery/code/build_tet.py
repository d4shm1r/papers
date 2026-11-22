"""Chebyshev table of Kneser's tet on [-1,0] from ~/book/numerics/kneser_complex_tet.T (floating point)."""
import sys, os, numpy as np
sys.path.insert(0, os.path.expanduser('~/book/numerics'))
import kneser_complex_tet as KT
N = 64
k = np.arange(N); u = np.cos(np.pi*(k+0.5)/N)        # Chebyshev nodes on [-1,1]
x = (u - 1)/2                                        # -> [-1,0]
y = np.array([KT.T(float(t)).real for t in x])
c = np.polynomial.chebyshev.chebfit(u, y, N-1)
np.savez(os.path.join(os.path.dirname(__file__), '..', 'data', 'tet_cheb.npz'), c=c)
print('tail coeffs', np.abs(c[-8:]))
