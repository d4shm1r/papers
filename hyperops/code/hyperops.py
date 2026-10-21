#!/usr/bin/env python3
"""Figures for hyperoperation.tex: the rungs of the RANK ladder, and their ends.

The rank ladder is G_1(x) = e + x, G_2(x) = e x, G_3(x) = e^x, G_4 = tet,
G_5 = pent, G_6 = hex, each rung the superfunction of the one below:

        G_{n+1}(x+1) = G_n(G_{n+1}(x)),     G_{n+1}(0) = 1  (n >= 2).

As in ladder.py, the recursion does NOT determine a rung: each new rung is fixed
by a seed on one unit interval, here [-1,0], and extended by the recursion.  The
curves drawn are therefore ONE family, not a distinguished one -- but they
satisfy the recursion to machine precision, so every relation the figures
illustrate is exact.

The seed for tetration is tuned so that tet(-1/2) = kappa(0) = 0.4985632879...,
the canonical value of construction.tex; the seeds above rank 4 are the plain
C^1 seed x+1.  Note the degeneracy this produces: with seed x+1 every rung
agrees with the one below on [-1,1], so the strict rank ordering is visible only
for x > 1.

Emits figures/hyperrungs.{pdf,png} and figures/hyperends.{pdf,png}, and prints
the constants quoted in hyperoperation.tex.
"""
import sys
import numpy as np
import os
import matplotlib
matplotlib.use("Agg")
FIGDIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), os.pardir, "figures")
import matplotlib.pyplot as plt
from math import exp, log

sys.setrecursionlimit(100000)
NEG = float("-inf")
POS = float("inf")
KAPPA = 0.49856328794111443            # construction.tex, eq:kappa

# ------------------------------------------------------------------- the seeds
# s(x) = x + 1 - eps*(1 - cos(2 pi (x+1))) on [-1,0]: s(-1)=0, s(0)=1,
# s'(-1) = s'(0) = 1, so the C^1 gluing condition holds at every node.
EPS4 = (0.5 - KAPPA) / 2.0             # makes tet(-1/2) = kappa(0)

def seed(x, eps):
    return x + 1.0 - eps * (1.0 - np.cos(2.0 * np.pi * (x + 1.0)))

# --------------------------------------------------------------- rank 3: exp
def G3(x):
    return exp(x)

# --------------------------------------------------------------- rank 4: tet
def tet(x):
    if x <= -2.0:  return NEG
    if -1.0 <= x <= 0.0: return seed(x, EPS4)
    if x > 0.0:
        v = tet(x - 1.0)
        return exp(v) if v < 709.0 else POS
    v = tet(x + 1.0)
    return log(v) if v > 0.0 else NEG

def invert(F, y, lo, hi):
    """Bisect the increasing F on (lo,hi) for F(x) = y; None if out of range."""
    if F(hi) < y or F(lo) > y: return None
    for _ in range(200):
        m = 0.5 * (lo + hi)
        if F(m) < y: lo = m
        else:        hi = m
    return 0.5 * (lo + hi)

def slog(y):                            # inverse of tet, defined on all of R
    if y > 1.0:  return 1.0 + slog(log(y))
    if y < 0.0:  return slog(exp(y)) - 1.0
    return invert(tet, y, -1.0, 0.0)

# --------------------------------------------------------------- rank 5: pent
def pent(x):
    if -1.0 <= x <= 0.0: return seed(x, 0.0)
    if x > 0.0:
        v = pent(x - 1.0)
        return tet(v) if v < 4.0 else POS
    v = pent(x + 1.0)
    return slog(v) if v > Q4 else NEG

def pentinv(y):
    if y > 1.0:  return 1.0 + pentinv(slog(y))
    if y < 0.0:  return pentinv(tet(y)) - 1.0 if y > Q4 else None
    return invert(pent, y, -1.0, 0.0)

# --------------------------------------------------------------- rank 6: hex
def hexa(x):
    if -1.0 <= x <= 0.0: return seed(x, 0.0)
    if x > 0.0:
        v = hexa(x - 1.0)
        return pent(v) if v < 2.0 else POS
    v = hexa(x + 1.0)
    if v == NEG or v <= Q4: return NEG
    w = pentinv(v)
    return w if w is not None else NEG

# ------------------------------------------------------------- the constants
def fixed_point(F, lo, hi):
    """The unique crossing of F with the identity in (lo,hi)."""
    for _ in range(200):
        m = 0.5 * (lo + hi)
        if F(m) < m: lo = m
        else:        hi = m
    return 0.5 * (lo + hi)

Q4 = fixed_point(tet, -1.999999, -1.0)          # tet(q4) = q4, in (-2,-1)
P5 = Q4                                          # asymptote of pentation
XSTAR6 = invert(hexa, Q4, -2.9999, -2.0)         # hex(x*) = p_5
D6 = XSTAR6 - 1.0                                # left endpoint of hexation
Q6 = fixed_point(hexa, D6 + 1e-9, -3.0)          # hex(q6) = q6, in (d6,-3)

