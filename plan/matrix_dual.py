#!/usr/bin/env python3
"""matrix_dual.py -- the matrix slog's top layer through the discrete-node factorisation (2026-12-20).
MATRIX-SLOG.md, "The top layer oscillates".  Numerical evidence from exact rational solutions; no proof.

On the nodes k = 1..N every vector is s_k = q(k) w_k with the Lagrange weights
    w_k = (-1)^{N-k} / ((k-1)! (N-k)!),
the form used for polynomials orthogonal on discrete nodes.  q is the part that carries information.
    r(N) = q(N-1)/q(N),   Z(N) = number of sign changes of q on the nodes.
Law fitted on N = 110..160:  r(N) = nu + a cot(pi (c N + delta)).

Run:  python3 matrix_dual.py                 fit and held-out test from matrix_dual.jsonl (fast)
      python3 matrix_dual.py --solve N ...   exact solutions, appended to the cache (N = 300: several minutes each;
                                             needs python-flint: PYTHONPATH=~/book/numerics/.venv/lib/python3.12/site-packages)
      python3 matrix_dual.py --zeros         certified zeros of R_N(z) = sum s_k/(z-k) = q(z)/prod(z-k) beside the nodes
"""
import json, math, os, sys
import numpy as np

CACHE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "matrix_dual.jsonl")
ABS_L = 1.3745570107437073


def exact(N):
    from flint import fmpq, fmpq_mat, fmpz, arb, ctx
    ctx.prec = 200
    fac = [fmpz(1)]
    for i in range(1, N + 1):
        fac.append(fac[-1] * i)
    M = fmpq_mat(N, N, [fmpq(fmpz(k) ** n - (fac[n] if k == n else 0)) for n in range(N) for k in range(1, N + 1)])
    sol = M.solve(fmpq_mat(N, 1, [fmpq(1 if n == 0 else 0) for n in range(N)]))
    s = [sol[i, 0] for i in range(N)]
    q = [s[k - 1] * fac[k - 1] * fac[N - k] * (-1) ** (N - k) for k in range(1, N + 1)]
    v, t = q[N - 2] / q[N - 1], s[N - 1]
    Z = sum((q[k] > 0) != (q[k - 1] > 0) for k in range(1, N))
    logs = float((abs(arb(t.p)) / arb(t.q)).log())
    return [N, float(arb(v.p) / arb(v.q)), Z, 1 if q[N - 1] > 0 else -1, (-logs - N * math.log(ABS_L) - math.log(N)) / N]


def zeros():
    """Beside each node k >= 2: R_N has opposite signs at k + e/2 and k + 2e, e = -s_k / (R_N without its k-th pole).
    Both points lie on the same side of k within distance 0.4, so no pole lies between them and there is a real zero."""
    from flint import arb, fmpq, fmpq_mat, fmpz, ctx
    ctx.prec = 2500
    for N in (30, 60, 100, 160):
        fac = [fmpz(1)]
        for i in range(1, N + 1):
            fac.append(fac[-1] * i)
        M = fmpq_mat(N, N, [fmpq(fmpz(k) ** n - (fac[n] if k == n else 0)) for n in range(N) for k in range(1, N + 1)])
        sol = M.solve(fmpq_mat(N, 1, [fmpq(1 if n == 0 else 0) for n in range(N)]))
        s = [arb(sol[i, 0].p) / arb(sol[i, 0].q) for i in range(N)]
        R = lambda z: sum((s[j - 1] / (z - j) for j in range(1, N + 1)), arb(0))
        missed, logs = [], []
        for k in range(2, N + 1):
            e = -s[k - 1] / sum((s[j - 1] / (k - j) for j in range(1, N + 1) if j != k), arb(0))
            a, b = R(k + e / 2), R(k + 2 * e)
            if not (abs(e) < 0.2 and ((a > 0 and b < 0) or (a < 0 and b > 0))):
                missed.append(k)
            logs.append(float(abs(e).log()) / math.log(10))
        print(f"N = {N}: certified beside {N - 1 - len(missed)} of {N - 1} nodes (not by this test: k = {missed}); "
              f"log10 distance {logs[N // 2 - 2]:.1f} at N/2, {logs[-1]:.1f} at N")


def main():
    if sys.argv[1:2] == ["--zeros"]:
        return zeros()
    if sys.argv[1:2] == ["--solve"]:
        with open(CACHE, "a") as f:
            for N in map(int, sys.argv[2:]):
                f.write(json.dumps(exact(N)) + "\n"); f.flush()
    D = {x[0]: x[1:] for x in map(json.loads, open(CACHE))}
    Ns = np.array([n for n in sorted(D) if 110 <= n <= 160]); r = np.array([D[n][0] for n in Ns])
    best = None
    for c in np.arange(0.4550, 0.4850, 0.0001):
        for d in np.arange(0, 1, 0.01):
            x = 1 / np.tan(np.pi * (c * Ns + d) + 1e-12); w = 1 / (1 + x * x)      # near-poles down-weighted
            A = np.column_stack([np.ones_like(x), x])
            sol = np.linalg.lstsq(A * w[:, None], r * w, rcond=None)[0]
            e = np.sum(((A @ sol - r) * w) ** 2)
            if best is None or e < best[0]:
                best = (e, c, d, sol)
    _, c, d, (nu, a) = best
    law = lambda n: nu + a / math.tan(math.pi * (c * n + d))
    base = float(np.median(r))
    print(f"fit on N = 110..160: c = {c:.4f}, delta = {d:.2f}, nu = {nu:.4f}, a = {a:.4f}")
    print(f"sign changes of q per unit N (independent count): {np.polyfit(Ns, [D[n][1] for n in Ns], 1)[0]:.4f}")
    held = [n for n in sorted(D) if n > 160]
    print("held out:   N   computed  law      constant")
    for n in held:
        print(f"          {n:4d}  {D[n][0]:8.4f}  {law(n):7.4f}  {base:.4f}")
    for name, g in (("law", law), ("constant", lambda n: base)):
        e = [abs(g(n) - D[n][0]) for n in held]
        print(f"  median error, {name}: {np.median(e):.4f}")
    print("values recorded on 2026-11-24 (fit over several j) against the law:")
    for n, v in ((200, .621), (300, .550), (400, .535), (600, .526)):
        print(f"          {n:4d}  {v:.3f}   {law(n):.3f}")
    T = [D[n][3] for n in D if n >= 200]
    print(f"top rate for N >= 200: {min(T):.4f} .. {max(T):.4f}")


if __name__ == "__main__":
    main()
