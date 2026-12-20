#!/usr/bin/env python3
"""Independent check of the numbers of 'The half-exponential function' (papers/hexp), 2026-12-02.

Kneser's tetration by Kouznetsov's Cauchy-integral scheme (Math. Comp. 78 (2009) 1647-1670), solved by Newton's method.
Nothing from the record enters: not the glued chart, not plan/kneser_series.npz (read only at the end, to compare).
  F holomorphic on |Re z| <= 1,  F(z+1) = exp F(z),  F -> L (Im z -> +inf),  F -> conj L (Im z -> -inf).
  Unknown: F on the imaginary axis (composite Gauss-Legendre nodes on [-A, A]). Cauchy's formula on the rectangle
  |Re t| = 1, |Im t| <= A, with F(1+iy) = exp F(iy), F(-1+iy) = log F(iy), and F = L, conj L on the top, bottom edges.
  F(0) = 1 is imposed as one extra equation (translates of F solve the same system).
  kappa = F o (F^{-1} + 1/2) does not depend on that normalisation.
Start: F(iy) = L + (1 - L) e^{iLy} (y >= 0), the leading term of the asymptotics with F(0) = 1. No other input.
Run:  python3 code/cauchy_check.py        (in papers/hexp; about 5 min; writes code/cauchy_check.out)
"""
import math, os, sys
import numpy as np
from scipy.special import lambertw
from scipy.optimize import minimize_scalar

HERE = os.path.dirname(os.path.abspath(__file__))
L = complex(-lambertw(-1, 0)); L = complex(L.real, abs(L.imag)); Lb = L.conjugate()     # Im L > 0
A = 26.0
OUT = []


def say(s=""):
    print(s, flush=True); OUT.append(s)


def nodes():
    g, w = np.polynomial.legendre.leggauss(16)
    edges = np.concatenate([np.linspace(-A, -6, int(A - 6) + 1), np.linspace(-6, 6, 61)[1:], np.linspace(6, A, int(A - 6) + 1)[1:]])
    Y, W = [], []
    for a, b in zip(edges[:-1], edges[1:]):
        Y.append((a + b) / 2 + (b - a) / 2 * g); W.append((b - a) / 2 * w)
    return np.concatenate(Y), np.concatenate(W)


Y, W = nodes()


def edge_terms(z):
    z = np.asarray(z, complex)
    top = L / (2j * np.pi) * (np.log(-1 + 1j * A - z) - np.log(1 + 1j * A - z))
    bot = Lb / (2j * np.pi) * (np.log(1 - 1j * A - z) - np.log(-1 - 1j * A - z))
    return top + bot


def cauchy(f, z):
    z = np.atleast_1d(np.asarray(z, complex))
    Kr = 1.0 / ((1 + 1j * Y)[None, :] - z[:, None]); Kl = 1.0 / ((-1 + 1j * Y)[None, :] - z[:, None])
    return (Kr @ (W * np.exp(f)) - Kl @ (W * np.log(f))) / (2 * np.pi) + edge_terms(z)


def solve(it=40, tol=2e-15):
    yy = np.abs(Y); fu = L + (1 - L) * np.exp(1j * L * yy)
    f = np.where(Y >= 0, fu, np.conj(fu))
    z = 1j * Y; N = len(Y)
    Kr = 1.0 / ((1 + 1j * Y)[None, :] - z[:, None]); Kl = 1.0 / ((-1 + 1j * Y)[None, :] - z[:, None]); E = edge_terms(z)
    k0r = 1.0 / (1 + 1j * Y); k0l = 1.0 / (-1 + 1j * Y); E0 = complex(edge_terms(0.0))
    for k in range(it):
        ef, lf = np.exp(f), np.log(f)
        R = (Kr @ (W * ef) - Kl @ (W * lf)) / (2 * np.pi) + E - f
        r0 = (k0r @ (W * ef) - k0l @ (W * lf)) / (2 * np.pi) + E0 - 1.0
        d = max(np.max(np.abs(R)), abs(r0))
        if d < tol: break
        Jm = (Kr * (W * ef)[None, :] - Kl * (W / f)[None, :]) / (2 * np.pi) - np.eye(N)
        j0 = (k0r * W * ef - k0l * W / f) / (2 * np.pi)
        df = np.linalg.lstsq(np.vstack([Jm, 10 * j0[None, :]]), -np.concatenate([R, [10 * r0]]), rcond=None)[0]
        lam = 1.0
        while np.max(np.abs(df * lam)) > 0.3: lam /= 2
        f = f + lam * df
        print(f"  Newton {k}: residual {d:.1e}, damping {lam}", flush=True)
    return f, k, d


if __name__ == "__main__":
  f, nit, res = solve()
  np.savez(os.path.join('/home/dashmir/papers/plan/phin_asymptotics', 'fsol.npz'), f=f, Y=Y, W=W)
  print("saved")
