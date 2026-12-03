#!/usr/bin/env python3
"""Numerics for 'The half-exponential function' (papers/hexp), 2026-12-02.

Every number and figure of the paper comes from here:  python3 code/hexp_numerics.py   (run in papers/hexp)
Writes  tables.tex  (LaTeX tables and \\newcommand values),  checks.txt,  figures/*.pdf.

Method. phi = Kneser's half-exponential. Its Taylor series at 0 (radius |L|; coefficients from plan/kneser_series.py,
stored in plan/kneser_series.npz) is used on [0, 1]; the rest of R is reached exactly by the functional equations
    phi(x) = exp(phi(log x))  (x > 1),        phi(x) = log(phi(exp x))  (x < 0),
which follow from phi o exp = exp o phi. Derivatives are carried as truncated Taylor jets (order 4), so phi', phi'',
phi''' are exact consequences of the series, not finite differences. Status of all output: NUM (double precision,
no certified error bound); the coefficients match Kneser's glued chart to 1.5e-12 on [0, 1].
"""
import json, math, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
# The stored coefficients come from an FFT on |x| = 0.8; past n ~ 40 they are aliasing noise amplified by 0.8^-n.
# N = 32 minimises the residual of phi(phi(x)) = e^x on [-6, 3] (3.8e-12; N = 24: 4.0e-12, N = 48: 1.8e-7).
NTERMS = 32
C = np.load(os.path.join(ROOT, "..", "plan", "kneser_series.npz"))["phi"].real[:NTERMS].copy()
KAPPA0 = float(C[0]); AZERO = math.log(KAPPA0)       # phi(0) = kappa(0) = phi_0, a = log phi_0


def left_gap(x):
    """phi(x) - a = log(1 + sum_{n>=1} (phi_n/phi_0) e^{nx}), exact for x < Re L; computed without cancellation."""
    q = sum(C[n] / C[0] * math.exp(n * x) for n in range(1, NTERMS))
    return math.log1p(q)
ORDER = 5                                   # jets carry f, f', f'', f''', f''''/... as Taylor coefficients c_k = f^(k)/k!
KAPPA0_TEX, AZERO_TEX = 0.4985632879, -0.6960247409   # constants.tex (NUM), compared in checks
LRE, LIM = 0.3181315052, 1.3372357014
LABS = math.hypot(LRE, LIM)


# ------------------------------------------------------------------------------------------------ jets
class J:
    def __init__(self, c): self.c = list(c) + [0.0] * (ORDER - len(c))
    @staticmethod
    def var(x): return J([x, 1.0])
    def __add__(s, o): return J([a + b for a, b in zip(s.c, o.c)]) if isinstance(o, J) else J([s.c[0] + o] + s.c[1:])
    def __sub__(s, o): return s + (o * -1.0 if isinstance(o, J) else -o)
    def __mul__(s, o):
        if not isinstance(o, J): return J([a * o for a in s.c])
        return J([sum(s.c[i] * o.c[k - i] for i in range(k + 1)) for k in range(ORDER)])
    def powk(s, k):
        r = J([1.0])
        for _ in range(k): r = r * s
        return r
    def deriv(s, k): return s.c[k] * math.factorial(k)


def jexp(u):
    # exp(u0 + v) = e^{u0} * sum v^k/k!
    v = J([0.0] + u.c[1:]); e = math.exp(u.c[0])
    r, term = J([1.0]), J([1.0])
    for k in range(1, ORDER):
        term = term * v * (1.0 / k); r = r + term
    return r * e


def jlog(u):
    # log(u0 + v) = log u0 + sum (-1)^{k+1} (v/u0)^k / k
    w = J([0.0] + [c / u.c[0] for c in u.c[1:]])
    r, p = J([math.log(u.c[0])]), J([1.0])
    for k in range(1, ORDER):
        p = p * w; r = r + p * ((-1) ** (k + 1) / k)
    return r


def series_jet(u):
    """phi(u) for a jet u with u0 in [0, 1]: Taylor coefficients of phi at u0, composed with u - u0."""
    x0 = u.c[0]; n = np.arange(len(C))
    d = []
    for k in range(ORDER):
        # phi^(k)(x0)/k! = sum_n C_n binom(n, k) x0^(n-k)
        m = n >= k
        d.append(float(np.sum(C[m] * np.array([math.comb(int(i), k) for i in n[m]]) * x0 ** (n[m] - k))))
    v = J([0.0] + u.c[1:]); r = J([d[0]]); p = J([1.0])
    for k in range(1, ORDER):
        p = p * v; r = r + p * d[k]
    return r


