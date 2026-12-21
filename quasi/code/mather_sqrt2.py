#!/usr/bin/env python3
"""Mather invariant of f(x) = b^x on [p, q] for 1 < b < e^(1/e) (default b = sqrt 2, p = 2, q = 4).

A_L = log(K_L)/log(lam): Koenigs chart at the attracting end p (lam = f'(p) < 1), A_L(f x) = A_L(x) + 1.
A_R = log|K_R|/log(mu): Koenigs chart at the repelling end q (mu = f'(q) > 1), built from the inverse map.
theta(u) = A_R(A_L^{-1}(u)) - u is 1-periodic; it is the Mather invariant modulo translations.
Prints ||theta||_* = (max - min)/2, the first Fourier coefficients, and the fast-gluing bound of the paper.
"""
import sys
from mpmath import mp, mpf, log, exp, findroot, cos, sin, pi, quad
mp.dps = int(sys.argv[2]) if len(sys.argv) > 2 else 80
b = mpf(sys.argv[1]) if len(sys.argv) > 1 else mp.sqrt(2)
lb = log(b)
f = lambda x: exp(x*lb)
finv = lambda y: log(y)/lb
# real fixed points of b^x: x = b^x
def bisect(g, a, c):
    ga = g(a)
    for _ in range(int(mp.prec) + 10):
        m = (a + c)/2; gm = g(m)
        if (gm > 0) == (ga > 0): a, ga = m, gm
        else: c = m
    return (a + c)/2
e1 = 1/lb   # f(x) - x has its minimum at x = 1/log b, between the fixed points
p = bisect(lambda x: f(x)-x, mpf(1), e1); q = bisect(lambda x: f(x)-x, e1, mpf(50))
lam, mu = p*lb, q*lb
N = int(mp.dps*3.4/abs(float(log(lam)))) + 20
M = int(mp.dps*3.4/float(log(mu))) + 20
# iterate the displacement from the fixed point, without cancellation:
# f(p+y) - p = p*expm1(y log b) since b^p = p;  f^{-1}(q+z) - q = log1p(z/q)/log b
def KL(x):
    y = x - p
    for _ in range(N): y = p*mp.expm1(y*lb)
    return y/lam**N
def KR(x):
    z = x - q
    for _ in range(M): z = mp.log1p(z/q)/lb
    return z*mu**M
AL = lambda x: log(KL(x))/log(lam)
AR = lambda x: log(-KR(x))/log(mu)
x0 = (p+q)/2; u0 = AL(x0)
def ALinv(u):
    return bisect(lambda x: AL(x) - u, p + (q-p)*mpf('1e-9'), q - (q-p)*mpf('1e-9'))
K = 64
us = [u0 + mpf(j)/K for j in range(K)]
th = []
for u in us:
    x = ALinv(u)
    th.append(AR(x) - u)
c0 = sum(th)/K
dev = [t - c0 for t in th]
c1 = 2*abs(sum(d*mp.expjpi(-2*mpf(j)/K) for j, d in enumerate(dev))/K)
c2 = 2*abs(sum(d*mp.expjpi(-4*mpf(j)/K) for j, d in enumerate(dev))/K)
norm = (max(dev) - min(dev))/2
print(f"b = {mp.nstr(b,12)}  p = {mp.nstr(p,12)}  q = {mp.nstr(q,12)}  lam = {mp.nstr(lam,12)}  mu = {mp.nstr(mu,12)}")
print(f"||theta||_* = {mp.nstr(norm,6)}   |theta_1| = {mp.nstr(c1,6)}   |theta_2| = {mp.nstr(c2,6)}")
print(f"periodicity check |theta(u0+1) - theta(u0)| = {mp.nstr(abs(AR(ALinv(u0+1)) - u0 - 1 - th[0]),3)}")
print(f"heuristic e^(-4 pi^2/(log mu - log lam)) = {mp.nstr(exp(-4*pi**2/(log(mu)-log(lam))),6)}")
print(f"fast-gluing upper bound on delta (Prop. 7.3): 2||theta||_* = {mp.nstr(2*norm,6)}")
