"""Group B: the disc condition along the flow and across bases; tower thresholds; small bases."""
import numpy as np, matplotlib.pyplot as plt, mpmath as mp
from scipy.special import lambertw
from core import *

# B1 disc margin along the flow f_t = exp^t: exponents t L + 2 pi i k; d(t) = min_k |l - pi i| - pi
t = np.linspace(0.01, 10, 2000)
ks = np.arange(-4, 5)
D = np.array([[abs(tt * L + 2j * np.pi * k - 1j * np.pi) - np.pi for k in ks] for tt in t])
fig, ax = plt.subplots(figsize=(6.4, 3.6))
for j, k in enumerate(ks):
    if k in (0, -1, -2):
        c = {0: S[0], -1: S[1], -2: S[2]}[k]
        ax.plot(t, D[:, j], color=c, lw=1.0, ls='--', alpha=0.8, label=r'$k=%d$' % k)
d = D.min(axis=1)
ax.plot(t, d, color=INK, lw=1.8, label='minimum')
ax.axhline(0, color=MUTED, lw=0.9)
ax.fill_between(t, d, 0, where=d <= 0, color=S[0], alpha=0.12, lw=0)
tstar = 2 * np.pi * L.imag / abs(L) ** 2
A, B = abs(L) ** 2, -2 * 3 * np.pi * L.imag; Cc = 8 * np.pi ** 2
r = np.sort(np.roots([A, B, Cc]).real)
for v, s, dx in [(tstar, r'$t^*=%.4f$' % tstar, -62), (r[0], '%.3f' % r[0], 3), (r[1], '%.3f' % r[1], 3)]:
    ax.axvline(v, color=MUTED, lw=0.7, ls=':'); lab(ax, v, 2.6, s, xytext=(dx, 0), textcoords='offset points')
ax.set_ylim(-3.3, 3.2); ax.set_xlabel('$t$'); ax.set_ylabel(r'$\min_k|tL+2\pi i k-\pi i|-\pi$')
ax.legend(loc='lower right', ncol=4)
save(fig, 'b1_flow_disc')
print('t*', tstar, 'window', r)

# B2 huge bases: l = Log m + 2 pi i k, m = -W0(-ln b); margin vs lnln b
llb = np.linspace(np.log(np.log(1.5)), 30, 1500)
lnb = np.exp(llb)
m = -lambertw(-lnb, 0)
ell0 = np.log(m)
marg = np.min([np.abs(ell0 + 2j * np.pi * k - 1j * np.pi) - np.pi for k in range(-3, 4)], axis=0)
fig, axs = plt.subplots(1, 2, figsize=(7.4, 3.3))
ax = axs[0]
ax.plot(llb, ell0.real, color=S[0], label=r'$\mathrm{Re}\,\ell$')
ax.plot(llb, np.abs(ell0.imag), color=S[1], label=r'$|\mathrm{Im}\,\ell|$')
ax.axhline(np.pi, color=MUTED, lw=0.8, ls=':'); lab(ax, 0, np.pi, r'$\pi$', xytext=(0, 3), textcoords='offset points')
ax.set_xlabel(r'$\ln\ln b$'); ax.legend(loc='upper left')
ax = axs[1]
ax.plot(llb, marg, color=INK, lw=1.6)
ax.axhline(0, color=MUTED, lw=0.9)
z = llb[np.argmax(marg > 0)]
ax.axvline(26.01934, color=S[1], lw=0.9, ls='--'); lab(ax, 26.01934, -2.0, r'$26.019$', xytext=(-38, 0), textcoords='offset points')
ax.fill_between(llb, marg, 0, where=marg <= 0, color=S[0], alpha=0.12, lw=0)
ax.set_xlabel(r'$\ln\ln b$'); ax.set_ylabel(r'$\min_k|\ell_k-\pi i|-\pi$')
save(fig, 'b2_huge_bases')
print('crossing lnln b', z)

# B3 towers ^n a against a, with the levels y=n and the thresholds t_n
def tower(a, n):
    v = np.ones_like(a)
    for _ in range(n): v = a ** v
    return v
a = np.linspace(1.3, 2.1, 1500)
fig, ax = plt.subplots(figsize=(6.4, 3.9))
cols = [S[0], S[1], S[2], S[6], S[4]]
for n, c in zip(range(2, 7), cols):
    y = tower(a, n); ax.plot(a, y, color=c, label=r'${}^{%d}a$' % n)
    ax.axhline(n, color=c, lw=0.6, ls=':')
    tn = a[np.argmax(y > n)]
    ax.plot([tn], [n], 'o', ms=5, color=c, mec='white', mew=1.2)