def phi_jet(u):
    x = u.c[0]
    if 0.0 <= x <= 1.0: return series_jet(u)
    if x > 1.0: return jexp(phi_jet(jlog(u)))
    return jlog(phi_jet(jexp(u)))


def phi(x): return phi_jet(J.var(x)).c[0]


def dphi(x, k):
    return phi_jet(J.var(x)).deriv(k)


def summary(x):
    j = phi_jet(J.var(x)); f, f1, f2, f3 = (j.deriv(k) for k in range(4))
    k_ = f2 / f1; S = f3 / f1 - 1.5 * k_ ** 2
    return dict(x=x, f=f, f1=f1, f2=f2, f3=f3, k=k_, S=S)


def phi_complex_series(z, N=None):
    c = C if N is None else C[:N]
    return np.polyval(c[::-1], z)


# ------------------------------------------------------------------------------------------------ checks
def checks():
    out = {}
    xs = np.linspace(-12, 4, 1601)
    res = [abs(phi(phi(x)) - math.exp(x)) / math.exp(x) for x in xs]
    out["functional_equation_rel_residual_max"] = max(res)
    out["phi0_minus_kappa0_tex"] = phi(0.0) - KAPPA0_TEX
    out["a_minus_a_tex"] = AZERO - AZERO_TEX
    out["phi_a"] = phi(AZERO)
    # continuity across the reduction boundaries (series on [0,1] vs the functional equation outside)
    out["jump_at_1"] = abs(series_jet(J.var(1.0)).c[0] - jexp(series_jet(J.var(0.0))).c[0])   # phi(1) = exp(phi(0)) = e^{kappa0}
    out["jump_at_0"] = abs(series_jet(J.var(0.0)).c[0] - jlog(series_jet(J.var(1.0))).c[0])
    # the two formulas at a boundary must agree in every derivative: series at 1 vs exp(phi(log x)) at 1; at 0 likewise
    s1, r1 = series_jet(J.var(1.0)), jexp(series_jet(jlog(J.var(1.0))))
    s0, r0 = series_jet(J.var(0.0)), jlog(series_jet(jexp(J.var(0.0))))
    out["jet_mismatch_at_1"] = max(abs(s1.deriv(k) - r1.deriv(k)) / max(1, abs(s1.deriv(k))) for k in range(4))
    out["jet_mismatch_at_0"] = max(abs(s0.deriv(k) - r0.deriv(k)) / max(1, abs(s0.deriv(k))) for k in range(4))
    out["residual_on_-6_3"] = max(abs(phi(phi(x)) - math.exp(x)) / math.exp(x) for x in np.linspace(-6, 3, 901))
    return out


# ------------------------------------------------------------------------------------------------ main
def bisect(g, lo, hi, it=200):
    for _ in range(it):
        mid = (lo + hi) / 2
        if (g(lo) < 0) == (g(mid) < 0): lo = mid
        else: hi = mid
    return (lo + hi) / 2


