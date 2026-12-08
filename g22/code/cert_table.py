#!/usr/bin/env python3
"""cert_table.py -- CERTIFIED enclosures of G(x) = H_x(2,2) and G'(x) at the 19 ranks of the table in g22.tex.  2026-12-09.
Run:  ~/book/numerics/.venv/bin/python code/cert_table.py      (python-flint/Arb; about 3 min, mostly the CE enclosure)
Output: code/cert_table.out (enclosures) and certtable.tex (the table; every printed digit within one unit of the last place).

Evaluator: that of papers/h15/code/cert_inflection.py (point jets of tet, tet' at real balls).
Method.  u = sigma + 1 - x, mu = slog(2 tet u) - u, G = tet(sigma + mu), G' = -tet'(sigma + mu) mu'(u).
  u <= 3/2 : squared form.  p = u + 1, w solves tet(w) = tet(p)^2, mu = w - p, mu' = 2 tet(p) tet'(p)/tet'(w) - 1.
  u >  3/2 : k = ceil(u - 3/2), v = u - k;  log^k(2 tet u) = tet(v) + eps_k with eps_1 = log 2,
             eps_{j+1} = log(1 + eps_j / tet(u - j));  delta solves tet(v + delta) = tet(v) + eps_k, mu = delta,
             mu' = (tet'(v) + eps_k') / tet'(v + delta) - 1, eps' by differentiating the recursion.
  Every root w of tet(w) = Y: float guess, a bracket [g - r, g + r] certified by tet(g - r) < Y < tet(g + r), then one interval
  Newton step w in g - (tet(g) - Y) / tet'([g - r, g + r]).   sigma = slog 2 the same way.
Conditional, as every CE consequence is, on the CE lemma (C0-SPEC 15, 18: machine-read) and the H = 2 transfer (19.4: unread).
"""
import os, sys, time, math
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE); PAPERS = os.path.dirname(ROOT)
sys.path.insert(0, os.path.join(PAPERS, "h15", "code"))
import h15_numerics as HN
import cert_inflection as CI
from flint import arb
OUT = []
E = None
XS = [-2.0, -1.5, -1.0, -0.5, 0.0, 0.25, 0.5, 0.75, 1.0, 1.25, 1.5, 1.75, 2.0, 2.25, 2.5, 2.75, 3.0, 3.25, 3.5]


def say(s):
    print(s, flush=True); OUT.append(s)


def lof(x): return math.nextafter(math.nextafter(float(x.lower()), -math.inf), -math.inf)
def hif(x): return math.nextafter(math.nextafter(float(x.upper()), math.inf), math.inf)


def J(a, b):
    """tet^(j), j <= 3, on [a, b] (floats), split at half-integers (as in cert_inflections.py)."""
    if a == b:
        return CI.jet(arb(a), arb(0), E)
    edges = [a]; k = math.floor(a - 0.5) + 1
    while k + 0.5 < b:
        if k + 0.5 > a:
            edges.append(k + 0.5)
        k += 1
    edges.append(b)
    res = None
    for l, r in zip(edges[:-1], edges[1:]):
        jt = CI.jet((arb(l) + arb(r)) / 2, (arb(r) - arb(l)) / 2, E)
        res = jt if res is None else [x.union(y) for x, y in zip(res, jt)]
    return res


def Jb(x):
    """jets on a ball x."""
    return J(lof(x), hif(x))


def solve(Y):
    """the root w of tet(w) = Y (Y an arb ball, Y > -oo), certified."""
    g = HN.slog(float(Y.mid())); r = 1e-9
    while not (J(g - r, g - r)[0].upper() < Y.lower() and J(g + r, g + r)[0].lower() > Y.upper()):
        r *= 4
        assert r < 1e-2, "bracket failed"
    box = arb(g - r).union(arb(g + r))
    T1 = J(g - r, g + r)[1]
    assert T1 > 0
    w = arb(g) - (J(g, g)[0] - Y) / T1
    return w.intersection(box) if hasattr(w, "intersection") else w


