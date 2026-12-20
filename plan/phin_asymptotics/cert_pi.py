#!/usr/bin/env python3
"""cert_pi.py -- CERTIFIED pi_0, pi_1, the branch integer m, tau and C of darboux.tex (2026-12-15).

Run:  ~/book/numerics/.venv/bin/python cert_pi.py     (about 10 min; writes cert_pi.out, cert_pi.json here)
Only input: the record's certified evaluator CE at H = 2 (plan/C0-SPEC.md sections 19-20), used through the record's own
modules in ~/book/numerics (imported unchanged):
    |tet - u0| <= E on R'' = [-0.58, 0.58] x [-2.3, 2.3]        (c0_kappa_taylor.enclosure, E = 2.98e-12)
    tet = F_t o (id + phi_c) for Im >= 2, |phi_c| <= RHO          (cap; c0_kappa_taylor.cap_err up to Im 4.1)
    chi(L + d) = sum b_k d^k, |b_k| <= BB / r0^k (r0 = 0.1)       (c0_arb_tail: Koenigs coefficients, Lean tail bound)

(A) Pi(xi) := chi(tet(z)) e^{-Lz}, xi = e^{2 pi i z}.  chi(v) = L^k chi(Log^k v) for v in the upper half-plane (Log maps
    H into H; the orbit tends to L).  Domain: cells show 0 < Im tet < pi on [-0.55, 0.55] x [Y_DOM, 4.06]; above Im 4 the
    cap gives tet in B(L, r0).  So Pi is holomorphic on |xi| <= exp(-2 pi Y_DOM), and it equals the Pi of darboux.tex (I2)
    near xi = 0.  Coefficients: trapezoid rule with M nodes on |xi| = r = exp(-2 pi Y), aliasing bounded by
    S_R = sup |Pi| on |xi| = R = exp(-2 pi Y_R) (cells).
(B) m (darboux.tex, eq. (m)): z1 = 1.15 e^{1.25 i} lies in int H cap upper half-plane, H = {|w| <= |L|, Re w >= Re L},
    and so does the segment [z1, L).  There Im A > 0 (Lean kneserChart_im_sign), so chi = e^{LA} Pi(q) on the convex set
    int H cap H+, and m is constant there.  Evaluate
        m = [L A(z1) + Log pi0 + Log(Pi(q1)/pi0) - Log(-L) - Log(1 - z1/L) - Log e(z1)] / (2 pi i),
    where:
    - A(z1) is branch-certified by the record's arc pass (c0_kappa_taylor.circle_pass logic) on |z| = 1.15;
    - Log e(z1) is the continuous branch, since Re e > 0 on the whole segment (cells);
    - Log(Pi(q)/pi0) is principal on [0, q1], since |Pi/pi0 - 1| < 1 there (coefficient bound from S_R).
(C) tau = exp(beta (Log(-L) - Log pi0)) (with m = 0) and C = 2 L e^{L/2} theta_1 tau / Gamma(-1 - beta), as balls.
"""
import os, sys, math, time, json
HERE = os.path.dirname(os.path.abspath(__file__))
NUM = os.path.expanduser("~/book/numerics")
os.chdir(NUM); sys.path.insert(0, NUM)
import numpy as np
from flint import acb, arb, ctx
import c0_kappa_taylor as K          # CE helpers: enclosure, T_ball, u0_ball, cap_err, krawczyk, stages, f_sigma, ...
import c0_arb_tail as TL             # L (Krawczyk ball), Koenigs coefficients B, R0, BCOEF_BOUND, RHO (Psi_L disc)
ctx.prec = 160

OUT = []
def say(s):
    print(s, flush=True); OUT.append(s)

L, B, R0, BB, KC = TL.L, TL.B, TL.R0, TL.BCOEF_BOUND, TL.KC
I = acb(0, 1); PI = arb.pi()
beta = 2 * PI * I / L

# ---------------------------------------------------------------------------------------------------------- chi
def chi_series(y, dmax=0.03):
    d = y - L
    ad = abs(d).upper()
    assert ad < dmax * 1.2, f"chi_series: |d| = {ad}"
    s, p = acb(0), acb(1)
    for k in range(1, KC + 1):
        p = p * d; s += B[k] * p
    x = ad / R0
    tail = (BB * x ** (KC + 1) / (1 - x)).upper()
    return s + acb(arb(0, tail), arb(0, tail))

def chi(v, kmax=200):
    y, k = v, 0
    while abs(y - L).upper() > 0.03:
        assert y.imag.lower() > 0, "Log orbit left the upper half-plane"
        y = y.log(); k += 1
        assert k < kmax
    return L ** k * chi_series(y), k

