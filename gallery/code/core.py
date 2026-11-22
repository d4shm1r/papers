"""Shared numerics + style for the figure gallery. Floating point; evidence, not certificates."""
import os, numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from numpy.polynomial import chebyshev as C
HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, '..', 'data'); FIG = os.path.join(HERE, '..', 'figures')
_c = np.load(os.path.join(DATA, 'tet_cheb.npz'))['c']; _dc = C.chebder(_c) * 2.0
L = 0.3181315052047641 + 1.3372357014306895j
ETA = np.exp(1/np.e)

def _base(x):  return C.chebval(2*x + 1, _c)
def _dbase(x): return C.chebval(2*x + 1, _dc)

def tet(x):
    """Kneser tet on (-2, ~3); vectorised."""
    x = np.atleast_1d(np.asarray(x, float)); out = np.empty_like(x)
    for i, t in enumerate(x):
        k = int(np.ceil(t)); v = _base(t - k)      # t-k in (-1,0]
        if k > 0:
            for _ in range(k): v = np.exp(v) if v < 709 else np.inf
        else:
            for _ in range(-k): v = np.log(v) if v > 0 else -np.inf
        out[i] = v
    return out

def dtet(x):
    x = np.atleast_1d(np.asarray(x, float)); out = np.empty_like(x)
    for i, t in enumerate(x):
        k = int(np.ceil(t)); s = t - k; v = _base(s); d = _dbase(s)
        if k > 0:
            for _ in range(k): v = np.exp(v); d = d * v
        else:
            for _ in range(-k): d = d / v; v = np.log(v)
        out[i] = d
    return out

def slog(y):
    """Inverse of tet: real line -> (-2, inf)."""
    y = np.atleast_1d(np.asarray(y, float)); out = np.empty_like(y)
    for i, v in enumerate(y):
        n = 0
        while v > 1: v = np.log(v); n += 1
        while v < 0: v = np.exp(v); n -= 1
        lo, hi = -1.0, 0.0
        t = v - 1.0
        for _ in range(60):                      # Newton, safeguarded
            f = _base(t) - v; t2 = t - f/_dbase(t)
            if not (lo <= t2 <= hi): t2 = 0.5*(lo+hi)
            if _base(t2) > v: hi = t2
            else: lo = t2
            if abs(t2 - t) < 1e-15: t = t2; break
            t = t2
        out[i] = t + n
    return out

def eiter(x, t):
    """exp^{t}(x) = tet(slog x + t)."""
    return tet(slog(x) + t)

def lfp(b):
    """lower real fixed point of b^x for 1<b<eta."""
    x = 1.0
    for _ in range(4000): x = b**x
    return x

def tet_reg(x, b, dps=40):
    """regular (Schroeder) tetration of base 1<b<eta at the attracting fixed point, tet_b(0)=1."""
    import mpmath as mp
    mp.mp.dps = dps; b = mp.mpf(b); lb = mp.log(b)
    q = mp.findroot(lambda z: b**z - z, lfp(float(b)))
    lam = q*lb; eps = mp.mpf(10)**(-(dps//2))
    def sig(z):
        n = 0; w = mp.mpf(z)
        while abs(w - q) > eps: w = b**w; n += 1
        return (w - q)/lam**n
    def siginv(s):
        k = 0
        while abs(s*lam**k) > eps: k += 1
        w = q + s*lam**k
        for _ in range(k): w = mp.log(w)/lb
        return w
    s1 = sig(1)
    return np.array([float(siginv(s1*lam**mp.mpf(float(t)))) for t in np.atleast_1d(x)])

# ----- style
INK, INK2, MUTED, GRID = '#0b0b0b', '#52514e', '#8a8984', '#e6e5e2'
S = ['#2a78d6', '#eb6834', '#1baf7a', '#eda100', '#e87ba4', '#008300', '#6250d6', '#e34948']
BLUES = ['#c6dbf5', '#9cc2ee', '#6ea5e3', '#2a78d6', '#1d5aa6', '#123b63']
plt.rcParams.update({
    'font.family': 'serif', 'mathtext.fontset': 'cm', 'font.size': 9,
    'axes.edgecolor': '#b9b8b4', 'axes.linewidth': 0.7, 'axes.labelcolor': INK2,
    'xtick.color': INK2, 'ytick.color': INK2, 'axes.grid': True, 'grid.color': GRID,
    'grid.linewidth': 0.6, 'axes.spines.top': False, 'axes.spines.right': False,
    'lines.linewidth': 1.6, 'legend.frameon': False, 'legend.fontsize': 8,
    'savefig.dpi': 220, 'figure.dpi': 110})

def save(fig, name):
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, name + '.pdf')); fig.savefig(os.path.join(FIG, name + '.png'))
    plt.close(fig)

def lab(ax, x, y, s, c=INK2, **kw):
    ax.annotate(s, (x, y), color=c, fontsize=8, **kw)

if __name__ == '__main__':
    print(tet([-1.5, -0.5, 0, 0.5, 1, 2]), slog([0.49856328794, 1, 2.718281828, 15.1542622]))
    h = lambda x: eiter(x, 0.5)
    xs = np.linspace(-2, 2, 9); print('half-exp residual', np.max(np.abs(h(h(xs)) - np.exp(xs))))
    print('b=sqrt2 tet(1)=', tet_reg([1.0, 2.0], np.sqrt(2)), np.sqrt(2), np.sqrt(2)**np.sqrt(2))
