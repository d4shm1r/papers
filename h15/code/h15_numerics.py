#!/usr/bin/env python3
"""Numerics for 'The operation halfway between addition and multiplication' (papers/h15), 2026-12-08.

Run in papers/h15:   python3 code/h15_numerics.py            (Kneser part, ~10 s)
                     python3 code/h15_numerics.py szekeres   (adds the Szekeres comparison, a few minutes, mpmath)
Writes  values.tex  (\\newcommand values and tables), checks.txt, figures/*.pdf.  Nothing in the paper is typed by hand.

Method (NUM, double precision, no certified bound).
  tet   : Taylor series of Kneser's tet at 0 (radius 2; 140 coefficients from plan/kneser_series.npz, computed from the glued
          chart, LEMMA-P-GATE 13), used on [-1/2, 1/2]; elsewhere tet(s+1) = exp tet(s), tet(s-1) = log tet(s).
  slog  : Newton on tet, after reducing x to [0, 1] by slog(x) = slog(log x) + 1, slog(x) = slog(e^x) - 1.
  F_t   = tet(slog + t), Kneser's iteration semigroup; F_{1/2} = kappa.  Cross-checked against hexp's series for kappa.
  H_{1+t}(x, y) = F_t(F_t^{-1}x + F_t^{-1}y) on (tet(t-2), oo)^2;  F_t^{-1} = tet(slog - t).
  Szekeres : Abel function A_S of ~/book/numerics/szekeres_walker_dressing.py (validated there against Finch's constants to ~27
          digits), psi_S = A_S^{-1}(A_S + 1/2), inverted by the secant method in mpmath.
"""
import json, math, os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
PAPERS = os.path.dirname(ROOT)
T0 = np.load(os.path.join(PAPERS, "plan", "kneser_series.npz"))["t0"].real[:140].copy()
T0d = np.array([n * T0[n] for n in range(1, len(T0))])


def _poly(c, s):
    r = 0.0
    for v in c[::-1]:
        r = r * s + v
    return r


def tet(s):
    if s <= -2.0:
        raise ValueError("tet is defined on (-2, oo)")
    k = 0
    while s > 0.5:
        s -= 1.0; k += 1
    while s < -0.5:
        s += 1.0; k -= 1
    v = _poly(T0, s)
    for _ in range(k):
        v = math.exp(v)
    for _ in range(-k):
        v = math.log(v)
    return v


def slog(x):
    k = 0
    while x > 1.0:
        x = math.log(x); k += 1
    while x < 0.0:
        x = math.exp(x); k -= 1
    # x in [0, 1]: s in [-1, 0]
    s = x - 1.0
    for _ in range(60):
        if s < -0.5:
            v = math.log(_poly(T0, s + 1.0)); dv = _poly(T0d, s + 1.0) / _poly(T0, s + 1.0)
        else:
            v = _poly(T0, s); dv = _poly(T0d, s)
        ds = (v - x) / dv
        s -= ds
        if abs(ds) < 1e-16:
            break
    return s + k


def F(t, x):
    return tet(slog(x) + t)


def Finv(t, y):
    return tet(slog(y) - t)


def H(t, x, y):
    """the conjugated operation of rank 1 + t: F_t(F_t^{-1} x + F_t^{-1} y)."""
    return F(t, Finv(t, x) + Finv(t, y))


def phi_h(x):
    """the height-canonical half-iterate (Lean: IsCanonical.phi_eq_exp_sub_half, phi_eq_log): C^1, not C^2."""
    if x <= -math.log(2.0):
        return math.log(math.exp(x) + 0.5)
    if x <= 0.0:
        return math.exp(x) - 0.5
    return math.exp(phi_h(math.log(x)))


def H_h(x, y):
    return phi_h(math.log(phi_h(x)) + math.log(phi_h(y)))


def kappa(x): return F(0.5, x)
def kinv(y): return Finv(0.5, y)
def H15(x, y): return H(0.5, x, y)