def ball(c, r):
    return acb(arb(c.real.mid(), arb(r)), arb(c.imag.mid(), arb(r)))

def chi_mv(T, kmax=200):
    """chi on the ball T in mean-value form: chi(mid T) (point evaluation) + |chi'|_T * rad(T).
    The Log orbit is followed on the ball (cut avoidance, same k for every point of T)."""
    v0 = acb(T.real.mid(), T.imag.mid())
    y, y0, k, dfac = T, v0, 0, acb(1)
    while abs(y - L).upper() > 0.03:
        assert y.imag.lower() > 0, "Log orbit left the upper half-plane"
        dfac = dfac / y; y = y.log(); y0 = y0.log(); k += 1
        assert k < kmax
    d = y - L; ad = abs(d).upper()
    sd, p = acb(B[1]), acb(1)                          # chi_series'(y) on the ball
    for j in range(2, KC + 1):
        p = p * d; sd += j * B[j] * p
    x = ad / R0
    tail = (BB / R0 * (KC + 1) * x ** KC / (1 - x) ** 2).upper()
    sd = sd + acb(arb(0, tail), arb(0, tail))
    dchi = abs(L ** k * sd * dfac).upper()
    c0 = L ** k * chi_series(y0)
    radT = max(T.real.rad(), T.imag.rad()) * arb("1.415")
    e = (dchi * radT).upper()
    return acb(arb(c0.real.mid(), c0.real.rad() + e), arb(c0.imag.mid(), c0.imag.rad() + e)), k

# ---------------------------------------------------------------------------------------------------------- (A)
def domain_check(E, y_lo, dx=0.025, dy=0.025):
    """0 < Im tet < pi on [-0.55, 0.55] x [y_lo, 4.06] (cells), and the cap bound above Im 4."""
    worst_lo, worst_hi, n = arb(10), arb(-10), 0
    xs = np.arange(-0.55 + dx, 0.55, 2 * dx)
    y = y_lo + dy
    while y - dy < 4.06:
        for x in xs:
            wc = acb(float(x), float(y)); rad = arb(dx * 1.42)
            if y + dy <= 2.25:
                T, _ = K.T_ball(wc, rad, E)
            else:
                assert y - dy >= 2.0 and y + dy <= 4.08
                U = K.u0_ball(wc, rad, 0)[0]; e = K.cap_err(wc, rad).upper()
                T = acb(arb(U.real.mid(), U.real.rad() + e), arb(U.imag.mid(), U.imag.rad() + e))
            assert T.imag.lower() > 0 and T.imag.upper() < PI, f"Im tet not in (0, pi) near {x:.3f}+{y:.3f}i"
            worst_lo = min(worst_lo, T.imag.lower(), key=lambda v: float(v.mid()))
            worst_hi = max(worst_hi, T.imag.upper(), key=lambda v: float(v.mid()))
            n += 1
        y += 2 * dy
    # above Im 4: |e^{Lz} p(xi)| < rho (Psi_L univalent disc), so tet = Psi_L(v) lies in B(L, r0), r0 = 0.1 < Im L
    a = json.load(open("c0_tail_p0_H2.json"))["a"]
    xi = (-2 * PI * 4).exp()
    psup = sum(abs(acb(*c)) * xi ** j for j, c in enumerate(a))
    inner = (L.real * arb("0.6") - L.imag * arb(4)).exp() * psup * arb("1.000001")
    assert inner < TL.RHO and R0 < L.imag
    return n, worst_lo, worst_hi, inner

def Pi_point(x, y, E):
    z = acb(x, y)
    T, _ = K.T_ball(z, 0, E)
    c, k = chi_mv(T)
    return c * (-L * z).exp(), k

def Pi_sup(E, y, ncell=400):
    """sup |Pi| on Im z = y, Re z in [-1/2, 1/2] (= the circle |xi| = e^{-2 pi y})."""
    h = 0.5 / ncell; S = arb(0)
    for j in range(ncell):
        x = -0.5 + (2 * j + 1) * h
        zc = acb(x, y); rad = arb(h * 1.42)
        T, _ = K.T_ball(zc, rad, E)
        c, _ = chi(T)
        val = c * (-L * ball(zc, h * 1.42)).exp()
        S = max(S, abs(val).upper(), key=lambda v: float(v.mid()))
    return S