def main():
    os.makedirs(os.path.join(ROOT, "figures"), exist_ok=True)
    ck = checks()
    a = AZERO
    f1_0 = dphi(0.0, 1); f1_a = dphi(a, 1)
    # minimum of phi - id (the collar constant m of the growth theorem): phi' = 1
    xm = bisect(lambda x: dphi(x, 1) - 1.0, -2.0, 2.0)
    m = phi(xm) - xm
    # the scan of shape quantities on [-14, 60]
    scan = [summary(x) for x in np.linspace(-14, 60, 7401)]
    shape = dict(
        min_f2=min(s["f2"] for s in scan), k_first=scan[0]["k"], k_last=scan[-1]["k"],
        k_decreasing=all(scan[i + 1]["k"] < scan[i]["k"] for i in range(len(scan) - 1)),
        S_first=scan[0]["S"], S_last=scan[-1]["S"], S_max=max(s["S"] for s in scan), S_min=min(s["S"] for s in scan),
        f2_positive=all(s["f2"] > 0 for s in scan))
    # convexity reduction (Proposition cv-reduction): with u = 1/2,
    #   (P) on [u, phi(u)]: 0 < k < 1 and 1 <= phi' <= e^x;   (Q) Q = phi phi''/phi'^2 < 1 on (a, phi(u)).
    u = 0.5; pu = phi(u)
    Pscan = [summary(x) for x in np.linspace(u, pu, 2001)]
    Qys = np.linspace(a + 1e-9, pu, 4001); Qs = [summary(y) for y in Qys]
    Qv = [s["f"] * s["f2"] / s["f1"] ** 2 for s in Qs]
    cv = dict(u=u, phi_u=pu, k_min=min(s["k"] for s in Pscan), k_max=max(s["k"] for s in Pscan),
              f1_minus_1=min(s["f1"] - 1 for s in Pscan), exp_minus_f1=min(math.exp(s["x"]) - s["f1"] for s in Pscan),
              Q_max=max(Qv), Q_argmax=float(Qys[int(np.argmax(Qv))]))
    # left asymptotics: (phi(x) - a) e^{-x} -> 1/phi'(a)
    left = [(x, left_gap(x) * math.exp(-x)) for x in (-1, -2, -5, -10, -20, -30)]
    # special values along the orbit of a
    nodes = [a, 0.0]
    while len(nodes) < 7: nodes.append(math.exp(nodes[-2]))
    special = [(x, phi(x), dphi(x, 1)) for x in nodes]
    # half-logarithm: phi^{-1}(y) = log phi(y), y > a
    inv = [(y, math.log(phi(y))) for y in (-0.5, 0.0, 0.5, 1.0, 2.0, math.e, 5.0, 10.0)]
    vals = [summary(x) for x in (-10, -5, -3, -2, -1, a, -0.5, 0, 0.25, 0.5, KAPPA0, 0.75, 1, 1.5, 2, math.e, 3, 5, 10, 20)]

    # ---------------- tables.tex
    T = []
    sci = lambda v, d=1: (lambda m, e: r"%s\cdot10^{%d}" % (m, int(e)))(*f"{v:.{d}e}".split("e"))
    fmt = lambda v, p=10: f"{v:.{p}f}" if abs(v) < 1e5 else f"{v:.{p}e}"
    T.append(r"\newcommand{\phiOne}{%s}" % fmt(f1_0))
    T.append(r"\newcommand{\phiOneA}{%s}" % fmt(f1_a))
    T.append(r"\newcommand{\phiOneAcheck}{%s}" % fmt(KAPPA0 / f1_0))
    T.append(r"\newcommand{\collarx}{%s}" % fmt(xm, 8))
    T.append(r"\newcommand{\collarm}{%s}" % fmt(m, 8))
    T.append(r"\newcommand{\residual}{%s}" % sci(ck['functional_equation_rel_residual_max']))
    T.append(r"\newcommand{\kfirst}{%s}" % fmt(shape["k_first"], 6))
    T.append(r"\newcommand{\klast}{%s}" % fmt(shape["k_last"], 4))
    T.append(r"\newcommand{\Sfirst}{%s}" % fmt(shape["S_first"], 6))
    T.append(r"\newcommand{\Slast}{%s}" % fmt(shape["S_last"], 4))
    T.append(r"\newcommand{\minftwo}{%s}" % sci(shape['min_f2'], 3))
    T.append(r"\newcommand{\eKappa}{%s}" % fmt(math.exp(KAPPA0)))
    T.append(r"\newcommand{\cvphiu}{%s}" % fmt(cv["phi_u"], 4))
    T.append(r"\newcommand{\cvkmin}{%s}" % fmt(cv["k_min"], 3))
    T.append(r"\newcommand{\cvkmax}{%s}" % fmt(cv["k_max"], 3))
    T.append(r"\newcommand{\cvfone}{%s}" % fmt(cv["f1_minus_1"], 3))
    T.append(r"\newcommand{\cvexp}{%s}" % fmt(cv["exp_minus_f1"], 3))
    T.append(r"\newcommand{\cvQmax}{%s}" % fmt(cv["Q_max"], 3))
    T.append(r"\newcommand{\jumpval}{%s}" % sci(max(ck['jump_at_0'], ck['jump_at_1'])))
    T.append(r"\newcommand{\jetmismatch}{%s}" % sci(max(ck['jet_mismatch_at_0'], ck['jet_mismatch_at_1'])))
    # independent cross-check (code/cauchy_check.py, Kouznetsov's Cauchy scheme; run separately, ~5 min)
    import re
    cc = open(os.path.join(HERE, "cauchy_check.out")).read()
    T.append(r"\newcommand{\cauchykappa}{%s}" % sci(abs(float(re.search(r"kappa\(0\).*diff (\S+)", cc).group(1)))))
    T.append(r"\newcommand{\cauchycoef}{%s}" % sci(float(re.search(r"max \|difference\|, n <= 24: (\S+)", cc).group(1))))
    # the certified convexity (~/book/numerics/c0_extract_cv.py, Arb, from the certified evaluator CE; run separately)
    cv = open(os.path.expanduser("~/book/numerics/c0_extract_cv.out")).read()
    mP = re.search(r"k in \[(\S+), (\S+)\],  kappa' - 1 >= (\S+),  e\^x - kappa' >= (\S+)", cv)
    for name, v in zip(("certkmin", "certkmax", "certfone", "certexp"), mP.groups()):
        T.append(r"\newcommand{\%s}{%s}" % (name, v))
    T.append(r"\newcommand{\certQ}{%s}" % re.search(r"Q <= (\S+) < 1", cv).group(1))
    T.append(r"\newcommand{\certbranch}{%s}" % re.search(r"Re tet\(w\+1\) >= (\S+)", cv).group(1))
    def sci_up(v):                                   # outward: the mantissa rounded up to one decimal
        e = math.floor(math.log10(v)); m = math.ceil(v / 10 ** e * 10 - 1e-9) / 10
        if m >= 10: m, e = m / 10, e + 1
        return r"%.1f\cdot10^{%d}" % (m, e)
    ball = lambda key: (lambda m: r"%s \pm %s" % (m.group(1), sci_up(float(m.group(2)))))(re.search(key + r" in \[(\S+) \+/- (\S+)\]", cv))
    T.append(r"\newcommand{\certE}{%s}" % sci_up(float(re.search(r"<= E = (\S+)", cv).group(1))))
    T.append(r"\newcommand{\certkappa}{%s}" % ball(r"kappa_0 = tet\(-1/2\)"))
    T.append(r"\newcommand{\certa}{%s}" % ball(r"a = log kappa_0"))
    T.append(r"\newcommand{\certkone}{%s}" % ball(r"tet'\(-1/2\)/tet'\(-1\)"))
    # certified Taylor coefficients (~/book/numerics/c0_kappa_taylor.py, Arb, CE at interface H = 2; run separately)
    tc = json.load(open(os.path.expanduser("~/book/numerics/c0_kappa_taylor.json")))
    def bstr(mid, rad):                               # mid to the radius' decimal place, radius rounded up
        dec = max(1, int(math.ceil(-math.log10(rad))) + 1)
        return r"%s \pm %s" % (f"{mid:.{dec}f}", sci_up(rad + 0.5 * 10 ** (-dec)))   # printed ball contains the certified one
    num = lambda s_: float(s_.strip("[]").split("+/-")[0])
    cmid = [num(m) for m, _ in tc["kappa"]]
    crad = [float(r_.strip("[]").split("+/-")[0]) + float(r_.strip("[]").split("+/-")[1]) for _, r_ in tc["kappa"]]
    T.append(r"\newcommand{\tcertkappa}{%s}" % bstr(cmid[0], crad[0]))
    T.append(r"\newcommand{\tcertkone}{%s}" % bstr(cmid[1], crad[1]))
    T.append(r"\newcommand{\tcerta}{%s}" % bstr(math.log(cmid[0]), 1.001 * crad[0] / cmid[0]))
    T.append(r"\newcommand{\tcertrad}{%s}" % sci_up(max(crad)))
    T.append(r"\newcommand{\tcertN}{%d}" % (len(cmid) - 1))
    T.append(r"\newcommand{\taylorcerttable}{\begin{tabular}{rl@{\qquad}rl}\toprule $n$ & $\kappa_n$ certified & $n$ & $\kappa_n$ certified\\ \midrule")
    half = (len(cmid) + 1) // 2
    for i in range(half):
        cells = [f"{i} & ${bstr(cmid[i], crad[i])}$"]
        j = i + half
        cells.append(f"{j} & ${bstr(cmid[j], crad[j])}$" if j < len(cmid) else " & ")
        T.append(" & ".join(cells) + r"\\")
    T.append(r"\bottomrule\end{tabular}}")
    # the certified log-concavity (~/book/numerics/c0_extract_lc.py, Arb, repaired CE bound; run separately, ~5 min)
    lc = open(os.path.expanduser("~/book/numerics/c0_extract_lc.out")).read()
    T.append(r"\newcommand{\lcE}{%s}" % sci_up(float(re.search(r"^E = (\S+)", lc, re.M).group(1))))
    T.append(r"\newcommand{\lcthird}{%s}" % sci_up(float(re.search(r"6E/DC\^3 = (\S+)", lc).group(1))))
    mi = re.search(r"\((\d+) cells of width 1/(\d+)\): R in \[(\S+), (\S+)\]", lc)
    T.append(r"\newcommand{\lccellsP}{%s}" % mi.group(1)); T.append(r"\newcommand{\lcwidth}{%s}" % mi.group(2))
    T.append(r"\newcommand{\lcRilo}{%s}" % mi.group(3)); T.append(r"\newcommand{\lcRihi}{%s}" % mi.group(4))
    mii = re.search(r"\((\d+) cells\): R >= (\S+) > 0,  kappa' - kappa \(k \+ m/k\) >= (\S+) > 0", lc)
    T.append(r"\newcommand{\lccells}{%s}" % mii.group(1))
    T.append(r"\newcommand{\lcRlo}{%s}" % mii.group(2)); T.append(r"\newcommand{\lcDlo}{%s}" % mii.group(3))
    # values table
    T.append(r"\newcommand{\valuestable}{\begin{tabular}{rrrrrr}\toprule $x$ & $\kappa(x)$ & $\kappa'(x)$ & $\kappa''(x)$ & $(\log\kappa')'(x)$ & $S\kappa(x)$\\ \midrule")
    for s in vals:
        lab = {round(a, 9): "$a$", round(KAPPA0, 9): r"$\kappa_0$", round(math.e, 9): "$e$"}.get(round(s["x"], 9), f"{s['x']:g}")
        T.append(f"{lab} & {s['f']:.10g} & {s['f1']:.8g} & {s['f2']:.6g} & {s['k']:.6f} & {s['S']:.6f}\\\\")
    T.append(r"\bottomrule\end{tabular}}")
    # Taylor coefficients
    T.append(r"\newcommand{\taylortable}{\begin{tabular}{rr@{\qquad}rr@{\qquad}rr}\toprule $n$ & $\kappa_n$ & $n$ & $\kappa_n$ & $n$ & $\kappa_n$\\ \midrule")
    for i in range(9):
        cells = []
        for n in (i, i + 9, i + 18):
            cells.append(f"{n} & {C[n]: .12e}" if n < 25 else " & ")
        T.append(" & ".join(cells) + r"\\")
    T.append(r"\bottomrule\end{tabular}}")
    # special values
    T.append(r"\newcommand{\nodestable}{\begin{tabular}{rlll}\toprule $n$ & $c_n$ & $\kappa(c_n) = c_{n+1}$ & $\kappa'(c_n)$\\ \midrule")
    names = ["a", "0", r"e^{a}=\kappa_0", "1", r"e^{e^{a}}", "e", r"e^{e^{e^{a}}}"]
    for i, (x, fx, d1) in enumerate(special):
        fx = 0.0 if abs(fx) < 5e-11 else fx; x = 0.0 if abs(x) < 5e-11 else x
        T.append(f"{i} & ${names[i]} = {x:.10f}$ & {fx:.10f} & {d1:.10f}\\\\")
    T.append(r"\bottomrule\end{tabular}}")
    T.append(r"\newcommand{\lefttable}{\begin{tabular}{rr}\toprule $x$ & $(\kappa(x) - a)\,e^{-x}$\\ \midrule")
    for x, v in left: T.append(f"{x} & {v:.10f}\\\\")
    T.append(r"\midrule $\kappa_1/\kappa_0 = 1/\kappa'(a)$ & %.10f\\ \bottomrule\end{tabular}}" % (C[1] / C[0]))
    T.append(r"\newcommand{\leftcoefftwo}{%.10f}" % (C[2] / C[0] - 0.5 * (C[1] / C[0]) ** 2))
    T.append(r"\newcommand{\ratioone}{%.10f}" % (C[1] / C[0]))
    T.append(r"\newcommand{\invtable}{\begin{tabular}{rr}\toprule $y$ & $\kappa^{-1}(y) = \log\kappa(y)$\\ \midrule")
    for y, v in inv: T.append(f"{y:.6g} & {v:.10f}\\\\")
    T.append(r"\bottomrule\end{tabular}}")
    open(os.path.join(ROOT, "tables.tex"), "w").write("\n".join(T) + "\n")

    # ---------------- figures
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False})
    # Figure 1: the graph
    xs = np.linspace(-4, 2.6, 800); fy = [phi(x) for x in xs]
    fig, ax = plt.subplots(figsize=(6.2, 4.2))
    ax.plot(xs, np.exp(xs), color="0.55", lw=1, label=r"$e^x$")
    ax.plot(xs, xs, color="0.55", lw=1, ls="--", label=r"$x$")
    ax.plot(xs, fy, color="#c0392b", lw=2.2, label=r"$\kappa(x)$")
    ax.axhline(a, color="#2c3e50", lw=0.8, ls=":"); ax.text(-3.9, a + 0.12, r"$y = a$", color="#2c3e50")
    for x, fx, _ in special[:5]: ax.plot([x], [fx], "o", color="#c0392b", ms=4)
    ax.set_xlim(-4, 2.6); ax.set_ylim(-1.5, 8); ax.legend(frameon=False, loc="upper left"); ax.set_xlabel("$x$")
    fig.tight_layout(); fig.savefig(os.path.join(ROOT, "figures", "graph.pdf")); plt.close(fig)
    # Figure 2: derivatives and shape quantities
    xs = np.linspace(-8, 6, 700); ss = [summary(x) for x in xs]
    fig, axs = plt.subplots(1, 2, figsize=(7.4, 3.2))
    axs[0].plot(xs, [s["f1"] for s in ss], color="#c0392b", lw=1.8, label=r"$\kappa'$")
    axs[0].plot(xs, [s["f2"] for s in ss], color="#2c3e50", lw=1.4, label=r"$\kappa''$")
    axs[0].set_ylim(0, 6); axs[0].legend(frameon=False); axs[0].set_xlabel("$x$")
    axs[1].plot(xs, [s["k"] for s in ss], color="#c0392b", lw=1.8, label=r"$(\log\kappa')'$")
    axs[1].plot(xs, [s["S"] for s in ss], color="#2c3e50", lw=1.4, label=r"$S\kappa$")
    axs[1].axhline(0, color="0.7", lw=0.6); axs[1].axhline(1, color="0.7", lw=0.6, ls=":"); axs[1].axhline(-0.5, color="0.7", lw=0.6, ls=":")
    axs[1].legend(frameon=False); axs[1].set_xlabel("$x$")
    fig.tight_layout(); fig.savefig(os.path.join(ROOT, "figures", "derivatives.pdf")); plt.close(fig)
    # Figure 3: phase portrait in the disc of convergence, with the singular set of the vertical star
    n = 500; X, Y = np.meshgrid(np.linspace(-1.36, 1.36, n), np.linspace(-1.36, 1.36, n)); Z = X + 1j * Y
    W = phi_complex_series(Z); W[np.abs(Z) > 0.92 * LABS] = np.nan     # 32 terms: drawn where the truncation is far from the circle
    fig, ax = plt.subplots(figsize=(4.6, 4.4))
    ax.imshow(np.angle(W), extent=(-1.36, 1.36, -1.36, 1.36), origin="lower", cmap="twilight", interpolation="bilinear")
    ax.contour(X, Y, np.abs(W), levels=[0.25, 0.5, 1, 2, 4], colors="k", linewidths=0.4)
    t = np.linspace(0, 2 * np.pi, 400); ax.plot(LABS * np.cos(t), LABS * np.sin(t), color="k", lw=0.8)
    ax.plot([LRE, LRE], [LIM, -LIM], "o", color="#c0392b", ms=4); ax.text(LRE + 0.05, LIM - 0.12, r"$L$"); ax.text(LRE + 0.05, -LIM + 0.05, r"$\bar L$")
    ax.plot([a], [0], "o", color="w", ms=4, mec="k"); ax.text(a - 0.08, 0.08, r"$a$")
    ax.set_xlabel(r"$\mathrm{Re}\,z$"); ax.set_ylabel(r"$\mathrm{Im}\,z$"); ax.set_aspect("equal")
    fig.tight_layout(); fig.savefig(os.path.join(ROOT, "figures", "phase.pdf")); plt.close(fig)

    rep = dict(checks=ck, shape=shape, convexity_reduction=cv, phi1_0=f1_0, phi1_a=f1_a, kappa0_over_phi1=KAPPA0 / f1_0, collar=(xm, m), left=left)
    open(os.path.join(ROOT, "checks.txt"), "w").write(json.dumps(rep, indent=1))
    print(json.dumps(rep, indent=1))


if __name__ == "__main__":
    main()