def point(x, SIG):
    u = SIG + 1 - arb(x)
    um = float(u.mid())
    if um <= 1.5:
        p = u + 1
        T, T1 = Jb(p)[:2]
        w = solve(T * T)
        W1 = Jb(w)[1]
        mu = w - p
        mup = 2 * T * T1 / W1 - 1
    else:
        k = math.ceil(um - 1.5); v = u - k
        eps, deps = arb(2).log(), arb(0)
        for j in range(1, k):
            t, t1 = Jb(u - j)[:2]
            assert t > 0
            eps, deps = (1 + eps / t).log(), (deps * t - eps * t1) / (t * (t + eps))
        tv, tv1 = Jb(v)[:2]
        w = solve(tv + eps)
        mu = w - v
        mup = (tv1 + deps) / Jb(w)[1] - 1
    z = SIG + mu
    Z0, Z1 = Jb(z)[:2]
    return Z0, -Z1 * mup


def digits(b, d):
    """round the ball b to d decimals; certify |b - printed| < 10^-d (one unit of the last place); else fewer decimals."""
    while d > 0:
        s = f"{float(b.mid()):.{d}f}"
        if (b - arb(s)).abs_upper() < arb(10) ** (-d):
            return s, d
        d -= 1
    raise AssertionError("no digits")


def main():
    global E
    t0 = time.time()
    E, lb = CI.KT.enclosure()
    say(f"(0) CE: sup|tet - u0| <= E = {E.str(3, radius=False)} on R''; {time.time()-t0:.0f} s")
    SIG = solve(arb(2))
    say(f"     sigma = slog 2 = {SIG.str(15)}")
    rows = []
    for x in XS:
        g, gp = point(x, SIG)
        sg, dg = digits(g, 8); sp, dp = digits(gp, 6)
        if not sp.startswith("-"):
            sp = "+" + sp
        rows.append((x, sg, sp))
        say(f"x = {x:5.2f}   G  = {g.str(14)}   (printed {sg})\n           G' = {gp.str(12)}   (printed {sp})")
    # closed-form checks (certified balls must contain the exact values)
    ln2 = arb(2).log()
    chk = {1.0: arb(4), 2.0: arb(4), 0.0: 2 + ln2, 3.0: (ln2 ** 2).exp(), -1.0: (arb(2).exp() + ln2).log()}
    for x, exact in chk.items():
        g, _ = point(x, SIG)
        assert (g - exact).contains(0), f"closed form not contained at x = {x}"
    say("     the balls at x = -1, 0, 1, 2, 3 contain the closed forms of Proposition 3.1")
    L = ["\\begin{tabular}{@{}rrr@{\\qquad}rrr@{}}", "\\toprule",
         "$x$ & $G(x)$ & $G'(x)$ & $x$ & $G(x)$ & $G'(x)$ \\\\ \\midrule"]
    h = (len(rows) + 1) // 2
    for i in range(h):
        l = rows[i]; r = rows[i + h] if i + h < len(rows) else None
        s = f"${l[0]:g}$ & {l[1]} & ${l[2]}$" + (f" & ${r[0]:g}$ & {r[1]} & ${r[2]}$" if r else " & & &")
        L.append(s + " \\\\")
    L += ["\\bottomrule", "\\end{tabular}"]
    open(os.path.join(ROOT, "certtable.tex"), "w").write(
        "% generated by code/cert_table.py -- do not edit\n\\newcommand{\\gcerttable}{" + "\n".join(L) + "}\n")
    say(f"CERTIFIED: all {len(XS)} rows; every printed digit within one unit of the last place.  {time.time()-t0:.0f} s")
    open(os.path.join(HERE, "cert_table.out"), "w").write("\n".join(OUT) + "\n")


if __name__ == "__main__":
    main()