def part_A(E, Y=0.6, YR=0.4, YDOM=0.37, M=64, N=3):
    t0 = time.time()
    n, lo, hi, inner = domain_check(E, YDOM)
    say(f"(A1) domain: {n} cells on [-0.55,0.55]x[{YDOM},4.06]: Im tet in [{lo.str(3, radius=False)}, "
        f"{hi.str(3, radius=False)}] (inside (0, pi)); above Im 4: |e^(Lz)p| <= {inner.str(3, radius=False)} < rho "
        f"= {TL.RHO.str(3, radius=False)}  ({time.time()-t0:.0f} s)")
    SR = Pi_sup(E, YR)
    r, R = (-2 * PI * arb(Y)).exp(), (-2 * PI * arb(YR)).exp()
    say(f"(A2) sup|Pi| on |xi| = R = e^(-2pi*{YR}) = {R.str(4, radius=False)}: S_R <= {SR.str(4, radius=False)}  "
        f"({time.time()-t0:.0f} s)")
    xs = [-0.5 + j / M for j in range(M)]
    vals, ks = [], []
    for x in xs:
        v, k = Pi_point(x, Y, E); vals.append(v); ks.append(k)
    say(f"(A3) {M} point values on |xi| = r = e^(-2pi*{Y}) = {r.str(4, radius=False)} (Log iterations {min(ks)}-{max(ks)}); "
        f"largest ball radius {max(float(max(v.real.rad(), v.imag.rad())) for v in vals):.2e}")
    xa = (r / R) ** M
    pis = []
    for nn in range(N):
        s = acb(0)
        for x, v in zip(xs, vals):
            s += v * (-2 * PI * I * nn * arb(x)).exp()
        c = s / M / r ** nn
        alias = (SR * R ** (-nn) * xa / (1 - xa)).upper()
        c = acb(arb(c.real.mid(), c.real.rad() + alias), arb(c.imag.mid(), c.imag.rad() + alias))
        pis.append(c)
        say(f"     pi_{nn} = {c.str(15)}   (aliasing <= {arb(alias).str(2, radius=False)})")
    return pis, SR, R

# ---------------------------------------------------------------------------------------------------------- (B)
def arc_root(r, E, theta_end, ncell):
    """The record's circle_pass logic on [0, theta_end]; returns (sigma ball, level k) at theta_end."""
    th = np.linspace(0, theta_end, ncell + 1)
    k, sig_f = 0, K.f_sigma(r, 0, 0.0)
    prev = None
    for c in range(ncell):
        ta, tb = th[c], th[c + 1]
        za, zb_ = r * np.exp(1j * ta), r * np.exp(1j * tb)
        sa = K.f_sigma(za, k, sig_f); sb = K.f_sigma(zb_, k, sa)
        new_k = k
        if sb.real < -0.46:
            new_k = k + 1; sa, sb = sa + 1, sb + 1
        elif sb.real > 0.54 and k > 0:
            new_k = k - 1; sa, sb = sa - 1, sb - 1
        sm = K.f_sigma(r * np.exp(1j * (ta + tb) / 2), new_k, (sa + sb) / 2)
        tgt = K.target_of(K.zball(r, ta, tb), new_k)
        spread = float(max(tgt.real.rad(), tgt.imag.rad())) * 1.415 / abs(K.FA.u0(sm, 1))
        Kb = None
        for mult in (1.0, 1.5, 2.5, 4.0):
            rad = mult * (1.6 * max(abs(sa - sm), abs(sb - sm)) + 1.3 * spread) + 1e-7
            Kb, Bx = K.krawczyk(tgt, sm, rad, E)
            if Kb is not None: break
        assert Kb is not None, f"Krawczyk failed on cell {c}"
        X = K.stages(Kb, new_k, E)
        if prev is None:
            assert new_k == 0
            c0 = float(K.f_sigma(r, 0, 0.0).real)
            Kb0, _ = K.krawczyk(acb(arb(r)), complex(c0, 0.0), 1e-9, E)
            assert Kb0 is not None and K.inside(Kb0, Bx), "base case"
        else:
            pK, pB, pk, pX = prev
            Kp, _ = K.krawczyk(K.target_of(K.zball(r, ta, ta), pk), complex(float(pK.real.mid()), float(pK.imag.mid())),
                               max(float(pK.real.rad()), float(pK.imag.rad())) * 1.2 + 1e-12, E)
            assert Kp is not None and K.inside(Kp + (new_k - pk), Bx), f"link failed at {ta:.4f}"
            for j in range(min(len(X), len(pX))):
                assert K.overlap(X[j], pX[j])
        prev = (Kb, Bx, new_k, X); k = new_k; sig_f = sb
    # endpoint: point Krawczyk inside the last cell's box
    zend = K.zball(r, theta_end, theta_end)
    sj = K.f_sigma(r * np.exp(1j * theta_end), k, sig_f)
    Kj, _ = K.krawczyk(K.target_of(zend, k), sj, 1e-9, E)
    assert Kj is not None and K.inside(Kj, prev[1])
    return Kj, k