# ------------------------------------------------------------------------------------------------ Kneser part
def kneser():
    out, tex = {}, {}
    sys.path.insert(0, os.path.join(PAPERS, "hexp", "code"))
    import hexp_numerics as hx
    xs = np.linspace(-8, 3, 1101)
    out["kappa_vs_hexp_max"] = max(abs(kappa(x) - hx.phi(x)) for x in xs)
    out["kappa_fe_rel_max"] = max(abs(kappa(kappa(x)) - math.exp(x)) / math.exp(x) for x in xs)
    g = [0.3, 0.5, 1, 2, 3, 5, 10]
    out["H0_is_plus_max"] = max(abs(H(0.0, x, y) - (x + y)) / (x + y) for x in g for y in g)
    out["H1_is_times_max"] = max(abs(H(1.0, x, y) - x * y) / (x * y) for x in g for y in g)
    # the dual formula kappa^{-1}(kappa x kappa y) and the closed forms of section 2
    out["dual_formula_max"] = max(abs(H15(x, y) - kinv(kappa(x) * kappa(y))) / H15(x, y) for x in g for y in g)
    k0 = kappa(0.0); a = math.log(k0)
    out["kappa0"], out["a"] = k0, a
    out["H11_vs_kappa_2k0"] = H15(1, 1) - kappa(2 * k0)
    out["Hee_vs_kappa"] = H15(math.e, math.e) - kappa(2 * math.exp(k0))
    # identity, inverses
    out["identity_check"] = max(abs(H15(x, k0) - x) for x in g)
    inv1 = kappa(-kinv(1.0)); inv2 = kappa(-kinv(2.0))
    out["inverse_of_1"], out["inverse_of_2"] = inv1, inv2
    out["inverse_check"] = max(abs(H15(1.0, inv1) - k0), abs(H15(2.0, inv2) - k0))
    # associativity, distributivity of H_{5/2} over H_{3/2}, the successor recursion
    trip = [(0.3, 1.0, 2.0), (1.0, 2.0, 3.0), (0.7, 5.0, 0.9), (2.0, 2.0, 2.0)]
    out["assoc_max"] = max(abs(H15(H15(x, y), z) - H15(x, H15(y, z))) / H15(x, H15(y, z)) for x, y, z in trip)
    H25 = lambda x, y: kappa(kinv(x) * kinv(y))
    trip2 = [(1.0, 2.0, 3.0), (0.7, 5.0, 0.9), (2.0, 2.0, 2.0), (4.0, 0.6, 1.5)]
    out["distrib_max"] = max(abs(H25(x, H15(y, z)) - H15(H25(x, y), H25(x, z))) / H25(x, H15(y, z)) for x, y, z in trip2)
    k1 = math.exp(k0)                                  # kappa(1), the identity of H_{5/2}
    out["H25_identity_check"] = max(abs(H25(x, k1) - x) for x in [0.7, 1, 2, 5])
    out["succ_recursion_max"] = max(abs(H25(x, H15(y, k1)) - H15(H25(x, y), x)) / H15(H25(x, y), x)
                                    for x, y in [(1.0, 2.0), (3.0, 0.8), (2.0, 2.0)])
    # table of values
    vals = [0.5, 1.0, 2.0, 3.0, 5.0, 10.0]
    tab = [[H15(x, y) for y in vals] for x in vals]
    out["table"] = tab
    # the collapse test and betweenness
    out["H22"] = H15(2.0, 2.0)
    out["H11"] = H15(1.0, 1.0)
    out["H23"] = H15(2.0, 3.0)
    ts = np.linspace(0, 1, 101)
    h22 = [H(t, 2.0, 2.0) for t in ts]
    out["H22_family_min"], out["H22_family_argmin"] = min(h22), float(ts[int(np.argmin(h22))])
    # betweenness on a grid of (0, 20]^2 : min(x+y, xy) <= H <= max(x+y, xy) ?
    grid = np.concatenate([np.linspace(0.02, 1, 50), np.linspace(1.05, 20, 120)])
    viol, worst = 0, 0.0
    for x in grid:
        for y in grid:
            if y < x:
                continue
            h = H15(x, y); lo, hi = min(x + y, x * y), max(x + y, x * y)
            if h < lo - 1e-12 * hi or h > hi + 1e-12 * hi:
                viol += 1; worst = max(worst, (lo - h) if h < lo else (h - hi))
    out["between_violations"], out["between_worst"], out["between_npts"] = viol, worst, int(len(grid) * (len(grid) + 1) / 2)
    # monotonicity in the rank: is t -> H_{1+t}(x, y) monotone for x, y > 0 ?
    mono_bad = []
    for x in [0.2, 0.5, 1.0, 1.5, 2.0, 3.0, 6.0]:
        for y in [0.2, 0.5, 1.0, 1.5, 2.0, 3.0, 6.0]:
            hs = [H(t, x, y) for t in ts]
            d = np.diff(hs)
            if not (np.all(d >= -1e-12) or np.all(d <= 1e-12)):
                mono_bad.append((x, y))
    out["rank_monotone_failures"] = mono_bad
    # the curve where H_{3/2} = x + y and where H_{3/2} = x y, for x = 2: solve in y
    def root(f, lo, hi):
        flo = f(lo)
        for _ in range(200):
            mid = 0.5 * (lo + hi); fm = f(mid)
            if (fm < 0) == (flo < 0):
                lo, flo = mid, fm
            else:
                hi = mid
        return 0.5 * (lo + hi)
    # on the coincidence hyperbola x + y = x y, parametrised by x: y = x/(x-1); compare H with the common value
    out["on_hyperbola"] = [(x, x / (x - 1), H15(x, x / (x - 1)) - x * x / (x - 1)) for x in [1.25, 1.5, 2.0, 3.0, 5.0]]
    out["family_ends"] = {"e_t": [tet(t - 1) for t in (0, 0.25, 0.5, 0.75, 1)], "d_t": [tet(t - 2) for t in (0.25, 0.5, 0.75, 1)]}
    out["H22_family_max"], out["H22_family_argmax"] = max(h22), float(ts[int(np.argmax(h22))])
    out["H00"] = kappa(2 * a)                                    # lim H(x, y) as x, y -> 0+
    # the diagonal: D(w) = kappa(2w) - 2 kappa(w); sign changes on [-8, 5]
    D = lambda w: kappa(2 * w) - 2 * kappa(w)
    ws = np.linspace(-8, 5, 2601); sd = [D(w) for w in ws]
    ch = [(ws[i], ws[i + 1]) for i in range(len(ws) - 1) if (sd[i] < 0) != (sd[i + 1] < 0)]
    out["D_sign_changes"] = len(ch)
    wm, wp = root(D, *ch[0]), root(D, *ch[1])
    out["w_minus"], out["w_plus"] = wm, wp
    out["x1"], out["x2"], out["x3"] = math.exp(wm), math.exp(kinv(wp)), math.exp(wp)
    out["D_at_minus_inf"] = -a
    # the collapse at (2, 2): sigma = slog 2, m(y) = slog(2y) - slog(y), the inflection c of tet, y_B = tet(c+1), y* = argmax m
    out["sigma"] = slog(2.0)
    d2 = lambda s, e=1e-4: (tet(s + e) - 2 * tet(s) + tet(s - e)) / e ** 2
    out["c_inflection"] = root(d2, -0.9, -0.1)
    out["yB"] = tet(out["c_inflection"] + 1)
    mm = lambda y: slog(2 * y) - slog(y)
    dm = lambda y, e=1e-6: (mm(y + e) - mm(y - e)) / (2 * e)
    out["ystar"] = root(dm, 0.8, 1.6)
    out["m2"] = mm(2.0)
    # the coincidence function G(z) = H_z(2,2) - 4: simple zeros, G'(1) = 4/B(4) - 4/B(2), G'(2) = 4/B(4) - 8/B(2)
    dA = lambda y, e=1e-5: (slog(y + e) - slog(y - e)) / (2 * e)
    B2, B4 = 2 * dA(2.0), 4 * dA(4.0)
    out["B2"], out["B4"] = B2, B4
    out["Gp1"], out["Gp2"] = 4 / B4 - 4 / B2, 4 / B4 - 8 / B2
    Gz = lambda z: tet(slog(2 * tet(out["sigma"] - (z - 1))) + (z - 1)) - 4
    out["Gp1_fd"], out["Gp2_fd"] = (Gz(1 + 1e-5) - Gz(1 - 1e-5)) / 2e-5, (Gz(2 + 1e-5) - Gz(2 - 1e-5)) / 2e-5
    out["zstar"] = 1 + out["sigma"] - slog(out["ystar"])
    out["Gmax"] = Gz(out["zstar"])
    # a real-analytic midpoint operation with 2 (+) 2 = 4: Abel function A = g o slog, g(s) = s + eps sin(2 pi s)
    def gauge(eps):
        gg = lambda s: s + eps * math.sin(2 * math.pi * s)
        ginv = lambda u: root(lambda s: gg(s) - u, u - 1.0, u + 1.0)
        f = lambda x: tet(ginv(gg(slog(x)) + 0.5))
        fi = lambda y: tet(ginv(gg(slog(y)) - 0.5))
        return f, fi
    V = lambda eps: (lambda f, fi: f(2 * fi(2.0)))(*gauge(eps))
    out["gauge_V"] = {e: V(e) for e in (0.0, 0.01, 0.02, 0.03, 0.05, 0.1)}
    eps = root(lambda e: V(e) - 4.0, 0.0, 0.05)
    f, fi = gauge(eps)
    c = fi(2.0)
    out["gauge_eps"], out["gauge_c"], out["gauge_check"] = eps, c, f(2 * c) - 4.0
    out["gauge_fe_max"] = max(abs(f(f(x)) - math.exp(x)) / math.exp(x) for x in (-3.0, -0.5, 0.0, 0.7, 1.3, 2.0))
    out["gauge_f0"] = f(0.0)
    return out, ts, h22


