#!/usr/bin/env python3
"""Numerics for 'The function G(x) = H_x(2,2)' (papers/g22), 2026-12-08.

Run in papers/g22:  python3 code/g22_numerics.py     (writes values.tex, checks.txt, figures/*.pdf; ~1-2 min)
Kneser's tet and slog are taken from papers/h15/code/h15_numerics.py (Taylor series of tet at 0, 140 terms; slog by Newton).
NUM: double precision, no certified bound.  No number in g22.tex is typed by hand.
"""
import json, math, os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); PAPERS = os.path.dirname(ROOT)
sys.path.insert(0, os.path.join(PAPERS, "h15", "code"))
import h15_numerics as hn
from h15_numerics import tet, slog, kappa, kinv, _poly, T0, T0d

SIG = slog(2.0)
LN2 = math.log(2.0)


def tetp(s):
    """tet'(s), from tet'(s) = tet(s) tet'(s-1)."""
    k = 0
    while s > 0.5:
        s -= 1.0; k += 1
    while s < -0.5:
        s += 1.0; k -= 1
    v, d = _poly(T0, s), _poly(T0d, s)
    for _ in range(k):
        v = math.exp(v); d = v * d
    for _ in range(-k):
        d = d / v; v = math.log(v)
    return d


def B(y):
    """B(y) = y slog'(y) = y / tet'(slog y)  (all real y)."""
    return y / tetp(slog(y))


def mu(u):
    """mu(u) = slog(2 tet u) - u, the slog-advance of doubling; for large u through log^k(2 tet u) = tet(u-k) + eps_k,
    eps_1 = log 2, eps_{j+1} = log1p(eps_j / tet(u-j)), so that tet(u) never overflows."""
    if u <= 2.2:
        return slog(2.0 * tet(u)) - u
    k = int(math.ceil(u - 2.2)); eps = LN2
    for j in range(1, k):
        s = u - j
        inv = math.exp(-tet(s - 1.0)) if s > 2.2 else 1.0 / tet(s)
        eps = math.log1p(eps * inv)
    v = u - k
    return slog(tet(v) + eps) - v


def G(x):
    """G(x) = H_x(2,2) = tet(sigma + mu(u)),  u = sigma + 1 - x   (x < 3 + sigma)."""
    return tet(SIG + mu(SIG + 1.0 - x))


def Gext(x):
    """the analytic continuation through x = 3 + sigma: mu(u) = slog(tet(u+1)^2) - 1 - u  (valid for -3 < u < -1)."""
    u = SIG + 1.0 - x
    q = tet(u + 1.0)
    return tet(SIG + slog(q * q) - 1.0 - u)


def Gp(x):
    """G'(x) = (G / B(G)) (1 - B(2y)/B(y)),  y = tet(sigma + 1 - x)."""
    u = SIG + 1.0 - x; g = G(x)
    if u > 2.2:                                   # B(2y)/B(y) = 1 + mu'(u); use a difference quotient of mu
        return -g / B(g) * (mu(u + 1e-6) - mu(u - 1e-6)) / 2e-6
    y = tet(u)
    return g / B(g) * (1.0 - B(2 * y) / B(y))


def root(f, lo, hi):
    flo = f(lo)
    for _ in range(200):
        mid = 0.5 * (lo + hi); fm = f(mid)
        if (fm < 0) == (flo < 0):
            lo, flo = mid, fm
        else:
            hi = mid
    return 0.5 * (lo + hi)


def logn(v, n):
    for _ in range(n):
        v = math.log(v)
    return v


def expn(v, n):
    for _ in range(n):
        v = math.exp(v)
    return v


