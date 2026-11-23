r"""
matrix_bordering.py -- 2026-11-23.  The bordering identity for the matrix slog (MATRIX-SLOG.md, "Bordering").

  a_{N+1} = a_N - lambda_N W_N,   lambda_N = rho_N / sigma_N = -s_{N+1}^{(N+1)},
  d_N   := a_N o exp - a_N - 1  = rho_N   x^N + O(x^{N+1}),
  W_N   := the monic polynomial of degree N+1 with W_N(0) = 0 and  W_N o exp - W_N = sigma_N x^N + O(x^{N+1}),
  sigma_N = det M_{N+1} / det M_N  (Schur complement).
In coordinates: W_N = x^{N+1} - V_N with M_N v = c_N, (c_N)_n = (N+1)^n/n!.
Run: PYTHONPATH=$HOME/book/numerics/.venv/lib/python3.12/site-packages python3 matrix_bordering.py
"""
import numpy as np
import mpmath as mp
from flint import arb, arb_mat, ctx

L = complex(0.3181315052047641, 1.3372357014306895); aL = abs(L)


def system(N):
    M = arb_mat(N, N); fact = arb(1)
    for n in range(N):
        if n > 0: fact *= n
        for k in range(1, N + 1):
            M[n, k - 1] = arb(k) ** n / fact - (1 if k == n else 0)
    return M


def border(N, prec=None):
    """Return (s^(N), s^(N+1), W_N coefficients, rho_N, sigma_N) as mpmath numbers."""
    ctx.prec = prec or (4 * N + 300)
    M = system(N); M1 = system(N + 1)
    B = arb_mat(N, 2); B[0, 0] = 1
    fact = arb(1)
    for n in range(N):
        if n > 0: fact *= n
        B[n, 1] = arb(N + 1) ** n / fact
    X = M.solve(B)
    b1 = arb_mat(N + 1, 1); b1[0, 0] = 1
    s1 = M1.solve(b1)
    cv = lambda a: mp.mpf(a.mid().str(60, radius=False))
    s = [mp.mpf(0)] + [cv(X[k, 0]) for k in range(N)]
    v = [mp.mpf(0)] + [cv(X[k, 1]) for k in range(N)]
    sN1 = [mp.mpf(0)] + [cv(s1[k, 0]) for k in range(N + 1)]
    W = [-vk for vk in v] + [mp.mpf(1)]               # W_N = x^{N+1} - V_N
    # rho_N = [x^N](a_N o exp - a_N),  sigma_N = [x^N](W_N o exp - W_N)
    fN = mp.factorial(N)
    rho = mp.fsum(s[k] * mp.mpf(k) ** N for k in range(1, N + 1)) / fN - s[N]
    sig = mp.fsum(W[k] * mp.mpf(k) ** N for k in range(1, N + 2)) / fN - W[N]
    return s, sN1, W, rho, sig


def main():
    mp.mp.dps = 60
    print('check of the identity a_{N+1} = a_N - (rho/sigma) W_N, and the sizes that decide L3:')
    print(f'{"N":>4} {"identity err":>12} {"lambda_N":>11} {"|lambda||L|^(N+1)":>17} {"rho_N":>10} {"sigma_N":>10} '
          f'{"max_k|lam W_k||L|^k":>19} {"argmax k":>8}')
    rows = []
    for N in [10, 20, 30, 40, 60, 80, 120, 160, 200]:
        s, sN1, W, rho, sig = border(N)
        lam = rho / sig
        pred = [s[k] - lam * W[k] for k in range(N + 1)] + [-lam * W[N + 1]]
        err = max(abs(pred[k] - sN1[k]) for k in range(N + 2))
        wn = [abs(lam * W[k]) * mp.mpf(aL) ** k for k in range(1, N + 2)]
        km = int(np.argmax([float(x) for x in wn])) + 1
        rows.append((N, float(lam), float(abs(lam) * aL ** (N + 1)), float(max(wn)), km))
        print(f'{N:4d} {float(err):12.1e} {float(lam):+11.3e} {float(abs(lam) * aL ** (N + 1)):17.3e} {float(rho):+10.2e} '
              f'{float(sig):+10.2e} {float(max(wn)):19.3e} {km:8d}', flush=True)
    R = np.array([(r[0], r[3]) for r in rows])
    g = np.polyfit(np.log(R[4:, 0]), np.log(R[4:, 1]), 1)
    print(f'\nweighted increment norm ~ N^{g[0]:.3f}  (L3 needs the sum over N to converge: exponent < -1)')


if __name__ == '__main__':
    main()