# ------------------------------------------------------------------------------------------------ Szekeres part
def szekeres(points):
    sys.path.insert(0, os.path.expanduser("~/book/numerics"))
    import szekeres_walker_dressing as sw
    from mpmath import mp, mpf, findroot, log as mlog
    AS = sw.abel_szekeres()          # sets mp.dps = 30
    mp.dps = 30

    def ASinv(s, guess):
        return findroot(lambda x: AS(x) - s, (mpf(guess) - mpf("0.01"), mpf(guess) + mpf("0.01")), solver="secant", tol=1e-24)

    def psiS(x):
        return ASinv(AS(x) + mpf(1) / 2, kappa(float(x)))

    def psiSinv(y):
        return ASinv(AS(y) - mpf(1) / 2, kinv(float(y)))

    res = {"psiS0": float(psiS(mpf(0))), "psiS0_minus_kappa0": float(psiS(mpf(0))) - kappa(0.0)}
    rows = []
    for x, y in points:
        s = psiSinv(mpf(x)) + psiSinv(mpf(y))
        hs = ASinv(AS(s) + mpf(1) / 2, kappa(float(s)))
        hk = H15(x, y)
        rows.append((x, y, hk, float(hs), float(hs) - hk))
    res["rows"] = rows
    # the largest gap along the diagonal H(x, x), x in a range
    diag = []
    for x in np.linspace(0.2, 4.0, 20):
        s = 2 * psiSinv(mpf(float(x)))
        hs = float(ASinv(AS(s) + mpf(1) / 2, kappa(float(s))))
        diag.append((float(x), hs - H15(float(x), float(x))))
    res["diag"] = diag
    return res