ax.axvline(ETA, color=MUTED, lw=0.8, ls='--'); lab(ax, ETA, 6.6, r'$\eta=e^{1/e}$', xytext=(-44, 0), textcoords='offset points')
ax.axvline(1.6350784746, color=S[1], lw=0.8, ls='--'); lab(ax, 1.635, 6.6, r'$b^*$', xytext=(3, 0), textcoords='offset points')
ax.set_ylim(1, 7); ax.set_xlabel('$a$'); ax.legend(loc='upper left')
save(fig, 'b3_towers')

# B4 ^n a - n against n near b*
fig, ax = plt.subplots(figsize=(6.4, 3.5))
n = np.arange(1, 9)
for av, c in zip([1.60, 1.62, 1.6350784746, 1.65, 1.70], [S[0], S[2], S[1], S[6], S[3]]):
    v = [tower(np.array([av]), k)[0] - k for k in n]
    ax.plot(n, v, '-o', ms=4, color=c, lw=1.4, label=r'$a=%s$' % ('b^*' if abs(av - 1.6350784746) < 1e-6 else '%.2f' % av))
ax.axhline(0, color=MUTED, lw=0.9)
ax.set_ylim(-3, 2.5); ax.set_xlabel('$n$'); ax.set_ylabel(r'${}^{n}a-n$'); ax.legend(loc='lower left', ncol=2)
save(fig, 'b4_tower_gap')

# B5 t_n convergence (numerics/counterexamples/tn.out, __float128)
T = np.loadtxt(os.path.expanduser('~/book/numerics/counterexamples/tn.out'))
fig, axs = plt.subplots(1, 2, figsize=(7.4, 3.2))
ax = axs[0]
ax.loglog(T[:, 0], T[:, 1], 'o', ms=3.5, color=S[0], label=r'$t_n-\eta$')
A = 2 * np.pi ** 2 * ETA / np.e
ax.loglog(T[:, 0], A / T[:, 0] ** 2, color=S[1], lw=1, ls='--', label=r'$A/n^2$')
ax.set_xlabel('$n$'); ax.legend()
ax = axs[1]
ax.semilogx(T[:, 0], T[:, 2], '-o', ms=3.5, color=S[0], label=r'$n^2(t_n-\eta)$')
ax.axhline(A, color=S[1], lw=1, ls='--'); lab(ax, 60, A, r'$A=2\pi^2\eta/e=%.5f$' % A, xytext=(0, 4), textcoords='offset points')
ax.set_xlabel('$n$'); ax.legend(loc='lower right')
save(fig, 'b5_tn')

# B6 regular tetration for bases below eta
x = np.linspace(-1.95, 14, 160)
fig, ax = plt.subplots(figsize=(6.4, 3.8))
for bv, c in zip([1.1, 1.2, 1.3, np.sqrt(2), 1.44], BLUES[1:] + [S[1]]):
    y = tet_reg(x, bv, dps=30); q = lfp(bv)
    ax.plot(x, y, color=c, label=(r'$b=\sqrt{2}$' if abs(bv - np.sqrt(2)) < 1e-9 else r'$b=%.2f$' % bv))
    ax.axhline(q, color=c, lw=0.6, ls=':')
ax.set_ylim(-2.5, 2.7); ax.set_xlabel('$x$'); ax.set_ylabel(r'$\mathrm{tet}_b(x)$'); ax.legend(loc='lower right', ncol=2)
save(fig, 'b6_small_bases')

# B7 complete monotonicity: |F^(k)| for b = sqrt2
mp.mp.dps = 40
b = mp.sqrt(2); lb = mp.log(b); q = mp.mpf(2); lam = q * lb; eps = mp.mpf(10) ** -20
def sig(z):
    n = 0; w = mp.mpf(z)
    while abs(w - q) > eps: w = b ** w; n += 1
    return (w - q) / lam ** n
s1 = sig(1)
def F(t):
    s = s1 * lam ** t; k = 0
    while abs(s * lam ** k) > eps: k += 1
    w = q + s * lam ** k
    for _ in range(k): w = mp.log(w) / lb
    return w
xs = np.linspace(-1.8, 10, 60)
fig, ax = plt.subplots(figsize=(6.4, 3.6))
for k, c in zip(range(1, 5), [S[0], S[1], S[2], S[6]]):
    v = np.array([float(mp.diff(F, mp.mpf(float(t)), k)) for t in xs])
    sgn = '+' if (k % 2) else '-'
    ax.semilogy(xs, np.abs(v), color=c, label=r"$%sF^{(%d)}$" % ('' if k % 2 else '-', k))
    print(k, 'sign ok' if np.all(np.sign(v) == (1 if k % 2 else -1)) else 'SIGN FAIL')
ax.set_xlabel('$x$'); ax.legend(loc='upper right')
save(fig, 'b7_cm')
