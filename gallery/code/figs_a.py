"""Group A: Kneser's tet, slog, fractional iterates of exp, the half-exponential."""
import numpy as np, matplotlib.pyplot as plt
from core import *

Q4 = -1.8503545
# A1 tet on (-2, 2.2) with the identity and the fixed point q4
x = np.linspace(-1.995, 2.15, 900); y = tet(x)
fig, ax = plt.subplots(figsize=(6.2, 3.8))
ax.plot(x, y, color=S[0], label=r'$\mathrm{tet}(x)$')
ax.plot([-3, 3], [-3, 3], color=MUTED, lw=1, ls='--', label=r'$y=x$')
ax.axvline(-2, color=MUTED, lw=0.8, ls=':')
ax.plot([Q4], [Q4], 'o', ms=5, color=S[1], mec='white', mew=1.2)
for xi in (-1, 0, 1, 2): ax.plot([xi], tet([xi]), 'o', ms=4, color=S[0], mec='white', mew=1)
lab(ax, Q4, Q4, r'$q_4=-1.8504$', xytext=(8, -10), textcoords='offset points')
lab(ax, -2, 7, r'$x=-2$', xytext=(4, 0), textcoords='offset points')
ax.set_xlim(-2.4, 2.3); ax.set_ylim(-3, 16); ax.set_xlabel('$x$'); ax.legend(loc='upper left')
save(fig, 'a1_tet')

# A2 log tet'(x)
x = np.linspace(-1.98, 2.0, 700)
fig, ax = plt.subplots(figsize=(6.2, 3.4))
ax.semilogy(x, dtet(x), color=S[0], label=r"$\mathrm{tet}'(x)$")
ax.semilogy([Q4], dtet([Q4]), 'o', ms=5, color=S[1], mec='white', mew=1.2)
lab(ax, Q4, dtet([Q4])[0], r"$\mathrm{tet}'(q_4)=%.4f$" % dtet([Q4])[0], xytext=(8, 4), textcoords='offset points')
m = dtet(x); i = np.argmin(m)
ax.semilogy([x[i]], [m[i]], 'o', ms=5, color=S[2], mec='white', mew=1.2)
lab(ax, x[i], m[i], r'min $%.4f$ at $x=%.3f$' % (m[i], x[i]), xytext=(6, 10), textcoords='offset points')
ax.set_xlabel('$x$'); ax.legend(loc='upper left')
save(fig, 'a2_dtet')
print('tet\' min', m[i], x[i], 'tet\'(q4)', dtet([Q4]))

# A3 slog on the line, with the floor -2 and the integer staircase
y = np.linspace(-8, 40, 1500)
fig, ax = plt.subplots(figsize=(6.2, 3.4))
ax.plot(y, slog(y), color=S[0], label=r'$\mathrm{slog}(y)$')
ax.axhline(-2, color=MUTED, lw=0.8, ls=':'); lab(ax, -7.5, -2, r'$-2$', xytext=(0, 4), textcoords='offset points')
for k, v in enumerate([0, 1, np.e, np.exp(np.e)]):
    ax.plot([v], [k - 1], 'o', ms=4, color=S[1], mec='white', mew=1)
ax.set_ylim(-2.5, 3)
ax.set_xlabel('$y$'); ax.legend(loc='lower right')
save(fig, 'a3_slog')

# A4 family exp^t, t = 0..1
x = np.linspace(-3, 2.6, 600)
fig, ax = plt.subplots(figsize=(6.2, 4.2))
ts = [0, 0.2, 0.4, 0.5, 0.6, 0.8, 1.0]
cols = ['#b9b8b4'] + BLUES[:3] + ['#e34948'] + BLUES[3:5] + [BLUES[5]]
cols = ['#b9b8b4', BLUES[0], BLUES[1], S[1], BLUES[2], BLUES[4], BLUES[5]]
for t, c in zip(ts, cols):
    yy = eiter(x, t) if t > 0 else x
    ax.plot(x, yy, color=c, lw=2.0 if t == 0.5 else 1.4, label=r'$t=%g$' % t)
ax.set_ylim(-3.2, 9); ax.set_xlabel('$x$'); ax.set_ylabel(r'$\exp^{t}(x)$')
ax.legend(ncol=1, loc='upper left')
save(fig, 'a4_flow')

