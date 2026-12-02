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


f, nit, res = solve()
say(f"Cauchy scheme: A = {A}, {len(Y)} nodes, {nit} Newton steps, residual {res:.1e}")


def F(z):
    z = complex(z); n = 0
    while z.real > 0.5: z -= 1; n += 1
    while z.real < -0.5: z += 1; n -= 1
    v = cauchy(f, z)[0]
    for _ in range(n): v = np.exp(v)
    for _ in range(-n): v = np.log(v)
    return v


def Finv(y, x0=0.0):
    s = complex(x0)
    for _ in range(60):
        h = 1e-6; r = F(s) - y; s -= r / ((F(s + h) - F(s - h)) / (2 * h))
        if abs(r) < 1e-15: break
    return s


def taylor(fun, r, M=256):
    zz = r * np.exp(2j * np.pi * np.arange(M) / M)
    c = np.fft.fft(np.array([fun(z) for z in zz])) / M
    return (c / r ** np.arange(M)).real


x1 = Finv(1.0).real
tet = lambda w: F(w + x1)
kap = lambda x: F(Finv(x, Finv(x).real) + 0.5).real

rec = np.load(os.path.join(HERE, "..", "..", "plan", "kneser_series.npz"))
phi_rec, t_rec = rec["phi"].real, rec["t0"].real

kn = taylor(lambda z: F(Finv(np.exp(z), x1) - 0.5), 0.75)          # kappa(z) = F(F^{-1}(e^z) - 1/2)
say(f"kappa(0)  Cauchy {kn[0]:.16f}   glued chart {phi_rec[0]:.16f}   diff {kn[0] - phi_rec[0]:.1e}")
say(f"tet(1/2)  Cauchy {tet(0.5).real:.15f}   exp(kappa_0) {math.exp(kn[0]):.15f}")
say(f"tet(i)    Cauchy {tet(1j):.11f}")
tn = taylor(tet, 1.6, 512)
say("tet t_1..t_3   " + "  ".join(f"{tn[n]:.13f}" for n in (1, 2, 3)) + "   (record: " + "  ".join(f"{t_rec[n]:.13f}" for n in (1, 2, 3)) + ")")
say("t_n 2^n n (-1)^(n+1), n = 10, 20, 40:  " + "  ".join(f"{tn[n] * 2 ** n * n * (-1) ** (n + 1):.6f}" for n in (10, 20, 40)))
sl = taylor(lambda z: Finv(np.exp(z), x1) - x1 - 1, 0.45, 128)
say("slog s_1..s_3  " + "  ".join(f"{sl[n]:.13f}" for n in (1, 2, 3)))
say("Taylor coefficients of kappa: n, Cauchy (r = 0.75), glued chart, difference")
for n in range(25):
    say(f"  {n:2d} {kn[n]: .12e} {phi_rec[n]: .12e} {kn[n] - phi_rec[n]: .1e}")
say(f"max |difference|, n <= 24: {np.max(np.abs(kn[:25] - phi_rec[:25])):.1e}")
for x in (-1.0, -0.5, 0.25, 0.5, 1.0, 2.0, 3.0):
    say(f"kappa({x:g}) = {kap(x):.12f}")
for X in (5.0, 10.0, 20.0):
    say(f"kappa({X:g}) = {math.exp(kap(math.log(X))):.10g}")
say(f"kappa(-10) = {math.log(kap(math.exp(-10))):.10f}")
m = minimize_scalar(lambda x: kap(x) - x, bounds=(0, 0.5), method="bounded", options={"xatol": 1e-10})
say(f"min(kappa - id) = {m.fun:.10f} at x = {m.x:.8f}")
open(os.path.join(HERE, "cauchy_check.out"), "w").write("\n".join(OUT) + "\n")
