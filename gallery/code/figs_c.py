"""Group C: statistics of the Arb certificate covers (K1 chord, K2 frontier) and Monte Carlo over random ladders."""
import re, glob, numpy as np, matplotlib.pyplot as plt
from core import *
NUM = os.path.expanduser('~/book/numerics')
pat = re.compile(r'ok\s+\[([\d.]+),\s*([\d.]+)\]\s+margin\s+\[([-\d.e]+)')
def parse(files):
    rows = []
    for f in files:
        for line in open(f):
            m = pat.match(line)
            if m: rows.append(tuple(float(g) for g in m.groups()))
    a = np.array(sorted(set(rows))); return a
K2 = parse(sorted(glob.glob(NUM + '/frontier_pieces/base_frontier_cover_*.log')))
K1 = parse([NUM + '/base_chord_cover_2.3_4.5.log'])
for name, A in (('K1', K1), ('K2', K2)):
    w = A[:, 1] - A[:, 0]
    print(name, 'cells', len(A), 'covered', A[0, 0], A[-1, 1], 'gaps', np.sum(np.abs(A[1:, 0] - A[:-1, 1]) > 1e-12),
          'min margin', A[:, 2].min(), 'median', np.median(A[:, 2]), 'width min/max', w.min(), w.max())
summ = []
for f in sorted(glob.glob(NUM + '/frontier_pieces/result_*.txt')):
    s = open(f).read()
    m = re.search(r'\[([\d.]+), ([\d.]+)\]: (\d+) cells, min margin \[([\d.e-]+).*\[(\d+) s\]', s)
    if m: summ.append([float(m.group(1)), float(m.group(2)), int(m.group(3)), float(m.group(4)), int(m.group(5))])
summ = np.array(sorted(summ))
print('slices', len(summ), 'total cpu h', summ[:, 4].sum() / 3600)

# C1 margins along b, both certificates, with cell widths
fig, axs = plt.subplots(2, 1, figsize=(6.6, 5.0), sharex=True, gridspec_kw={'height_ratios': [2.2, 1]})
ax = axs[0]
for A, c, nm in ((K1, S[0], 'K1 (chord)'), (K2, S[1], 'K2 (frontier)')):
    mid = 0.5 * (A[:, 0] + A[:, 1]); ax.semilogy(mid, A[:, 2], '.', ms=2.2, color=c, label=nm)
for r in summ:
    ax.plot([r[0], r[1]], [r[3], r[3]], color=S[1], lw=0.6, alpha=0.6)
ax.set_ylabel('certified margin'); ax.legend(loc='lower right', markerscale=5)
ax = axs[1]
for A, c in ((K1, S[0]), (K2, S[1])):
    ax.step(A[:, 0], A[:, 1] - A[:, 0], where='post', color=c, lw=1)
ax.set_yscale('log'); ax.set_ylabel('cell width'); ax.set_xlabel('$b$')
save(fig, 'c1_cert_margins')

# C2 distributions: log10 margin (both), cell widths, CPU time per slice
fig, axs = plt.subplots(1, 3, figsize=(7.6, 2.8))
bins = np.linspace(-3, 0.2, 40)
axs[0].hist(np.log10(K1[:, 2]), bins=bins, color=S[0], alpha=0.85, label='K1', edgecolor='white', lw=0.4)
axs[0].hist(np.log10(K2[:, 2]), bins=bins, color=S[1], alpha=0.75, label='K2', edgecolor='white', lw=0.4)
axs[0].set_xlabel(r'$\log_{10}$ margin'); axs[0].set_ylabel('cells'); axs[0].legend()
ws = np.concatenate([K1[:, 1] - K1[:, 0], K2[:, 1] - K2[:, 0]])
uw = np.unique(np.round(np.log2(ws), 3))
for A, c, off in ((K1, S[0], -0.18), (K2, S[1], 0.18)):
    lw2 = np.round(np.log2(A[:, 1] - A[:, 0]), 3)
    cnt = [np.sum(lw2 == u) for u in uw]
    axs[1].bar(np.arange(len(uw)) + off, cnt, width=0.34, color=c)