# A5 half-exp: kappa, exp, x ; and kappa' ; plus log kappa vs x/2-like comparisons
h = lambda z: eiter(z, 0.5)
x = np.linspace(-6, 3.2, 700)
fig, axs = plt.subplots(1, 2, figsize=(7.2, 3.3))
ax = axs[0]
ax.plot(x, h(x), color=S[1], lw=2, label=r'$\kappa(x)$')
ax.plot(x, np.exp(x), color=S[0], label=r'$e^{x}$')
ax.plot(x, x, color=MUTED, lw=1, ls='--', label='$x$')
ax.axhline(-0.6960247409, color=S[1], lw=0.7, ls=':')
lab(ax, -6, -0.696, r'$\kappa(-\infty)=a$', xytext=(0, -11), textcoords='offset points')
ax.set_ylim(-2, 12); ax.set_xlabel('$x$'); ax.legend(loc='upper left')
ax = axs[1]
dx = 1e-5; xx = np.linspace(-6, 3.2, 500)
dh = (h(xx + dx) - h(xx - dx)) / (2 * dx)
ax.semilogy(xx, dh, color=S[1], lw=2, label=r"$\kappa'(x)$")
ax.semilogy(xx, np.exp(xx), color=S[0], label=r"$e^{x}$")
ax.axhline(1, color=MUTED, lw=1, ls='--')
ax.set_xlabel('$x$'); ax.legend(loc='upper left')
save(fig, 'a5_halfexp')
print('kappa(0)', h(np.array([0.0])), 'kappa(-30)', h(np.array([-30.0])))

# A6 time curves t -> exp^t(x0)
t = np.linspace(-1.9, 2.0, 600)
fig, ax = plt.subplots(figsize=(6.2, 3.6))
for x0, c in zip([-2.0, 0.0, 1.0, 3.0], [S[0], S[1], S[2], S[6]]):
    s0 = slog([x0])[0]; tt = t[(s0 + t > -1.999) & (s0 + t < 2.3)]
    ax.plot(tt, tet(s0 + tt), color=c, label=r'$x=%g$' % x0)
    ax.plot([0], [x0], 'o', ms=4, color=c, mec='white', mew=1)
ax.set_ylim(-4, 20); ax.set_xlabel('$t$'); ax.set_ylabel(r'$\exp^{t}(x)$'); ax.legend(loc='upper left')
save(fig, 'a6_time')

# A7 Schwarzian + derivatives on the base window (tet_table, halfexp/code)
d = np.load(os.path.join(HERE, '..', '..', 'halfexp', 'code', 'tet_table.npz'))
fig, axs = plt.subplots(1, 2, figsize=(7.2, 3.2))
axs[0].plot(d['t'], d['F1'], color=S[0], label=r"$F'$")
axs[0].plot(d['t'], d['F2'], color=S[1], label=r"$F''$")
axs[0].set_xlabel('$t$'); axs[0].legend()
axs[1].plot(d['t'], d['S'], color=S[6], label=r'$\mathcal{S}F$')
axs[1].axhline(0, color=MUTED, lw=0.8)
axs[1].set_xlabel('$t$'); axs[1].legend()
save(fig, 'a7_schwarzian')

# A8 Chebyshev coefficient decay of tet on [-1,0]
c = np.load(os.path.join(DATA, 'tet_cheb.npz'))['c']
fig, ax = plt.subplots(figsize=(6.2, 3.2))
k = np.arange(len(c)); ax.semilogy(k, np.abs(c), 'o', ms=3.5, color=S[0])
good = (np.abs(c) > 1e-13) & (k > 2)
p = np.polyfit(k[good], np.log(np.abs(c[good])), 1)
kk = np.arange(0, 26); ax.semilogy(kk, np.exp(np.polyval(p, kk)), color=S[1], lw=1, ls='--')
ax.axhline(1e-14, color=MUTED, lw=0.8, ls=':'); lab(ax, 40, 1e-14, 'double-precision floor', xytext=(0, -12), textcoords='offset points')
ax.set_ylim(1e-17, 10)
lab(ax, 12, np.exp(np.polyval(p, 12)), r'$\rho^{-k},\ \rho=%.2f$' % np.exp(-p[0]), xytext=(8, 6), textcoords='offset points')
ax.set_xlabel('$k$'); ax.set_ylabel(r'$|c_k|$')
save(fig, 'a8_cheb')
print('rho', np.exp(-p[0]))
