"""Group D: two fixed points of b^x (1<b<eta): Abel functions and their 1-periodic transition; rank ladder."""
import numpy as np, matplotlib.pyplot as plt, mpmath as mp
from core import *
d = np.load(os.path.join(DATA, 'twoends_sqrt2.npz'))
u, th = d['u'], d['th']                      # th in units of 1e-20, mean removed
# D1: Abel functions at 2 and 4 on (2,4), and theta
mp.mp.dps = 30
b = mp.sqrt(2); lb = mp.log(b); lam = 2 * lb; mu = 4 * lb; eps = mp.mpf(10) ** -14
def a2(x):
    n = 0; x = mp.mpf(x)
    while abs(x - 2) > eps: x = b ** x; n += 1
    return float(mp.log((x - 2) / lam ** n) / mp.log(lam))
def a4(x):
    n = 0; x = mp.mpf(x)
    while abs(x - 4) > eps: x = mp.log(x) / lb; n += 1
    return float(mp.log(-(x - 4) * mu ** n) / mp.log(mu))
xs = np.linspace(2.0005, 3.9995, 300)
A2 = np.array([a2(x) for x in xs]); A4 = np.array([a4(x) for x in xs])
c0 = 4.0324954324537430
fig, axs = plt.subplots(1, 2, figsize=(7.4, 3.3))
ax = axs[0]
ax.plot(xs, A2, color=S[0], lw=2.2, label=r'$\alpha_2$')
ax.plot(xs, A4 - c0, color=S[1], lw=1.2, ls='--', label=r'$\alpha_4-\bar\theta$')
ax.set_xlabel('$x$'); ax.legend(loc='upper left')
ax = axs[1]
amp = np.abs(np.fft.rfft(th)[1]) * 2 / len(th)
ph = np.angle(np.fft.rfft(th)[1])
uu = np.linspace(u[0], u[0] + 2, 400)
uf = np.concatenate([u, u + 1]); tf = np.concatenate([th, th])
ax.plot(uu - u[0], amp * np.cos(2 * np.pi * (uu - u[0]) + ph) * 1e4, color=S[6], lw=1.2)
ax.plot(uf - u[0], tf * 1e4, 'o', ms=2.5, color=S[6])
ax.axhline(0, color=MUTED, lw=0.8)
ax.set_xlabel(r'$u=\alpha_2(x)$  (shifted)'); ax.set_ylabel(r'$(\theta-\bar\theta)\times10^{24}$')
save(fig, 'd1_two_ends_sqrt2')
print('amplitude', amp * 1e-20)

# D2: amplitude across bases
W = np.load(os.path.join(DATA, 'twoends_sweep.npy'))
ok = W[:, 5] > W[:, 6] + 3
bb, lam_, mu_, la = W[:, 0], W[:, 3], W[:, 4], W[:, 5]
z = 1 / (np.log(mu_) - np.log(lam_))
fig, axs = plt.subplots(1, 2, figsize=(7.4, 3.3))
ax = axs[0]
ax.plot(bb[ok], la[ok], '-o', ms=4, color=S[0])
ax.plot(bb[~ok], la[~ok], 'o', ms=4, mfc='white', color=S[0])
ax.axhline(-50, color=MUTED, lw=0.8, ls=':'); lab(ax, 1.2, -50, 'noise floor', xytext=(0, 3), textcoords='offset points')
ax.axvline(np.sqrt(2), color=MUTED, lw=0.7, ls='--'); lab(ax, np.sqrt(2), -8, r'$\sqrt{2}$', xytext=(-16, 0), textcoords='offset points')
ax.set_xlabel('$b$'); ax.set_ylabel(r'$\log_{10}|\theta_1|$')
ax = axs[1]
p = np.polyfit(z[ok], la[ok], 1)
ax.plot(z[ok], la[ok], 'o', ms=4, color=S[0])
zz = np.linspace(0, z[ok].max() * 1.05, 10)
ax.plot(zz, np.polyval(p, zz), color=S[1], lw=1, ls='--')
ax.plot(zz, -4 * np.pi ** 2 / np.log(10) * zz, color=MUTED, lw=1, ls=':')
lab(ax, zz[6], np.polyval(p, zz[6]), 'fit slope %.2f' % p[0], xytext=(8, 4), textcoords='offset points')
lab(ax, zz[4], -4 * np.pi ** 2 / np.log(10) * zz[4], r'$-4\pi^2/\ln 10=%.2f$' % (-4 * np.pi ** 2 / np.log(10)), xytext=(-110, -14), textcoords='offset points')
ax.set_xlabel(r'$1/(\ln\mu-\ln\lambda)$'); ax.set_ylabel(r'$\log_{10}|\theta_1|$')
save(fig, 'd2_two_ends_sweep')
print('fit', p, 'theory slope', -4 * np.pi ** 2 / np.log(10))

# E1: the rank ladder with Kneser's tet
x = np.linspace(-1.99, 3.5, 900)
fig, ax = plt.subplots(figsize=(6.4, 4.0))
ax.plot(x, x, color=MUTED, lw=0.9, ls='--', label='$x$')
ax.plot(x, np.e + x, color=S[2], label=r'$e+x$')
ax.plot(x, np.e * x, color=S[0], label=r'$e\,x$')
ax.plot(x, np.exp(x), color=S[6], label=r'$e^{x}$')
xt = x[x < 2.2]; ax.plot(xt, tet(xt), color=S[1], lw=2, label=r'$\mathrm{tet}(x)$')
for xi in (0, 1, 2):
    ax.axvline(xi, color=GRID, lw=0.5)
ax.plot([1, 1, 1], [np.e, np.e, np.e], 'o', ms=5, color=INK, mec='white')
lab(ax, 1, np.e, r'$(1,e)$', xytext=(-30, 6), textcoords='offset points')
ax.set_ylim(-3, 12); ax.set_xlabel('$x$'); ax.legend(loc='upper left')
save(fig, 'e1_ladder')

# E2: successive ratios on the ladder: log of each rung at x in [0,2]
x = np.linspace(0.25, 2.0, 400)
fig, ax = plt.subplots(figsize=(6.4, 3.6))
for f, c, nm in ((lambda x: np.e + x, S[2], r'$e+x$'), (lambda x: np.e * x, S[0], r'$e\,x$'),
                 (np.exp, S[6], r'$e^{x}$'), (tet, S[1], r'$\mathrm{tet}$')):
    ax.semilogy(x, f(x), color=c, label=nm)
ax.set_xlabel('$x$'); ax.legend(loc='upper left')
save(fig, 'e2_ladder_log')