axs[1].set_xticks(np.arange(len(uw))); axs[1].set_xticklabels(['%.0e' % 2 ** u for u in uw], rotation=45, fontsize=6.5)
axs[1].set_yscale('log'); axs[1].set_xlabel('cell width'); axs[1].set_ylabel('cells')
mid = 0.5 * (summ[:, 0] + summ[:, 1])
axs[2].bar(mid, summ[:, 4] / 60, width=0.085, color=S[1])
axs[2].set_xlabel('$b$ (K2 slice)'); axs[2].set_ylabel('CPU minutes')
save(fig, 'c2_cert_stats')

# C3 margin vs cell width (refinement law)
fig, ax = plt.subplots(figsize=(6.0, 3.6))
for A, c, nm in ((K1, S[0], 'K1'), (K2, S[1], 'K2')):
    ax.loglog(A[:, 2], A[:, 1] - A[:, 0], '.', ms=2.5, color=c, alpha=0.6, label=nm)
ax.set_xlabel('certified margin'); ax.set_ylabel('cell width'); ax.legend(markerscale=5)
save(fig, 'c3_margin_width')
np.savez(os.path.join(DATA, 'cert_cells.npz'), K1=K1, K2=K2, slices=summ)

# ---------------- Monte Carlo: random continuous ladders of base a
rng = np.random.default_rng(20261106)
X = np.linspace(1, 4, 3001)
def rseed(a):
    xs = np.concatenate([[0], np.sort(rng.uniform(0, 1, 6)), [1]])
    ys = np.concatenate([[1], np.sort(rng.uniform(1, a, 6)), [a]])
    return xs, ys
def H4(x, a, sd):
    k = np.floor(x).astype(int); u = x - k
    v = np.interp(u, *sd)
    for j in range(int(k.max()) + 1):
        msk = k > j; v[msk] = np.minimum(a ** v[msk], 1e6)
    return v
def H5(x, a, s4, s5):
    k = np.floor(x).astype(int); u = x - k
    v = np.interp(u, *s5)
    for j in range(int(k.max()) + 1):
        msk = k > j
        if msk.any(): v[msk] = np.where(v[msk] < 4, H4(np.minimum(v[msk], 3.999), a, s4), 1e6)
    return v
AS = np.linspace(1.50, 2.10, 61); NT = 600
frac4, frac5, fp4 = [], [], {}
for a in AS:
    c4 = c5 = 0; lst = []
    for _ in range(NT):
        s4, s5 = rseed(a), rseed(a)
        g4 = H4(X, a, s4) - X
        if (g4 <= 0).any(): c4 += 1; lst.append(X[np.argmax(g4 <= 0)])
        if (H5(X, a, s4, s5) - X <= 0).any(): c5 += 1
    frac4.append(c4 / NT); frac5.append(c5 / NT); fp4[round(a, 3)] = lst
np.savez(os.path.join(DATA, 'ladder_mc.npz'), AS=AS, frac4=frac4, frac5=frac5)
fig, ax = plt.subplots(figsize=(6.4, 3.6))
ax.plot(AS, frac4, '-o', ms=3, color=S[0], label=r'rank 4: $\mathrm{tet}_a$')
ax.plot(AS, frac5, '-o', ms=3, color=S[1], label=r'rank 5: $\mathrm{pent}_a$')
ax.axvline(1.6350784746, color=MUTED, lw=0.8, ls='--'); lab(ax, 1.6351, 0.5, r'$b^*$', xytext=(3, 0), textcoords='offset points')
ax.axvline(2, color=MUTED, lw=0.8, ls='--'); lab(ax, 2, 0.5, r'$2$', xytext=(3, 0), textcoords='offset points')
ax.set_xlabel('$a$'); ax.set_ylabel('fraction with a fixed point in $[1,4]$'); ax.legend(loc='upper right')
save(fig, 'c4_ladder_fraction')
fig, ax = plt.subplots(figsize=(6.4, 3.4))
for a, c in ((1.55, S[0]), (1.6, S[2]), (1.7, S[1]), (1.8, S[6])):
    v = fp4[round(a, 3)]
    if v: ax.hist(v, bins=np.linspace(1, 3.2, 45), histtype='step', lw=1.6, color=c, label=r'$a=%.2f$ ($n=%d$)' % (a, len(v)))
ax.set_xlabel(r'least fixed point $s_4\geq 1$ of $\mathrm{tet}_a$'); ax.set_ylabel('ladders'); ax.legend()
save(fig, 'c5_fixed_point_hist')
print('frac4 at', [(round(a, 2), f) for a, f in zip(AS, frac4)][::6])
