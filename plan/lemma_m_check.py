#!/usr/bin/env python3
"""Lemma M (LEMMA-P-GATE §14), K = 3 class f = e^z + c2 e^{2z} + c3 e^{3z}, c3 = s c2^2/3, 0 < s <= 1 (2026-12-05).

Segment w_t = x* + t d, d = q - x* = -A + i theta (theta = Im q, A = x* - Re q), u_t = e^{w_t} = r_t e^{i t theta}.
P'(u) = 3 c3 (u + rho1)(u + rho2), rho_i > 0. h(t) = arg f'(w_t) = t theta + sum_i arg(u_t + rho_i).
  (I)  h'(t) = sum_i Im( d (1/2 + m_i) ),  m_i = u/(u + rho_i),  1/2 + m_i = (3/2)(u + rho_i/3)/(u + rho_i).
  (II) Im(d (1/2 + m_i)) > 0  <=>  alpha_i(t) < beta,  alpha_i = angle at u_t subtended by [-rho_i, -rho_i/3],  beta = pi - arg d.
  (III) For Re u >= 0: sin alpha_i <= S(r/rho_i), S(x) = (2/3) x / sqrt((x^2 + 1/9)(x^2 + 1)) <= 1/2, so alpha_i <= pi/6.
Checks over a grid of (c2, s), with x* = Re q if Re q > 0 (vertical segment, A = 0) and x* = X0 (small) otherwise:
  H1   theta < pi/2 (so u_t stays in the open first quadrant);
  M2   beta >= pi/6, i.e. A <= sqrt(3) theta  (then Lemma M by (II)+(III) with no further information);
  M3   max over r in [min, max of r_t] of S(r/rho_i) < sin beta for i = 1, 2   (Lemma M from (Re q, theta, rho_i) only);
  M3w  the same with the best pointwise weights (w, 1-w) in place of (1/2, 1/2): segment [-rho, -rho w/(1+w)];
  M3phi  M3w with the factor sin(t theta) kept (the sine bound evaluated along the spiral itself);
  exact min_t h'(t) / theta (direct).
RESULT (2026-12-05; s in {1e-3, 1e-2, .05, .25, .5, .75, 1}, c2 in logspace(-3, 8, 23): 161 maps; x* = Re q if Re q > 0, else 1e-6):
  identity (I) agrees with a finite difference of h to <= 3e-8 (grid-limited);
  H1 in all 161 (theta in [0.998, 1.372]); vertical case (Re q > 0) 42; M2 72; M3 142; M3w 152; M3phi 155;
  exact h' > 0 in all 161, min h'/theta = 0.755 (s = 1e-3, c2 = 1e6).
  Not certified by any closed-form bound (exact h' still > 0): s = 1e-3, c2 in [1e5, 1e7] (5 maps) and s = 1e-2, c2 = 1e4.
"""
import numpy as np
import mpmath as mp

mp.mp.dps = 30
X0 = 1e-6


def q_path(s, cs):
    """q continued in c2 from L (c2 -> 0), returned at the requested c2 values."""
    out = {}
    q = mp.findroot(lambda z: mp.exp(z) - z, mp.mpc(0.3, 1.3))
    grid = np.unique(np.concatenate([np.logspace(-6, np.log10(max(cs)), 600), cs]))
    for c in grid:
        c2, c3 = mp.mpf(c), mp.mpf(s) * mp.mpf(c) ** 2 / 3
        q = mp.findroot(lambda z: mp.exp(z) + c2 * mp.exp(2 * z) + c3 * mp.exp(3 * z) - z, q)
        if np.any(np.isclose(c, cs, rtol=1e-12)):
            out[float(c)] = complex(q)
    return out


def S(x, lam=1 / 3):
    """sup over Re u >= 0, |u| = x rho, of sin(angle subtended by [-rho, -lam rho]) (bound with sin(arg u) <= 1)."""
    return (1 - lam) * x / np.sqrt((x * x + lam * lam) * (x * x + 1))


