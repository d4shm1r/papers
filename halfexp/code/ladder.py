#!/usr/bin/env python3
"""Figure for construction.tex: the three rungs of the iteration ladder on R.

F is not determined by F(F(x)) = e^x alone: it is fixed by a choice on one
interval.  Here F(0) = c is chosen, so a = log c and F(a) = 0, and F is extended
off [a,0] by the functional equation.  The curve drawn is therefore ONE solution,
not a distinguished one -- but it satisfies F(F(x)) = e^x to machine precision,
so every relation the figure illustrates is exact.

Rungs: f_1 = exp, f_{1/2} = F, f_0 = id.  Colours encode the index t: the two
warm exponential rungs (dark and light red, from the validated diverging
scale) and neutral grey at t = 0, drawn dashed so it reads as reference.
"""
import numpy as np
import os
import matplotlib
matplotlib.use("Agg")
FIGDIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), os.pardir, "figures")
import matplotlib.pyplot as plt
from math import exp, log

# ---------------------------------------------------------------- the solution
c = 0.5                      # F(0) = c, free within (0,1)
a = log(c)                   # F(a) = 0, and inf F = a
p = q = c**0.5               # seed slopes; F'(F(x))F'(x)=e^x forces only p*q=c
h = -a

def s(x):                    # cubic Hermite seed on [a,0] -> [0,c]
    t = (x - a)/h
    return (t**3 - 2*t**2 + t)*h*p + (-2*t**3 + 3*t**2)*c + (t**3 - t**2)*h*q

def sinv(y):
    lo, hi = a, 0.0
    for _ in range(90):
        m = 0.5*(lo + hi)
        if s(m) < y: lo = m
        else:        hi = m
    return 0.5*(lo + hi)

def F(x):
    if a <= x <= 0.0: return s(x)
    if x < a:         return sinv(exp(x))
    return exp(Finv(x))

def Finv(y):
    if 0.0 <= y <= c: return sinv(y)
    if y < 0.0:       return log(s(y))
    return F(log(y))

# ------------------------------------------------------------------- palette
RED_D, RED_L = "#8f1a0e", "#dd5f34"      # t = +1, +1/2
GREY         = "#6f6f6a"                  # t = 0
INK, MUTED   = "#0b0b0b", "#52514e"

LO, HI = -3.0, 4.0
YLO = -1.5                        # nothing lives below y = x here
fig, ax = plt.subplots(figsize=(6.4, 5.3))

# grid and axes, recessive
ax.grid(True, color="#e6e5e2", lw=0.6, zorder=0)
ax.axhline(0, color="#b9b8b4", lw=0.9, zorder=1)
ax.axvline(0, color="#b9b8b4", lw=0.9, zorder=1)

# f_0 = id, the lower bound of the sandwich: dashed, so it reads as reference
xx = np.linspace(LO, HI, 2)
ax.plot(xx, xx, color=GREY, lw=1.6, ls=(0, (5, 4)), zorder=3)

# the two non-trivial rungs
xe = np.linspace(LO, log(HI), 600)
ax.plot(xe, np.exp(xe), color=RED_D, lw=2.0, zorder=5)

xf = np.linspace(LO, HI, 800)
ax.plot(xf, [F(x) for x in xf], color=RED_L, lw=2.0, zorder=5)

# horizontal asymptote y = a of F at -infinity (eq:rangebox)
ax.plot([LO, 0.0], [a, a], color=RED_L, lw=1.0, ls=(0, (1, 3)), zorder=2)
ax.annotate(r"$y=a$", (LO + 0.08, a - 0.07), va="top", fontsize=9, color=MUTED)

# the ordering x < F(x) < e^x at one probe point (eq:ordered)
xp = 1.2
ax.plot([xp, xp], [xp, exp(xp)], color="#c9c8c4", lw=1.0, zorder=2)
for yv, col in ((exp(xp), RED_D), (F(xp), RED_L), (xp, GREY)):
    ax.plot([xp], [yv], "o", ms=4.5, color=col, mec="white", mew=1.0, zorder=8)
ax.annotate("three values,\nordered by $t$", (xp, exp(xp)),
            textcoords="offset points", xytext=(-12, -8), ha="right", fontsize=8.5,
            color=MUTED, linespacing=1.3)

# the distinguished points of the orbit a -> 0 -> c -> 1
pts = [(a, 0.0), (0.0, c), (c, 1.0)]
ax.plot(*zip(*pts), "o", ms=5.5, color=RED_L, mec="white", mew=1.2, zorder=7)
ax.annotate(r"$(a,\,0)$", (a, 0), textcoords="data", xytext=(-1.55, -1.0),
            ha="center", fontsize=9, color=MUTED,
            arrowprops=dict(arrowstyle="-", lw=0.7, color="#b9b8b4",
                            shrinkA=2, shrinkB=4))
ax.annotate(r"$(0,\,e^{a})$", (0, c), textcoords="offset points",
            xytext=(-58, 12), ha="left", fontsize=9, color=MUTED,
            arrowprops=dict(arrowstyle="-", lw=0.7, color="#b9b8b4",
                            shrinkA=2, shrinkB=3))

# a on the x-axis
ax.plot([a], [0], marker="|", ms=9, color=INK, zorder=8)
ax.annotate(r"$a$", (a, 0), textcoords="offset points", xytext=(-1, 6),
            ha="right", fontsize=10, color=INK)

# direct labels, one per rung -- identity is never colour-alone
lbl = dict(fontsize=10.5, fontweight="medium")
ax.annotate(r"$f_{1}=e^{x}$",        (log(3.55), 3.55), xytext=(-46, 6),
            textcoords="offset points", color=RED_D, **lbl)
ax.annotate(r"$f_{1/2}$",          (2.05, F(2.05)),  xytext=(9, -6),
            textcoords="offset points", color=RED_L, **lbl)
ax.annotate(r"$f_{0}=x$",            (3.35, 3.35),     xytext=(6, -4),
            textcoords="offset points", color=GREY,   **lbl)

ax.set_xlim(LO, HI); ax.set_ylim(YLO, HI)
ax.set_aspect("equal")            # keeps the identity at 45 degrees
ax.set_xlabel(r"$x$", fontsize=11)
ax.set_ylabel(r"$f_{t}(x)$", fontsize=11)
for sp in ("top", "right"): ax.spines[sp].set_visible(False)
for sp in ("left", "bottom"): ax.spines[sp].set_color("#c9c8c4")
ax.tick_params(colors=MUTED, labelsize=9)

fig.tight_layout()
fig.savefig(os.path.join(FIGDIR, "ladder.pdf"))
fig.savefig(os.path.join(FIGDIR, "ladder.png"), dpi=150)
print("a =", a, " F(0) =", c)
print("max rel err F(F(x))-e^x:",
      max(abs(F(F(x)) - exp(x))/max(1, exp(x)) for x in np.linspace(-6, 3.5, 300)))
