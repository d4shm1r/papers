#!/usr/bin/env python3
"""AS2 for the K = 3 class (LEMMA-P-GATE §16), 2026-12-06.  f = e^z + c2 e^{2z} + c3 e^{3z}, c3 = s c2^2/3, 0 < s <= 1.

Along g(Gamma): z_t = g(w_t), U_t = e^{z_t}, H(t) = Theta(z_t), Theta(z) = Im z + sum_i arg(e^z + rho_i) (single-valued on B0).
AS2 <=> H(t) < pi on (0, 1].  H'(t) = Im(M(U_t) z'_t), z' = d / f'(z), M(u) = 1 + sum_i u/(u + rho_i).
First-crossing lemma: if y = H(1) < pi and arg M(U_t) < beta at every t with H(t) = pi (sufficient: for all t), then H < pi.
Checks (per map, per x*):
  ident   H' from the formula vs a finite difference of H;
  H       max_t H(t) (AS2 iff < pi), y;
  argU    max_t arg U_t = max Im z_t  (< pi/2 means g(Gamma) avoids the bump, so arg M < pi/6 there);
  crit    max_t arg M(U_t) - beta  (< 0: the first-crossing criterion certifies AS2 given y < pi).
RESULT (2026-12-06; 7 values of s in [1e-3, 1], 19 of c2 in [1e-3, 1e6]: 133 maps, 513 (map, x*) pairs):
  AS2 (max H < pi) holds in all 513; y < pi in all; identity H' = Im(M z') to 3e-4 relative (grid-limited).
  Theorem M choice 'M' (72 maps): g(Gamma) stays in Im z < pi/2 in all 72, the first-crossing criterion certifies all 72.
  Vertical choice 'V' (42 maps, Re q > 0): certified in all 42 (and by hand, given y < pi).
  Every one of the 133 maps has some x* certified by the criterion (with x* = 0.05|q| where Re q < -sqrt3 theta).
  max H can exceed y (e.g. s = .75, c2 = 31.6: 2.809 vs 2.763): H is not monotone, but stays < pi.
x* choices: 'M' = the largest x* allowed by Theorem M, min(Re q + sqrt3 theta, ...) (only when Re q + sqrt3 theta > 0),
            'V' = Re q (vertical, when Re q > 0), and the fixed ratios x*/|q| in {0.05, 0.3, 1}.
"""
import sys
import numpy as np
sys.path.insert(0, '/home/dashmir/papers/plan')
from k3_arc_check import Fam, q_continued

SQ3 = np.sqrt(3.0)


def rhos(c, s):
    disc = np.sqrt(1 - s)
    return np.array([(1 + disc) / (s * c), (1 - disc) / (s * c)])


def along(fam, rho, q, xs, n=6001):
    d = q - xs
    beta = np.pi - np.angle(d)
    t = np.linspace(0, 1, n)
    W = xs + t * d
    Z = fam.g_path(W)
    U = np.exp(Z)
    H = Z.imag + np.sum(np.angle(U[:, None] + rho[None, :]), axis=1)
    M = 1 + np.sum(U[:, None] / (U[:, None] + rho[None, :]), axis=1)
    zdot = d / fam.fp(Z)
    Hp = (M * zdot).imag
    fd = np.gradient(H, t)
    ident = np.max(np.abs(fd[3:-3] - Hp[3:-3]) / (1 + np.abs(Hp[3:-3])))
    crit = np.max(np.angle(M[1:])) - beta
    return dict(Hmax=H.max(), y=H[-1], argU=Z.imag.max(), crit=crit, beta=beta, ident=ident)


def main():
    S_list = [1e-3, 1e-2, 0.05, 0.25, 0.5, 0.75, 1.0]
    C = np.logspace(-3, 6, 19)
    tally = dict(n=0, AS2=0, yok=0, thmM=0, thmM_bump=0, thmM_cert=0, vert=0, vert_cert=0, crit_any=0)
    bad = []
    worst_ident = 0
    print(f'{"s":>6} {"c2":>8} {"Re q":>8} {"theta":>6} {"y":>6} | {"x*":>4} {"maxH":>6} {"maxImz":>6} {"crit":>7}')
    for s in S_list:
        qs = q_continued(s, C)
        for c in C:
            fam, q, rho = Fam(c, s), qs[float(c)], rhos(c, s)
            th = q.imag
            choices = [(f'{r}', r * abs(q)) for r in (0.05, 0.3, 1.0)]
            if q.real > 0:
                choices.append(('V', q.real))
            if q.real + SQ3 * th > 0:
                choices.append(('M', (q.real + SQ3 * th) * (1 - 1e-9) if q.real <= 0 else q.real + SQ3 * th * 0.999))
            any_cert = False
            for lab, xs in choices:
                R = along(fam, rho, q, xs)
                worst_ident = max(worst_ident, R['ident'])
                tally['n'] += 1
                tally['AS2'] += R['Hmax'] < np.pi
                tally['yok'] += R['y'] < np.pi
                cert = R['y'] < np.pi and R['crit'] < 0
                any_cert |= cert
                if lab == 'M':
                    tally['thmM'] += 1
                    tally['thmM_bump'] += R['argU'] < np.pi / 2
                    tally['thmM_cert'] += cert
                if lab == 'V':
                    tally['vert'] += 1
                    tally['vert_cert'] += cert
                if R['Hmax'] >= np.pi:
                    bad.append((s, c, lab, R))
                if lab in ('M', 'V', '0.05'):
                    print(f'{s:6.3g} {c:8.2e} {q.real:8.4f} {th:6.4f} {R["y"]:6.3f} | {lab:>4} {R["Hmax"]:6.3f} {R["argU"]:6.3f} '
                          f'{R["crit"]:7.3f}', flush=True)
            tally['crit_any'] += any_cert
    print('tally:', tally, ' (crit_any counts maps, the rest count (map, x*) pairs)')
    print('max relative error of the H\' identity:', f'{worst_ident:.1e}')
    print('AS2 failures (max H >= pi):', bad if bad else 'none')


if __name__ == '__main__':
    main()