def analyse(c, s, q):
    c3 = s * c * c / 3
    disc = np.sqrt(1 - s)
    rho = np.array([(1 + disc) / (s * c), (1 - disc) / (s * c)])   # roots of 1 + 2 c u + s c^2 u^2 are -rho_i
    th = q.imag
    xs = q.real if q.real > 0 else X0
    A = xs - q.real
    d = complex(-A, th)
    beta = np.pi - np.angle(d)
    t = np.linspace(0, 1, 20001)
    w = xs + t * d
    u = np.exp(w)
    r = np.abs(u)
    # exact derivative
    m = u[:, None] / (u[:, None] + rho[None, :])
    hp = th + np.sum((d * m).imag, axis=1)
    # check (I) against a finite difference of h
    h = t * th + np.sum(np.unwrap(np.angle(u[:, None] + rho[None, :]), axis=0), axis=1)
    fd = np.gradient(h, t)
    id_err = np.max(np.abs(fd[5:-5] - hp[5:-5]))
    # M2, M3
    M2 = beta >= np.pi / 6
    rr = np.exp(np.linspace(np.log(r.min()), np.log(r.max()), 4001))
    Smax = max(np.max(S(rr / rh)) for rh in rho)
    M3 = (beta >= np.pi / 2) or Smax < np.sin(beta)
    # M3w: at each r, best weight w in (0,1): need S(r/rho1, lam(w1)) < sin beta and S(r/rho2, lam(w2)) < sin beta, w1 + w2 = 1
    ws = np.linspace(0.001, 0.999, 999)
    lam1, lam2 = ws / (1 + ws), (1 - ws) / (2 - ws)
    worst = 0.0
    for rv in rr[::8]:
        v = np.maximum(S(rv / rho[0], lam1), S(rv / rho[1], lam2))
        worst = max(worst, v.min())
    M3w = (beta >= np.pi / 2) or worst < np.sin(beta)
    # M3phi: the exact sine bound along the spiral, sin alpha <= (1-lam) x sin(t theta)/sqrt((x^2+lam^2)(x^2+1)), best weights per t
    worst_phi = 0.0
    for k in range(0, len(t), 10):
        sp = np.sin(t[k] * th)
        v = np.maximum(S(r[k] / rho[0], lam1) * sp, S(r[k] / rho[1], lam2) * sp)
        worst_phi = max(worst_phi, v.min())
    M3phi = (beta >= np.pi / 2) or worst_phi < np.sin(beta)
    return dict(q=q, theta=th, xs=xs, A=A, beta=beta, H1=th < np.pi / 2, M2=M2, M3=M3, M3w=M3w, M3phi=M3phi, Sphi=worst_phi,
                Smax=Smax, Sw=worst, sinb=np.sin(beta), hmin=hp.min() / th, id_err=id_err,
                rr=(r.min() / rho.max(), r.max() / rho.min()))


def main():
    S_list = [1e-3, 1e-2, 0.05, 0.25, 0.5, 0.75, 1.0]
    C = np.logspace(-3, 8, 23)
    tally = dict(n=0, H1=0, vert=0, M2=0, M3=0, M3w=0, M3phi=0, exact=0)
    fails = []
    print(f'{"s":>6} {"c2":>8} {"Re q":>9} {"theta":>7} {"beta":>6} {"Smax":>6} {"Sw":>6} {"sinb":>6} | H1 M2 M3 M3w M3phi | min h\'/theta  id-err')
    for s in S_list:
        qs = q_path(s, C)
        for c in C:
            R = analyse(c, s, qs[float(c)])
            tally['n'] += 1
            tally['H1'] += R['H1']
            tally['vert'] += R['q'].real > 0
            tally['M2'] += R['M2']
            tally['M3'] += R['M3']
            tally['M3w'] += R['M3w']
            tally['M3phi'] += R['M3phi']
            tally['exact'] += R['hmin'] > 0
            if not (R['M3'] or R['M3w'] or R['M3phi']) or R['hmin'] <= 0:
                fails.append((s, c, R['q'], R['hmin'], R['Sphi'], R['sinb']))
            print(f'{s:6.3g} {c:8.2e} {R["q"].real:9.4f} {R["theta"]:7.4f} {R["beta"]:6.3f} {R["Smax"]:6.3f} {R["Sw"]:6.3f} '
                  f'{R["sinb"]:6.3f} | {int(R["H1"])}  {int(R["M2"])}  {int(R["M3"])}  {int(R["M3w"])}  {int(R["M3phi"])} | {R["hmin"]:.4f}  {R["id_err"]:.1e}',
                  flush=True)
    print('tally:', tally)
    print('cases where neither M3 nor M3w certifies, or exact h\' <= 0:', fails if fails else 'none')


if __name__ == '__main__':
    main()