def main():
    out = {}
    k0 = kappa(0.0); a = math.log(k0); c = kinv(2.0)
    out.update(sigma=SIG, kappa0=k0, a=a, c=c, kappa1=kappa(1.0))
    # cross-check G against the ladder of h15 (H(t, x, y) = F_t(F_t^{-1} x + F_t^{-1} y))
    xs = [-1.5, -0.5, 0.0, 0.5, 1.0, 1.25, 1.5, 2.0, 2.5, 3.0, 3.5]
    out["G_vs_ladder_max"] = max(abs(G(x) - hn.H(x - 1.0, 2.0, 2.0)) for x in xs)
    # integer ranks, closed forms: G(1-n) = log^n(2 exp^n 2) (n >= 0), G(1) = G(2) = 4, G(3) = exp((log 2)^2)
    ints = {}
    for n in range(0, 4):                      # G(1-n) = log^n(2 exp^n 2) = 2 + e_n, evaluated without overflow
        e = LN2
        for jj in range(n - 1, 0, -1):
            e = math.log1p(e / expn(2.0, jj))
        ints[1 - n] = (G(1.0 - n), 2.0 + e if n > 0 else 4.0)
    ints[2] = (G(2.0), 4.0); ints[3] = (G(3.0), math.exp(LN2 ** 2))
    out["int_values"] = {k: v for k, v in sorted(ints.items())}
    out["int_closed_max"] = max(abs(a_ - b_) for a_, b_ in ints.values())
    # half-integer ranks, closed forms through kappa and c = kappa^{-1}(2): G(k + 1/2) = kappa(H_k(c, c))
    Hk = {-1: math.log(math.exp(c) + LN2), 0: c + LN2, 1: 2 * c, 2: c * c, 3: math.exp(math.log(c) ** 2)}
    halfs = {k: (G(k + 0.5), kappa(v)) for k, v in Hk.items()}
    out["half_values"] = halfs; out["Hk_cc"] = Hk
    out["half_closed_max"] = max(abs(a_ - b_) for a_, b_ in halfs.values())
    # identities e_t = tet(t-1) and floors d_t = tet(t-2) of H_{1+t}, at the half-integer ranks
    out["identities"] = {k: tet(k - 2.0) for k in (0.5, 1.5, 2.5, 3.5)}      # identity of H_k: tet(k-2)
    out["floors"] = {k: tet(k - 3.0) for k in (1.5, 2.5, 3.5)}              # floor of H_k: tet(k-3)
    # slopes
    B2, B4 = B(2.0), B(4.0)
    out.update(B2=B2, B4=B4, Gp1=4 / B4 - 4 / B2, Gp2=4 / B4 - 8 / B2, slope2=2 / B2)
    fd = lambda f, x, h=1e-5: (f(x + h) - f(x - h)) / (2 * h)
    out["Gp_formula_vs_fd_max"] = max(abs(Gp(x) - fd(G, x)) for x in [-1.0, 0.3, 1.0, 1.7, 2.0, 2.4, 3.0, 3.5])
    out["Gp1_check"], out["Gp2_check"] = Gp(1.0) - out["Gp1"], Gp(2.0) - out["Gp2"]
    out["Gp_2sig"] = Gp(2 + SIG); out["Gp_3sig"] = fd(Gext, 3 + SIG)
    out["G_2sig"] = G(2 + SIG)
    # second derivatives at the integer ranks
    fd2 = lambda f, x, h=1e-4: (f(x + h) - 2 * f(x) + f(x - h)) / h ** 2
    out["Gpp1"], out["Gpp2"] = fd(Gp, 1.0), fd(Gp, 2.0)
    # critical points: B(2y) = B(y)
    out["zstar"] = root(Gp, 1.2, 1.9); out["Gstar"] = G(out["zstar"])
    out["ystar"] = tet(SIG + 1 - out["zstar"])
    out["zss"] = root(Gp, 2 + SIG + 1e-6, 3 + SIG - 1e-6); out["Gss"] = G(out["zss"])
    out["yss"] = tet(SIG + 1 - out["zss"])
    # sign of G' on a fine grid of the whole domain: count sign changes
    grid = np.concatenate([np.linspace(-2.0, 3 + SIG - 1e-3, 5000)])
    sg = [Gp(x) for x in grid]
    ch = [float(grid[i]) for i in range(len(grid) - 1) if (sg[i] < 0) != (sg[i + 1] < 0)]
    out["Gp_sign_changes"] = ch
    # the last piece in the q variable: 2 B(q^2) - B(q) on (0,1), sign changes
    qs = np.linspace(1e-4, 1 - 1e-4, 4000)
    lp = [2 * B(q * q) - B(q) for q in qs]
    out["lastpiece_sign_changes"] = [float(qs[i]) for i in range(len(qs) - 1) if (lp[i] < 0) != (lp[i + 1] < 0)]
    # reduction of the last piece: h(q) = log B(q) - log B(q^2) is decreasing iff beta(q) < 2 beta(q^2), beta = v B'(v)/B(v)
    beta = lambda v, h=1e-6: v * (B(v + h) - B(v - h)) / (2 * h) / B(v)
    qb = np.linspace(0.002, 0.998, 500)
    bb = [beta(q) for q in qb]
    out["beta_min"], out["beta_max"] = min(bb), max(bb)
    out["beta_margin"] = min(2 * beta(q * q) - beta(q) for q in qb)
    # inflection points of G
    g2 = [fd(Gp, x, 1e-4) for x in grid]
    out["inflections"] = [root(lambda x: fd(Gp, x, 1e-4), float(grid[i]), float(grid[i + 1]))
                          for i in range(len(grid) - 1) if (g2[i] < 0) != (g2[i + 1] < 0)]
    out["G_at_inflections"] = [G(x) for x in out["inflections"]]
    # the left end: G(x) - 2 ~ (2 log 2 / B(2)) / tet'(sigma - x)
    out["left_ratio"] = {x: (G(x) - 2) * tetp(SIG - x) / (LN2 * tetp(SIG)) for x in (0.0, -0.5, -1.0, -1.5, -2.0)}
    # the right end: G(x) - 2 ~ (2/B(2)) (x - 3 - sigma)
    out["right_ratio"] = {d: (G(3 + SIG - d) - 2) / (-(2 / B2) * d) for d in (1e-1, 1e-2, 1e-3)}
    out["Gext_vs_G"] = max(abs(Gext(x) - G(x)) for x in [2.8, 3.0, 3.3, 3.6])
    out["Gext_beyond"] = {x: Gext(x) for x in (3.8, 4.0, 4.2)}
    # values table
    tx = [-2.0, -1.5, -1.0, -0.5, 0.0, 0.25, 0.5, 0.75, 1.0, 1.25, 1.5, 1.75, 2.0, 2.25, 2.5, 2.75, 3.0, 3.25, 3.5]
    out["table"] = [(x, G(x), Gp(x)) for x in tx]
    json.dump(out, open(os.path.join(ROOT, "checks.txt"), "w"), indent=1, default=str)

    # ---------------------------------------------------------------- values.tex
    L = []
    nc = lambda n, v: L.append(f"\\newcommand{{\\{n}}}{{{v}}}")
    f = lambda v, d=10: f"{v:.{d}f}"
    def sx(v, d=1):
        m, e = f"{v:.{d}e}".split("e")
        return f"\\ensuremath{{{m}\\cdot 10^{{{int(e)}}}}}"
    nc("gsig", f(SIG, 8)); nc("gsigtwo", f(2 + SIG, 8)); nc("gsigthree", f(3 + SIG, 8))
    nc("gkzero", f(k0)); nc("ga", f(a)); nc("gc", f(c)); nc("gkone", f(out["kappa1"]))
    nc("gBtwo", f(B2, 6)); nc("gBfour", f(B4, 6))
    nc("gGpone", f(out["Gp1"], 6)); nc("gGptwo", f(out["Gp2"], 6)); nc("gslope", f(out["slope2"], 6))
    nc("gGppone", f(out["Gpp1"], 4)); nc("gGpptwo", f(out["Gpp2"], 4))
    nc("gzstar", f(out["zstar"], 6)); nc("gGstar", f(out["Gstar"], 6)); nc("gystar", f(out["ystar"], 6))
    nc("gzss", f(out["zss"], 6)); nc("gGss", f(out["Gss"], 6)); nc("gyss", f(out["yss"], 6))
    nc("gGthree", f(math.exp(LN2 ** 2), 8)); nc("gGzero", f(2 + LN2, 8)); nc("gGmone", f(ints[-1][1], 8))
    nc("gGmtwo", f(ints[-2][1], 12))
    for k, name in ((-1, "m"), (0, "z"), (1, "o"), (2, "t"), (3, "h")):
        nc("gH" + name, f(halfs[k][0], 8)); nc("gHk" + name, f(Hk[k], 8))
    nc("gidA", f(out["identities"][0.5], 6)); nc("gidB", f(out["identities"][1.5], 6))
    nc("gidC", f(out["identities"][2.5], 6)); nc("gidD", f(out["identities"][3.5], 6))
    nc("gflB", f(out["floors"][1.5], 6)); nc("gflC", f(out["floors"][2.5], 6)); nc("gflD", f(out["floors"][3.5], 6))
    nc("gchkladder", sx(max(out["G_vs_ladder_max"], 1e-16)))
    nc("gchkint", sx(max(out["int_closed_max"], 1e-16))); nc("gchkhalf", sx(max(out["half_closed_max"], 1e-16)))
    nc("gchkGp", sx(max(out["Gp_formula_vs_fd_max"], 1e-16)))
    nc("gninfl", str(len(out["inflections"])))
    nc("ginflA", f(out["inflections"][0], 4) if out["inflections"] else "--")
    nc("ginflB", f(out["inflections"][1], 4) if len(out["inflections"]) > 1 else "--")
    nc("ginflC", f(out["inflections"][2], 4) if len(out["inflections"]) > 2 else "--")
    nc("gleftA", f(out["left_ratio"][-0.5], 4)); nc("gleftB", f(out["left_ratio"][-1.0], 4))
    nc("gleftC", f(out["left_ratio"][-2.0], 6))
    nc("grightA", f(out["right_ratio"][1e-1], 4)); nc("grightC", f(out["right_ratio"][1e-3], 6))
    nc("gextA", f(out["Gext_beyond"][3.8], 6)); nc("gextB", f(out["Gext_beyond"][4.2], 6))
    nc("gbmin", f(out["beta_min"], 4)); nc("gbmax", f(out["beta_max"], 4)); nc("gbmargin", f(out["beta_margin"], 3))
    nc("gnsignGp", str(len(out["Gp_sign_changes"]))); nc("gnsignlast", str(len(out["lastpiece_sign_changes"])))
    rows = ["\\begin{tabular}{@{}rrr@{\\qquad}rrr@{}}", "\\toprule",
            "$x$ & $G(x)$ & $G'(x)$ & $x$ & $G(x)$ & $G'(x)$ \\\\ \\midrule"]
    T = out["table"]; h = (len(T) + 1) // 2
    for i in range(h):
        l = T[i]; r = T[i + h] if i + h < len(T) else None
        s = f"${l[0]:g}$ & {l[1]:.8f} & ${l[2]:+.6f}$"
        s += (f" & ${r[0]:g}$ & {r[1]:.8f} & ${r[2]:+.6f}$" if r else " & & &")
        rows.append(s + " \\\\")
    rows += ["\\bottomrule", "\\end{tabular}"]
    L.append("\\newcommand{\\gtable}{" + "\n".join(rows) + "}")
    open(os.path.join(ROOT, "values.tex"), "w").write("% generated by code/g22_numerics.py -- do not edit\n" + "\n".join(L) + "\n")
    figures(out)
    print(json.dumps({k: v for k, v in out.items() if k != "table"}, indent=1, default=str))