# ------------------------------------------------------------------------------------------------ output
def sci(v, d=2):
    m, e = f"{v:+.{d}e}".split("e")
    return f"{m}\\cdot 10^{{{int(e)}}}"


def sx(v, d=1):
    """a small number as \\ensuremath{m \\cdot 10^{e}}, safe in text and math."""
    m, e = f"{v:.{d}e}".split("e")
    return f"\\ensuremath{{{m}\\cdot 10^{{{int(e)}}}}}"


def fmt(v, d=10):
    return f"{v:.{d}f}"


def main():
    out, ts, h22 = kneser()
    sz = None
    if len(sys.argv) > 1 and sys.argv[1] == "szekeres":
        sz = szekeres([(1.0, 1.0), (2.0, 2.0), (2.0, 3.0), (0.5, 5.0), (3.0, 3.0)])
        json.dump(sz, open(os.path.join(ROOT, "code", "szekeres.json"), "w"), indent=1)
    elif os.path.exists(os.path.join(ROOT, "code", "szekeres.json")):
        sz = json.load(open(os.path.join(ROOT, "code", "szekeres.json")))
    with open(os.path.join(ROOT, "checks.txt"), "w") as f:
        f.write(json.dumps(out, indent=1, default=str))
        if sz:
            f.write("\nSZEKERES\n" + json.dumps(sz, indent=1))
    # values.tex
    L = []
    nc = lambda name, val: L.append(f"\\newcommand{{\\{name}}}{{{val}}}")
    nc("hkappazero", fmt(out["kappa0"]))
    nc("hazero", fmt(out["a"]))
    nc("hekone", fmt(math.exp(out["kappa0"])))
    nc("hHtwotwo", fmt(out["H22"], 8))
    nc("hHoneone", fmt(out["H11"], 8))
    nc("hHtwothree", fmt(out["H23"], 8))
    nc("hinvone", fmt(out["inverse_of_1"], 8))
    nc("hinvtwo", fmt(out["inverse_of_2"], 8))
    nc("hHfamilymin", fmt(out["H22_family_min"], 6))
    nc("hHfamilyargmin", f"{out['H22_family_argmin']:.2f}")
    nc("hbetweennpts", str(out["between_npts"]))
    nc("hbetweenviol", str(out["between_violations"]))
    nc("hresid", sx(max(out['kappa_vs_hexp_max'], 1e-16)))
    nc("hfe", sx(out['kappa_fe_rel_max']))
    nc("hdual", sx(max(out['dual_formula_max'], 1e-16)))
    nc("hassoc", sx(max(out['assoc_max'], 1e-16)))
    nc("hdistrib", sx(max(out['distrib_max'], 1e-16)))
    nc("hplus", sx(max(out['H0_is_plus_max'], 1e-16)))
    nc("htimes", sx(max(out['H1_is_times_max'], 1e-16)))
    nc("hHfamilymax", fmt(out["H22_family_max"], 4))
    nc("hHfamilyargmax", f"{out['H22_family_argmax']:.2f}")
    nc("hHzero", fmt(out["H00"], 6))
    nc("hwminus", fmt(out["w_minus"], 6)); nc("hwplus", fmt(out["w_plus"], 6))
    nc("hsigma", fmt(out["sigma"], 8)); nc("hsigmathree", fmt(3 + out["sigma"], 4))
    nc("hcinfl", fmt(out["c_inflection"], 5)); nc("hyB", fmt(out["yB"], 4)); nc("hystar", fmt(out["ystar"], 4))
    nc("hmtwo", fmt(out["m2"], 6))
    nc("hBtwo", fmt(out["B2"], 5)); nc("hBfour", fmt(out["B4"], 5))
    nc("hGpone", fmt(out["Gp1"], 5)); nc("hGptwo", fmt(out["Gp2"], 5))
    nc("hzstar", fmt(out["zstar"], 4)); nc("hGmax", fmt(out["Gmax"], 5))
    nc("hgeps", fmt(out["gauge_eps"], 8)); nc("hgc", fmt(out["gauge_c"], 6))
    nc("hgVfive", fmt(out["gauge_V"][0.05], 4)); nc("hgfe", sx(max(out["gauge_fe_max"], 1e-16)))
    nc("hgcheck", sx(max(abs(out["gauge_check"]), 1e-16)))
    nc("hxone", fmt(out["x1"], 5)); nc("hxtwo", fmt(out["x2"], 5)); nc("hxthree", fmt(out["x3"], 5))
    vals = [0.5, 1.0, 2.0, 3.0, 5.0, 10.0]
    rows = ["\\begin{tabular}{@{}r" + "r" * len(vals) + "@{}}", "\\toprule",
            "$x \\backslash y$ & " + " & ".join(f"${v:g}$" for v in vals) + " \\\\ \\midrule"]
    for x, r in zip(vals, out["table"]):
        rows.append(f"${x:g}$ & " + " & ".join(f"{v:.6f}" for v in r) + " \\\\")
    rows += ["\\bottomrule", "\\end{tabular}"]
    L.append("\\newcommand{\\hvaluetable}{" + "\n".join(rows) + "}")
    hyp = ["\\begin{tabular}{@{}rrrr@{}}", "\\toprule", "$x$ & $y = x/(x-1)$ & $x + y = xy$ & $H_{3/2}(x,y) - xy$ \\\\ \\midrule"]
    for x, y, d in out["on_hyperbola"]:
        hyp.append(f"${x:g}$ & ${y:.4g}$ & ${x * y:.4g}$ & ${d:+.6f}$ \\\\")
    hyp += ["\\bottomrule", "\\end{tabular}"]
    L.append("\\newcommand{\\hhyptable}{" + "\n".join(hyp) + "}")
    if sz:
        nc("hpsiSzero", fmt(sz["psiS0"]))
        nc("hpsiSgap", sx(sz['psiS0_minus_kappa0'], 2))
        st = ["\\begin{tabular}{@{}rrrrrr@{}}", "\\toprule",
              "$x$ & $y$ & $H^{\\mathrm K}_{3/2}(x,y)$ & $H^{\\mathrm S}_{3/2}(x,y)$ & $H^{\\mathrm S} - H^{\\mathrm K}$"
              " & $H^{\\mathrm h}_{3/2}(x,y)$ \\\\ \\midrule"]
        for x, y, hk, hs, d in sz["rows"]:
            st.append(f"${x:g}$ & ${y:g}$ & {hk:.8f} & {hs:.8f} & ${sci(d)}$ & {H_h(x, y):.6f} \\\\")
        st += ["\\bottomrule", "\\end{tabular}"]
        L.append("\\newcommand{\\hszektable}{" + "\n".join(st) + "}")
        nc("hszekdiagmax", sx(max(abs(d) for _, d in sz['diag'])))
    open(os.path.join(ROOT, "values.tex"), "w").write("% generated by code/h15_numerics.py -- do not edit\n" + "\n".join(L) + "\n")
    figures(ts, h22, out)
    print(json.dumps({k: v for k, v in out.items() if k not in ("table",)}, indent=1, default=str))
    if sz:
        print(json.dumps(sz, indent=1))