def e_of(zb):
    """e(z) = chi(z)/(z - L) on a ball zb (series form near L)."""
    d = zb - L
    if abs(d).upper() < 0.03:
        ad = abs(d).upper(); s, p = acb(B[1]), acb(1)
        for k in range(2, KC + 1):
            p = p * d; s += B[k] * p
        x = ad / R0
        tail = (BB / R0 * x ** KC / (1 - x)).upper()
        return s + acb(arb(0, tail), arb(0, tail))
    c, _ = chi(zb)
    return c / d

def part_B(E, pi0, SR, R, r1=1.15, th1=1.25, ncell=500, nseg=400):
    t0 = time.time()
    z1 = arb(r1) * (I * arb(th1)).exp()
    assert abs(z1).upper() < abs(L).lower() and z1.real.lower() > L.real.upper() and z1.imag.lower() > 0
    sig, k = arc_root(r1, E, th1, ncell)
    A1 = sig - k
    say(f"(B1) z1 = {r1} e^({th1} i) in int H cap H+;  A(z1) = {A1.str(12)} (level {k}; branch certified over "
        f"{ncell} arc cells)  ({time.time()-t0:.0f} s)")
    q1 = (2 * PI * I * A1).exp()
    rq = abs(q1).upper() / R
    assert rq < 1
    bound = SR / abs(pi0).lower() * rq / (1 - rq)
    assert bound < 1
    say(f"(B2) |q1| <= {abs(q1).upper().str(3, radius=False)}; on [0, q1]: |Pi/pi0 - 1| <= {bound.str(3, radius=False)} < 1")
    # Re e > 0 along [z1, L)
    worst = arb(10)
    for j in range(nseg):
        s0, s1 = j / nseg, (j + 1) / nseg
        za, zb = z1 + arb(s0) * (L - z1), z1 + arb(s1) * (L - z1)
        zc = (za + zb) / 2; rad = abs(zb - za).upper() / 2 * arb("1.01")
        e = e_of(ball(zc, rad))
        assert e.real.lower() > 0, f"Re e not certified positive on segment cell {j}"
        worst = min(worst, e.real.lower(), key=lambda v: float(v.mid()))
    say(f"(B3) Re e > 0 on the segment [z1, L] ({nseg} cells; min Re e >= {worst.str(3, radius=False)})")
    c1, _ = chi(z1)
    e1 = c1 / (z1 - L)
    Piq1 = c1 * (-L * A1).exp()
    m = (L * A1 + pi0.log() + (Piq1 / pi0).log() - (-L).log() - (1 - z1 / L).log() - e1.log()) / (2 * PI * I)
    say(f"(B4) m = {m.str(10)}")
    assert abs(m).upper() < 0.5
    say("     |m| < 1/2, so m = 0: tau = (-L/pi0)^beta with principal logarithms.  "
        f"({time.time()-t0:.0f} s)")
    return m

# ---------------------------------------------------------------------------------------------------------- (C)
def part_C(pi0, pi1):
    th1 = pi1 / pi0
    tau = (beta * ((-L).log() - pi0.log())).exp()
    gam = 1 + beta
    C = 2 * L * (L / 2).exp() * th1 * tau / (-gam).gamma()
    k1 = gam * (gam + 1) / 2 - (gam + 1) * L * (gam / 2 - (L / 2).exp()) / (L - 1)
    say(f"(C)  theta_1 = {th1.str(12)}")
    say(f"     tau     = {tau.str(12)}")
    say(f"     C       = {C.str(12)}")
    say(f"     |C|     = {abs(C).str(12)},  arg C = {C.arg().str(12)}")
    say(f"     k_1     = {k1.str(15)}  (elementary)")
    return th1, tau, C, k1

def main():
    t0 = time.time()
    E, lb = K.enclosure()
    say(f"(0) CE enclosure: |tet - u0| <= E = {E.str(3, radius=False)} on R''  ({time.time()-t0:.0f} s)")
    pis, SR, R = part_A(E)
    m = part_B(E, pis[0], SR, R)
    th1, tau, C, k1 = part_C(pis[0], pis[1])
    json.dump({"E": E.str(5, radius=False), "pi": [[p.real.str(20), p.imag.str(20)] for p in pis],
               "m": m.str(5), "tau": [tau.real.str(20), tau.imag.str(20)], "C": [C.real.str(20), C.imag.str(20)],
               "k1": [k1.real.str(20), k1.imag.str(20)]}, open(os.path.join(HERE, "cert_pi.json"), "w"), indent=1)
    say(f"total {time.time()-t0:.0f} s")
    open(os.path.join(HERE, "cert_pi.out"), "w").write("\n".join(OUT) + "\n")

if __name__ == "__main__":
    main()
