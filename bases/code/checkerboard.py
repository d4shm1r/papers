#!/usr/bin/env python3
"""Figure for base.tex, Section 5: type against rank and base for the integer ladder.

Every cell is a theorem, not a computation.  For integer rank n >= 3 and base a > 1:

    a >= 2          type alternates, I at odd n, F at even n, for EVERY continuous
                    ladder (Thm 3.5, the ladder theorem);
    b* < a < 2      rank 3 is I and rank 4 is F for every ladder; from rank 5 up the
                    alternation holds for SOME ladders and fails for others
                    (Thm 5.2 and Prop 3.4);
    eta < a <= b*   rank 3 I, rank 4 F (with a fixed point in (1,3] besides the one in
                    (-2,-1)); no continuous ladder alternates (Thm 5.2);
    1 < a <= eta    a^x has a fixed point, so rank 3 is F, and so is rank 4 (tet_a(n)
                    converges to the lower fixed point of a^x): the alternation breaks.

Rank 4 is F whenever a > eta for every ladder: rank 3 is of type I with floor 0, so
Rank Thm 3.4(b) gives d_4 = -2, tet_a -> -inf there, and tet_a(-1) = 0 > -1.

Emits figures/checkerboard.{pdf,png} and prints the constants drawn.
"""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from mpmath import mp, findroot, e, exp

FIGDIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), os.pardir, "figures")

mp.dps = 20
ETA = float(exp(1 / e))                                     # e^{1/e}
ASTAR = float(findroot(lambda a: a**a - 2, 1.56))           # a^a = 2
BSTAR = float(findroot(lambda a: a**(a**a) - 3, 1.63))      # a^{a^a} = 3
E = float(e)
A_LO, A_HI = 1.0, 3.0
RANKS = range(3, 10)

# house colours (rank/code/hyperops.py): red = type F, blue = type I
RED, BLUE = "#c3411f", "#3f7bb0"
RED_T, BLUE_T = "#efc9bd", "#c6d8ea"                        # tints: "some ladders"
GREY, INK, MUTED, FAINT = "#dedcd8", "#1f1e1c", "#6b6a66", "#b9b8b4"
SURF = "#ffffff"

def cell(n, a):
    """(fill, label, label colour, hatch) for rank n on a band whose lower edge is a."""
    parity = "I" if n % 2 else "F"
    if a >= 2:
        return (BLUE if parity == "I" else RED), parity, SURF, None
    if a >= ETA:
        if n == 3:
            return BLUE, "I", SURF, None
        if n == 4:
            return RED, "F", SURF, None
        if a >= BSTAR:
            return (BLUE_T if parity == "I" else RED_T), parity, MUTED, "////"
        return GREY, "", MUTED, None
    if n in (3, 4):
        return RED, "F", SURF, None
    return GREY, "", MUTED, None

BANDS = [(A_LO, ETA), (ETA, BSTAR), (BSTAR, 2.0), (2.0, A_HI)]

fig, ax = plt.subplots(figsize=(7.0, 4.6))
W, GAP = 1.0, 0.04                                           # column width, surface gap
for n in RANKS:
    for lo, hi in BANDS:
        fill, lab, lc, hatch = cell(n, lo)
        ax.add_patch(Rectangle((n - W / 2 + GAP, lo + 0.006), W - 2 * GAP, hi - lo - 0.012,
                               facecolor=fill, edgecolor=(FAINT if hatch else "none"),
                               hatch=hatch, lw=0.0, zorder=2))
        if lab:
            ax.text(n, (lo + hi) / 2, lab, ha="center", va="center", fontsize=10,
                    fontweight="bold", color=lc, zorder=4)

# thresholds: solid = where the table changes, dashed = named but changes nothing here.
# a^a = 2 is left out: b* supersedes it and it changes no cell.
lines = [(ETA, rf"$\eta = e^{{1/e}} = {ETA:.4f}$", "-"),
         (BSTAR, rf"$b^{{*}} = {BSTAR:.4f}$,  $a^{{a^{{a}}}} = 3$", "-"),
         (2.0, r"$a = 2$", "-"),
         (E, rf"$e = {E:.4f}$:  (N2) at rank 3", (0, (2, 3)))]
for a, lab, ls in lines:
    ax.axhline(a, color=(INK if ls == "-" else MUTED), lw=(1.0 if ls == "-" else 0.9),
               ls=ls, zorder=5)
    ax.text(9.62, a, lab, ha="left", va="center", fontsize=8.5,
            color=(INK if ls == "-" else MUTED))

# regime captions, left margin
caps = [((2.0 + A_HI) / 2, "every ladder\nalternates"),
        ((BSTAR + 2.0) / 2, "some ladders\nalternate"),
        ((ETA + BSTAR) / 2, "none alternates"),
        ((A_LO + ETA) / 2, "breaks at\nrank 3")]
for y, t in caps:
    ax.text(2.38, y, t, ha="right", va="center", fontsize=8, color=MUTED, linespacing=1.1)

ax.set_xlim(2.45, 9.55)
ax.set_ylim(A_LO, A_HI)
ax.set_xticks(list(RANKS))
ax.set_xlabel("rank $n$", fontsize=10, color=INK)
ax.set_yticks([])
ax.text(2.38, A_HI + 0.03, "base $a$", ha="right", va="bottom", fontsize=10, color=INK)
ax.tick_params(colors=MUTED, labelsize=9, length=0)
for s in ax.spines.values():
    s.set_visible(False)

# legend: type, and what the tint means
from matplotlib.patches import Patch
handles = [Patch(facecolor=BLUE, label="I: no real fixed point"),
           Patch(facecolor=RED, label="F: a real fixed point"),
           Patch(facecolor=RED_T, edgecolor=FAINT, hatch="////", label="type of the ladders that alternate"),
           Patch(facecolor=GREY, label="no continuous ladder alternates")]
ax.legend(handles=handles, loc="upper center", bbox_to_anchor=(0.5, -0.12), ncol=2,
          frameon=False, fontsize=8.5, handlelength=1.6, columnspacing=1.6)

fig.subplots_adjust(left=0.19, right=0.72, top=0.93, bottom=0.24)
os.makedirs(FIGDIR, exist_ok=True)
fig.savefig(os.path.join(FIGDIR, "checkerboard.pdf"))
fig.savefig(os.path.join(FIGDIR, "checkerboard.png"), dpi=200)
print(f"eta = {ETA:.10f}   a* = {ASTAR:.10f}   b* = {BSTAR:.10f}   e = {E:.10f}")