# ------------------------------------------------------------------- palette
RED_D, RED_M, RED_L = "#8f1a0e", "#c3411f", "#dd5f34"
BLU_D, BLU_L        = "#123b63", "#3f7bb0"
GREY, INK, MUTED    = "#6f6f6a", "#0b0b0b", "#52514e"
FAINT               = "#c9c8c4"

# ============================================================== figure 1: rungs
LO, HI, YLO, YHI = -4.2, 3.2, -2.6, 8.0
fig, ax = plt.subplots(figsize=(6.6, 5.4))
ax.grid(True, color="#e6e5e2", lw=0.6, zorder=0)
ax.axhline(0, color="#b9b8b4", lw=0.9, zorder=1)
ax.axvline(0, color="#b9b8b4", lw=0.9, zorder=1)

xx = np.linspace(LO, HI, 2)
ax.plot(xx, xx, color=GREY, lw=1.4, ls=(0, (5, 4)), zorder=3)            # identity
ax.plot(xx, xx + 1.0, color=GREY, lw=1.2, ls=(0, (1, 2.5)), zorder=3)    # successor

def curve(f, lo, hi, n=1200):
    xs = np.linspace(lo, hi, n)
    out = []
    for x in xs:
        y = f(x)
        if y is not None and np.isfinite(y) and YLO - 3.0 < y < YHI + 40.0:
            out.append((x, y))
    return np.array([p[0] for p in out]), np.array([p[1] for p in out])

for f, lo, col in ((lambda x: np.e + x, LO,      BLU_D),
                   (lambda x: np.e * x, LO,      BLU_L),
                   (G3,                 LO,      RED_L),
                   (tet,                -1.9999, RED_M),
                   (pent,               LO,      RED_D)):
    xs, ys = curve(f, lo, HI)
    ax.plot(xs, ys, color=col, lw=2.0, zorder=5)

# asymptote of pentation, vertical asymptote of tetration
ax.plot([LO, 0.0], [P5, P5], color=RED_D, lw=1.0, ls=(0, (1, 3)), zorder=2)
ax.annotate(r"$y=p_{5}=q_{4}$", (LO + 0.06, P5 + 0.10), va="bottom",
            fontsize=8.5, color=MUTED)
ax.plot([-2.0, -2.0], [YLO, 1.15], color=RED_M, lw=1.0, ls=(0, (1, 3)), zorder=2)
ax.annotate(r"$x=d_{4}=-2$", (-2.0, 1.28), ha="center", fontsize=8.5, color=MUTED)

# the pivot column: every rung of rank >= 2 passes through (1, e)
ax.plot([1.0], [np.e], "o", ms=6.0, color=INK, mec="white", mew=1.2, zorder=9)
ax.annotate(r"$(1,\,e)$", (1.0, np.e), textcoords="offset points",
            xytext=(9, -12), ha="left", fontsize=9, color=INK)

# the staircase H_z(-k) = -(k-1)
stair = [(0.0, 1.0), (-1.0, 0.0), (-2.0, -1.0), (-3.0, -2.0)]
ax.plot(*zip(*stair), "o", ms=4.6, color=RED_D, mec="white", mew=1.0, zorder=8)
ax.annotate(r"staircase $H_{z}(-k) = -(k-1)$", (1.15, -2.25), ha="left",
            fontsize=8.5, color=MUTED)

# fixed point of tetration
ax.plot([Q4], [Q4], "s", ms=5.0, color=RED_M, mec="white", mew=1.0, zorder=8)
ax.annotate(r"$q_{4}$", (Q4, Q4), textcoords="offset points", xytext=(9, -11),
            ha="left", fontsize=9, color=MUTED)

# direct labels: horizontal leaders into the empty upper-left quadrant
def at_height(f, y, lo, hi):
    for _ in range(80):
        m = 0.5 * (lo + hi)
        if f(m) < y: lo = m
        else:        hi = m
    return 0.5 * (lo + hi)

for f, y, txt, col in ((pent, 7.2, r"$H_{5}=\mathrm{pent}$", RED_D),
                       (tet,  6.2, r"$H_{4}=\mathrm{tet}$",  RED_M),
                       (G3,   5.2, r"$H_{3}=e^{x}$",         RED_L)):
    ax.annotate(txt, (at_height(f, y, 0.0, 3.0), y), textcoords="data",
                xytext=(-0.25, y), ha="right", va="center", fontsize=10,
                fontweight="medium", color=col,
                arrowprops=dict(arrowstyle="-", lw=0.8, color="#a9a8a4",
                                shrinkA=4, shrinkB=3))
lbl = dict(fontsize=10, fontweight="medium")
ax.annotate(r"$H_{2}=e\,x$",  (-0.85, np.e * -0.85), xytext=(9, -1),
            textcoords="offset points", ha="left", color=BLU_L, **lbl)
ax.annotate(r"$H_{1}=e+x$",   (-2.9, np.e - 2.9),  xytext=(0, -14),
            textcoords="offset points", ha="center", color=BLU_D, **lbl)