def figures(ts, h22, out):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.colors import ListedColormap
    from matplotlib.patches import Patch
    plt.rcParams.update({"font.size": 9, "axes.spines.top": False, "axes.spines.right": False,
                         "axes.grid": True, "grid.color": "#e6e6e6", "grid.linewidth": 0.6})
    ink, grey = "#1f1f1f", "#8a8a8a"
    blue, orange, aqua = "#257de0", "#f47230", "#00b894"          # categorical slots 1-3 (validated)
    ramp = ["#9dc8f7", "#519ced", "#257de0", "#1b64be", "#0e3d7e"]  # sequential blue: t is a magnitude
    # Figure 1: y -> H_{1+t}(2, y), t = 0, 1/4, 1/2, 3/4, 1
    fig, ax = plt.subplots(figsize=(5.2, 3.3))
    ys = np.linspace(0.05, 4.0, 300)
    for t, col in zip([0, 0.25, 0.5, 0.75, 1.0], ramp):
        hv = [H(t, 2.0, y) for y in ys]
        lab = {0: "$t=0$: $2+y$", 1.0: "$t=1$: $2y$", 0.5: "$t=1/2$: $H_{3/2}(2,y)$"}.get(t, f"$t={t:g}$")
        ax.plot(ys, hv, color=col, lw=2.2 if t == 0.5 else 1.2, label=lab)
    ax.axvline(out["kappa0"], color=grey, lw=0.8, ls=":")
    ax.annotate("$y=\\kappa_0$, identity of $H_{3/2}$", (out["kappa0"], 7.4), xytext=(0.6, 7.4), fontsize=8, color="#555555",
                va="center")
    ax.set_xlabel("$y$"); ax.set_ylabel("$H_{1+t}(2, y)$")
    ax.set_xlim(0, 4); ax.set_ylim(0, 8.2)
    ax.legend(frameon=False, fontsize=8, loc="lower right")
    fig.tight_layout(); fig.savefig(os.path.join(ROOT, "figures", "family.pdf")); plt.close(fig)
    # Figure 2: t -> H_{1+t}(2,2), H_{1+t}(2,3); identity e_t and floor d_t
    fig, axs = plt.subplots(1, 2, figsize=(6.4, 2.7))
    ax = axs[0]
    ax.plot(ts, h22, color=blue, lw=1.8, label="$H_{1+t}(2,2)$")
    ax.plot(ts, [H(t, 2.0, 3.0) for t in ts], color=orange, lw=1.8, label="$H_{1+t}(2,3)$")
    ax.axhline(4, color=grey, lw=0.8, ls=":")
    ax.set_xlabel("$t$"); ax.legend(frameon=False, fontsize=8, loc="center right")
    ax.set_title("values along the family", fontsize=9)
    ax = axs[1]
    ts2 = np.linspace(0, 1, 101)
    ax.plot(ts2, [tet(t - 1) for t in ts2], color=aqua, lw=1.8, label="identity $e_t=\\mathrm{tet}(t-1)$")
    tt = ts2[ts2 > 0.04]
    ax.plot(tt, [tet(t - 2) for t in tt], color=ink, lw=1.2, ls="--", label="floor $d_t=\\mathrm{tet}(t-2)$")
    ax.axvline(0.5, color=grey, lw=0.8, ls=":")
    ax.set_ylim(-4, 1.2); ax.set_xlabel("$t$"); ax.legend(frameon=False, fontsize=8, loc="lower right")
    ax.set_title("identity and domain of $H_{1+t}$", fontsize=9)
    fig.tight_layout(); fig.savefig(os.path.join(ROOT, "figures", "rank.pdf")); plt.close(fig)
    # Figure 3: where H_{3/2} lies relative to + and x on (0, 4]^2
    n = 201
    g = np.linspace(0.025, 4.0, n)
    Z = np.zeros((n, n))
    for i, y in enumerate(g):
        for j, x in enumerate(g):
            h = H15(x, y); lo, hi = min(x + y, x * y), max(x + y, x * y)
            Z[i, j] = 0 if h < lo else (2 if h > hi else 1)
    fig, ax = plt.subplots(figsize=(3.9, 3.6))
    cmap = ListedColormap(["#b6d5f8", "#f2f2f2", "#fbc6a8"])
    ax.grid(False)
    # vector fills (an embedded raster image of odd width is mis-rendered by poppler)
    ax.contourf(g, g, Z, levels=[-0.5, 0.5, 1.5, 2.5], colors=["#b6d5f8", "#f2f2f2", "#fbc6a8"])
    xx = np.linspace(1.34, 4.0, 200)
    ax.plot(xx, xx / (xx - 1), color=ink, lw=1.0, label="$x+y=xy$")
    ax.plot([0, 4], [0, 4], color=grey, lw=0.6, ls=":")
    for v, nm in [(out["x1"], "$x_1$"), (out["x2"], "$x_2$"), (out["x3"], "$x_3$")]:
        ax.plot([v], [v], "o", ms=4, color=ink)
        ax.annotate(nm, (v, v), xytext=(4, -9), textcoords="offset points", fontsize=8)
    ax.set_xlim(0, 4); ax.set_ylim(0, 4); ax.set_aspect("equal"); ax.grid(False)
    ax.set_xlabel("$x$"); ax.set_ylabel("$y$")
    handles = [Patch(facecolor="#fbc6a8", label="above both"), Patch(facecolor="#f2f2f2", edgecolor="#cccccc", label="between"),
               Patch(facecolor="#b6d5f8", label="below both"), plt.Line2D([], [], color=ink, lw=1.0, label="$x+y=xy$")]
    ax.legend(handles=handles, frameon=True, framealpha=0.9, fontsize=7.5, loc="upper right")
    fig.tight_layout(); fig.savefig(os.path.join(ROOT, "figures", "regions.pdf"), dpi=200)
    plt.close(fig)


if __name__ == "__main__":
    main()
