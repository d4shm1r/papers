#!/usr/bin/env python3
"""cert_inflections.py -- CERTIFIED inputs for 'G has exactly two inflection points'.  2026-12-08.
Run:  ~/book/numerics/.venv/bin/python code/cert_inflections.py     (python-flint/Arb)
Output: code/cert_inflections.out.   Consumed by g22.tex, Lemma `lem:phi` and Lemma `lem:Q`.

Evaluator: exactly that of papers/h15/code/cert_inflection.py (CE at H = 2; Cauchy on discs of radius 0.08; functional
equation outside [-1/2, 1/2]); its jet() gives enclosures of tet, tet', tet'', tet''' on cells not crossing a half-integer.

(A) phi = tet''/tet'^2 is strictly decreasing on [r0, r0 + 1], r0 = 5/8:  tet'' > 0 and tet''' tet' - 2 tet''^2 < 0 there.
(B) Work in p = sigma + 2 - x in [-1, 2 + r0] (x in [sigma - r0, 3 + sigma]).  With q = tet p, w = slog(q^2), nu = w - p,
    z = sigma + nu:  G = tet z,  d^2G/dx^2 = d^2G/dp^2 = tet'(z) Q,  Q = lam(z) nu'^2 + nu'',  lam = tet''/tet'.
    Derivatives of w from tet(w) = tet(p)^2.  Every cell gets a tag: Q > 0, Q < 0, Q' < 0 or Q' > 0 (adaptive bisection).
    Then the zeros of Q are counted: a run of cells with Q' of one strict sign holds at most one zero, and exactly one iff the
    sign-definite cells on its two sides have opposite signs.
Conditional, as every CE consequence is, on the CE lemma (C0-SPEC 15, 18: machine-read) and the H = 2 transfer (19.4: unread).
"""
import os, sys, time, math
HERE = os.path.dirname(os.path.abspath(__file__))
PAPERS = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(PAPERS, "h15", "code"))
import h15_numerics as HN                         # double-precision slog, used only for guesses
import cert_inflection as CI                      # chdirs to ~/book/numerics, ctx.prec = 128
from flint import arb
OUT = []
E = None
R0 = 0.625


def say(s):
    print(s, flush=True); OUT.append(s)


def lof(x):
    return math.nextafter(math.nextafter(float(x.lower()), -math.inf), -math.inf)


def hif(x):
    return math.nextafter(math.nextafter(float(x.upper()), math.inf), math.inf)


def hull(a, b):
    return arb(a).union(arb(b))


def J(a, b):
    """enclosures of tet^(j), j = 0..3, on the real interval [a, b] (floats), split at the half-integers."""
    edges = [a]
    k = math.floor(a - 0.5) + 1
    while k + 0.5 < b:
        if k + 0.5 > a:
            edges.append(k + 0.5)
        k += 1
    edges.append(b)
    res = None
    for l, r in zip(edges[:-1], edges[1:]):
        sc = (arb(l) + arb(r)) / 2; h = (arb(r) - arb(l)) / 2
        jt = CI.jet(sc, h, E)
        res = jt if res is None else [x.union(y) for x, y in zip(res, jt)]
    if a == b:
        res = CI.jet(arb(a), arb(0), E)
    return res


def tet_pt(w):
    return CI.jet(arb(w), arb(0), E)[0]


def slog_lo(Y):
    """a float w with tet(w) <= every point of Y (Y > 0 assumed), certified."""
    y = float(Y.lower())
    if y <= 0:
        return -1.0                              # Y = q^2 >= 0 = tet(-1)
    w = HN.slog(y); d = 1e-10
    while not tet_pt(w - d).upper() <= Y.lower():
        d *= 10
        assert d < 1e-3
    return w - d


def slog_hi(Y):
    y = float(Y.upper()); w = HN.slog(y); d = 1e-10
    while not tet_pt(w + d).lower() >= Y.upper():
        d *= 10
        assert d < 1e-3
    return w + d


SIG = None


def cell(pa, pb):
    T, T1, T2, T3 = J(pa, pb)
    Y = T * T
    wlo, whi = slog_lo(Y), slog_hi(Y)
    W0, W1, W2, W3 = J(wlo, whi)
    assert W1 > 0
    a1 = 2 * T * T1 / W1
    a2 = (2 * T1 ** 2 + 2 * T * T2 - W2 * a1 ** 2) / W1
    a3 = (6 * T1 * T2 + 2 * T * T3 - W3 * a1 ** 3 - 3 * W2 * a1 * a2) / W1
    n1 = a1 - 1
    Z = SIG + hull(wlo, whi) - hull(pa, pb)
    Z0, Z1, Z2, Z3 = J(lof(Z), hif(Z))
    assert Z1 > 0 and Z2 > 0                     # tet'' > 0 at z: z lies right of the inflection point of tet
    lam = Z2 / Z1; lamp = Z3 / Z1 - lam ** 2
    Q = lam * n1 ** 2 + a2
    Qp = lamp * n1 ** 3 + 2 * lam * n1 * a2 + a3
    return Q, Qp