ax.annotate(r"$H_{0}=x+1$", (2.95, 3.95), xytext=(0, 7),
            textcoords="offset points", ha="center", color=GREY, fontsize=9.5)
ax.annotate(r"$\mathrm{id}$", (3.05, 3.05), xytext=(0, -13),
            textcoords="offset points", ha="center", color=GREY, fontsize=9.5)

ax.set_xlim(LO, HI); ax.set_ylim(YLO, YHI)
ax.set_xlabel(r"$x$", fontsize=11)
ax.set_ylabel(r"$H_{z}(x)$", fontsize=11)
for sp in ("top", "right"): ax.spines[sp].set_visible(False)
for sp in ("left", "bottom"): ax.spines[sp].set_color(FAINT)
ax.tick_params(colors=MUTED, labelsize=9)
fig.tight_layout()
fig.savefig(os.path.join(FIGDIR, "hyperrungs.pdf"))
fig.savefig(os.path.join(FIGDIR, "hyperrungs.png"), dpi=150)

# ============================================================== figure 2: ends
fig2, ax2 = plt.subplots(figsize=(6.6, 3.6))
LOX, HIX = -5.0, 1.6
ranks = [1, 2, 3, 4, 5, 6, 7]
dom = {1: NEG, 2: NEG, 3: NEG, 4: -2.0, 5: NEG, 6: D6, 7: NEG}
ran = {1: NEG, 2: NEG, 3: 0.0, 4: NEG, 5: Q4, 6: NEG, 7: Q6}
fix = {2: 0.0, 4: Q4, 6: Q6}
TOP = len(ranks)
for i, n in enumerate(ranks):
    y = TOP - i
    for val, off, c_bar, c_end in ((dom[n], +0.16, BLU_L, BLU_D),
                                   (ran[n], -0.16, RED_L, RED_D)):
        x0 = LOX if val == NEG else val
        ax2.plot([x0, HIX], [y + off, y + off], color=c_bar, lw=3.2,
                 solid_capstyle="butt", zorder=4)
        if val == NEG:
            ax2.plot([LOX], [y + off], marker=(3, 0, 90), ms=5.5, color=c_bar, zorder=5)
        else:
            ax2.plot([val], [y + off], "|", ms=11, color=c_end, mew=2.0, zorder=5)
    if n in fix:
        ax2.plot([fix[n]], [y], "s", ms=4.6, color=INK, mec="white", mew=1.0, zorder=6)
    ax2.annotate(r"$H_{%d}$" % n, (LOX - 0.35, y), ha="right", va="center",
                 fontsize=9.5, color=INK)
    ax2.annotate("F" if dom[n] != NEG else "I", (HIX + 0.18, y), ha="left",
                 va="center", fontsize=9, color=MUTED)

ax2.annotate("domain", (HIX - 0.05, TOP + 0.80), ha="right", fontsize=8.5, color=BLU_D)
ax2.annotate("range",  (HIX - 0.05, TOP + 0.50), ha="right", fontsize=8.5, color=RED_D)
ax2.annotate("type",   (HIX + 0.18, TOP + 0.50), ha="left",  fontsize=8.5, color=MUTED)
ax2.plot([LOX - 0.15], [0.55], "s", ms=4.6, color=INK, mec="white", mew=1.0)
ax2.annotate("fixed point", (LOX + 0.02, 0.55), ha="left", va="center",
             fontsize=8.5, color=MUTED)
ax2.set_xlim(LOX - 1.1, HIX + 0.6); ax2.set_ylim(0.15, TOP + 1.1)
ax2.set_yticks([])
ax2.set_xlabel(r"$x$", fontsize=11)
for sp in ("top", "right", "left"): ax2.spines[sp].set_visible(False)
ax2.spines["bottom"].set_color(FAINT)
ax2.tick_params(colors=MUTED, labelsize=9)
ax2.axvline(0, color="#e0dfdc", lw=0.9, zorder=0)
fig2.tight_layout()
fig2.savefig(os.path.join(FIGDIR, "hyperends.pdf"))
fig2.savefig(os.path.join(FIGDIR, "hyperends.png"), dpi=150)

# --------------------------------------------------------------- the numbers
print("tet(-1/2)      =", tet(-0.5), "   (kappa(0) =", KAPPA, ")")
print("q4  (fixed pt of tet, in (-2,-1))  =", Q4)
print("p5  (asymptote of pent)            =", P5)
print("hex^{-1}(p5)                       =", XSTAR6)
print("d6  (left endpoint of hex)         =", D6)
print("q6  (fixed pt of hex, in (d6,-3))  =", Q6)
print("staircase: pent(-2) =", pent(-2.0), " hex(-3) =", hexa(-3.0))
print("pivot:     tet(1) =", tet(1.0), " pent(1) =", pent(1.0), " hex(1) =", hexa(1.0))
err = max(abs(pent(x + 1.0) - tet(pent(x))) / max(1.0, abs(pent(x + 1.0)))
          for x in np.linspace(-3.0, 1.2, 200))
print("max rel err  pent(x+1) - tet(pent(x)):", err)