def figures(out):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams.update({"font.size": 9, "axes.spines.top": False, "axes.spines.right": False})
    ink, grey, blue, red = "#1f1f1f", "#9a9a9a", "#2a5d9f", "#b5452b"
    fig, ax = plt.subplots(figsize=(6.2, 3.3))
    xs = np.linspace(-2.5, 3 + SIG - 1e-3, 900)
    ax.plot(xs, [G(x) for x in xs], color=blue, lw=1.8, label=r"$G(x) = H_x(2,2)$")
    xe = np.linspace(3 + SIG, 4.3, 150)
    ax.plot(xe, [Gext(x) for x in xe], color=blue, lw=1.2, ls=(0, (3, 2)), label="analytic continuation (not $H_x(2,2)$)")
    for lev in (2, 4):
        ax.axhline(lev, color=grey, lw=0.6, zorder=0)
    ax.axvline(3 + SIG, color=grey, lw=0.6, ls=":", zorder=0)
    pts = [(1, 4), (2, 4), (2 + SIG, 2)]
    ax.plot([p[0] for p in pts], [p[1] for p in pts], "o", ms=4.5, color=red, zorder=5)
    hx = [-1.5, -0.5, 0.5, 1.5, 2.5, 3.5]
    ax.plot(hx, [G(x) for x in hx], "s", ms=3.5, color=ink, zorder=5, label="half-integer ranks")
    ax.plot([out["zstar"]], [out["Gstar"]], "^", ms=5, color=ink, zorder=5)
    ax.plot([out["zss"]], [out["Gss"]], "v", ms=5, color=ink, zorder=5)
    ax.annotate(r"$+=\times$", (1, 4), (0.35, 4.25), fontsize=8, arrowprops=dict(arrowstyle="-", lw=0.5))
    ax.annotate(r"$2$ is the identity", (2 + SIG, 2), (1.55, 1.25), fontsize=8, arrowprops=dict(arrowstyle="-", lw=0.5))
    ax.annotate(r"$2$ is the floor", (3 + SIG, 2), (2.65, 3.05), fontsize=8, arrowprops=dict(arrowstyle="-", lw=0.5))
    ax.set_xlabel("rank $x$"); ax.set_ylabel(r"$H_x(2,2)$")
    ax.set_xticks([-2, -1, 0, 1, 2, 3, 4]); ax.set_ylim(0.5, 5.0); ax.set_xlim(-2.5, 4.3)
    ax.legend(loc="lower left", frameon=False, fontsize=7.5)
    fig.tight_layout(); fig.savefig(os.path.join(ROOT, "figures", "G.pdf")); plt.close(fig)
    # derivative
    fig, ax = plt.subplots(figsize=(6.2, 2.4))
    xs = np.linspace(-2.5, 3 + SIG - 1e-3, 700)
    ax.plot(xs, [Gp(x) for x in xs], color=blue, lw=1.6)
    ax.axhline(0, color=grey, lw=0.6, zorder=0)
    for x in (1, 2, 2 + SIG):
        ax.plot([x], [Gp(x)], "o", ms=4, color=red)
    ax.set_xlabel("rank $x$"); ax.set_ylabel("$G'(x)$"); ax.set_xticks([-2, -1, 0, 1, 2, 3])
    fig.tight_layout(); fig.savefig(os.path.join(ROOT, "figures", "Gp.pdf")); plt.close(fig)


if __name__ == "__main__":
    main()