def main():
    global E, SIG
    t0 = time.time()
    E, lb = CI.KT.enclosure()
    say(f"(0) CE: sup|tet - u0| <= E = {E.str(3, radius=False)} on R''; {time.time()-t0:.0f} s")
    # sigma = slog 2
    s = HN.slog(2.0); d = 1e-10
    while not (tet_pt(s - d).upper() < 2 and tet_pt(s + d).lower() > 2):
        d *= 10
        assert d < 1e-4
    SIG = hull(s - d, s + d)
    say(f"     sigma = slog 2 in [{s-d:.13f}, {s+d:.13f}] (half-width {d:.0e})")
    # (A)
    n = 512; worst = None
    for i in range(n):
        a = R0 + i / n; b = R0 + (i + 1) / n
        T, T1, T2, T3 = J(a, b)
        assert T1 > 0 and T2 > 0, f"tet'' not > 0 at {a}"
        D = T3 * T1 - 2 * T2 ** 2
        assert D < 0, f"phi' not < 0 at [{a}, {b}]"
        worst = D.upper() if worst is None or D.upper() > worst else worst
    say(f"(A) on [{R0}, {R0+1}] in {n} cells: tet'' > 0 and tet''' tet' - 2 tet''^2 <= {float(arb(worst)):.4f} < 0;"
        f" so phi = tet''/tet'^2 strictly decreasing there.  {time.time()-t0:.0f} s")
    # (B)
    lo, hi, n0 = -1.0, 2.0 + R0, 432
    todo = [(lo + (hi - lo) * i / n0, lo + (hi - lo) * (i + 1) / n0, 0) for i in range(n0)]
    done = []; maxdepth = 0
    while todo:
        a, b, dep = todo.pop(0)
        Q, Qp = cell(a, b)
        if Q > 0: tag = "+"
        elif Q < 0: tag = "-"
        elif Qp < 0: tag = "d"
        elif Qp > 0: tag = "i"
        else:
            assert dep < 14, f"undecided at [{a}, {b}]"
            m = (a + b) / 2
            todo[:0] = [(a, m, dep + 1), (m, b, dep + 1)]
            continue
        maxdepth = max(maxdepth, dep)
        done.append((a, b, tag))
    done.sort()
    for (a1, b1, _), (a2, b2, _) in zip(done[:-1], done[1:]):
        assert b1 == a2, "cells do not tile"
    assert done[0][0] == lo and done[-1][1] == hi
    tags = "".join(t for _, _, t in done)
    assert tags[0] in "+-" and tags[-1] in "+-", "end cells must be sign-definite"
    # count zeros
    zeros = []; i = 0
    while i < len(done):
        if done[i][2] in "+-":
            i += 1; continue
        j = i
        while j < len(done) and done[j][2] in "di":
            j += 1
        run = set(t for _, _, t in done[i:j])
        assert len(run) == 1, f"monotone run with both directions at [{done[i][0]}, {done[j-1][1]}]"
        left, right = done[i - 1][2], done[j][2]
        if left != right:
            zeros.append((done[i][0], done[j - 1][1], run.pop(), left, right))
        i = j
    # sign-definite runs between: check no hidden zero (sign-definite cells have none) -- automatic
    say(f"(B) p in [{lo}, {hi}] tiled by {len(done)} cells (max bisection depth {maxdepth}); tags: "
        + " ".join(f"{t}x{len(list(g))}" for t, g in __import__('itertools').groupby(tags)))
    for a, b, t, l, r in zeros:
        say(f"     one zero of Q in p in [{a:.6f}, {b:.6f}]  (Q' {'<' if t == 'd' else '>'} 0 there; Q {l} on the left, {r} on the right)"
            f"  i.e. x in [{float(SIG.mid()) + 2 - b:.6f}, {float(SIG.mid()) + 2 - a:.6f}]")
    assert len(zeros) == 2, f"found {len(zeros)} zeros"
    say(f"CERTIFIED: Q has exactly two zeros on p in [{lo}, {hi}], both sign changes.  {time.time()-t0:.0f} s")
    open(os.path.join(HERE, "cert_inflections.out"), "w").write("\n".join(OUT) + "\n")


if __name__ == "__main__":
    main()
