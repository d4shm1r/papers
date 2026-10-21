r"""
kneser_value_at_zero.py -- kappa(0) DERIVED, not quoted.  2026-08-31.

WHAT THIS CLOSES.  `PROPOSALS.md` (S-F.6) and `table.md` both carry Kneser's
`kappa(0) = 0.498563` as a LITERATURE value, with the standing instruction "they need
Kneser numerically (Kouznetsov's Riemann-mapping algorithm), **not done, do not fake it**".
This file computes it from scratch.  Result, at double precision:

        kappa(0) = tet(-1/2) = 0.4985632879...        (see main() for the digit table)
        a        = log kappa(0) = -0.6960247...       (the zero of the half-iterate)

and, as an independent check against a value NOT used in the construction,

        tet(1/2) = 1.6463542337...                    (reproduces the tabulated 1.646354)

WHY NOT THE RIEMANN-MAPPING ROUTE.  Kneser's own construction, and every attempt in this
repo (`kneser_two_chart.py`, `kneser_seam_index.py`, `kneser_seam_closed_form.py`), goes
through the 1-periodic correction `theta` with `Theta = alpha o alpha_K^{-1}`, `alpha =
log chi / L`.  That `theta` is 1-periodic and holomorphic on the upper half plane, so it
has a Fourier series -- but it BLOWS UP at every integer, because `Theta(0) = alpha(1)` and
`z = 1` is exactly the triple-logarithmic puncture of `alpha` (`kneser_covers_trace.py`).
Slow Fourier decay is therefore intrinsic, not an artefact of the fit: the "term growth"
those three scripts measured is this singularity.  The route below never forms `chi`,
`alpha` or `theta` at all, so the puncture never appears.

THE SCHEME (Cauchy-integral / Kouznetsov / Paulsen-Cowgill, base e).  Kneser's `F = tet`
is holomorphic on `C \ (-inf,-2]`, satisfies `F(z+1) = exp F(z)`, is real on `R`, and
`F(z) -> L` as `Im z -> +inf` with `e^L = L`.  Those four facts determine it up to the
shift `z -> z+s`, which the normalisation `F(0) = 1` removes.  So:

  * UNKNOWN: `h_j = F(i y_j)` on the interior line `x = 0`, at Gauss-Legendre panel nodes
    `y_j > 0`.  Conjugate symmetry `F(zbar) = conj F(z)` supplies `y < 0` for free, and
    makes reality on `R` structural rather than something to be imposed.
  * CONTOUR: the boundary of `R = [-1,1] x [-M,M]`, counterclockwise.  Its data is built
    from `h` by the functional equation -- `F(z-1) = Log F(z)` on the left edge,
    `F(z+1) = exp F(z)` on the right -- and, for `|y| > Y0` and on the top/bottom edges,
    by the fixed-point asymptotic `F(z) = L + c e^{Lz}` (conjugated below the axis), with
    `c` read off the topmost node.  One term suffices: the next correction in
    `F = chi^{-1}(e^{Lz} * (p0 + p1 e^{2 pi i z} + ...))` is `O(e^{2Lz})`, i.e. `~1e-16` at
    `Y0 = 14` and `~1e-28` at `M = 26`.
  * `Phi` := the Cauchy integral of that data.

  RESIDUAL, two blocks, both evaluated at INTERIOR points at distance >= 1/2 from the
  contour -- so there is no principal value anywhere in this file:

        (a)  Phi(i y_j)   -   h_j                         data/interior consistency
        (b)  Phi(1/2+i y_j) - exp( Phi(-1/2+i y_j) )       the FE, off the data lines

  BLOCK (a) ALONE IS NOT ENOUGH, and this is the trap the file exists to record.  The
  Cauchy integral of ARBITRARY data is holomorphic inside `R` whether or not the data are
  its own boundary values, so `Phi|_{x=0} = h` is a genuine but weak `N`-equation
  condition with spurious roots.  A first run converged quadratically to `|R| = 3e-15` on
  block (a) alone and returned `kappa(0) = 0.4560` -- a clean Newton convergence to a
  function that was not real on `R`, did not satisfy the FE off-axis, and did not tend to
  `L`.  Block (b) is what pins the true solution.  LESSON: a residual driven to machine
  zero certifies the equations you wrote, not the ones you meant; validate against facts
  the equations never saw.

  Gauss-Newton with the exact Wirtinger Jacobian `dPhi = W dh + V conj(dh)`.  The shift
  `z -> z+s` leaves a one-real-parameter null direction in the linearisation; `lstsq`
  resolves it as the minimum-norm step, and the normalisation is applied afterwards by
  Newton-solving `F(s0) = 1` and reporting `F(s0 - 1/2)`.

VALIDATION (all in main()): the functional equation off-axis at points whose translate
stays inside `R`; `|F(s0+20i) - L|`; `exp F(s0-1/2) = F(s0+1/2)`; and stability of the
digits under refinement of `Y0`, `M`, the panel width and the Gauss order.
"""
import numpy as np


def fixed_point():
    """The repelling fixed point of exp: e^L = L, so also log L = L."""
    z = 0.3 + 1.3j
    for _ in range(200):
        z -= (np.exp(z) - z) / (np.exp(z) - 1.0)
    return z


L = fixed_point()


def panel_nodes(edges, n):
    gx, gw = np.polynomial.legendre.leggauss(n)
    ys, ws = [], []
    for a, b in zip(edges[:-1], edges[1:]):
        m, r = 0.5 * (a + b), 0.5 * (b - a)
        ys.append(m + r * gx)
        ws.append(r * gw)
    return np.concatenate(ys), np.concatenate(ws)


class Scheme:
    """Contour, nodes and the (h -> boundary data -> Cauchy integral) map."""

    def __init__(self, Y0=14.0, M=26.0, hfine=0.25, n=16):
        self.Y0, self.M = Y0, M
        inner = np.unique(np.concatenate([np.arange(0, 4, hfine),
                                          np.arange(4, 8, 2 * hfine),
                                          np.arange(8, Y0, 4 * hfine), [Y0]]))
        outer = np.unique(np.concatenate([np.arange(Y0, M, 1.0), [M]]))
        self.y, self.w = panel_nodes(inner, n)        # unknown-carrying nodes, y > 0
        self.yo, self.wo = panel_nodes(outer, n)      # asymptotic tails
        self.xt, self.wt = panel_nodes(np.linspace(-1, 1, 5), n)   # top/bottom edges
        self.N = len(self.y)
        self.mats = {x: self._mats(x + 1j * self.y) for x in (0.0, 0.5, -0.5)}

    def _mats(self, Z):
        """Kernel blocks at evaluation points Z.  NOTE the orientation rule: conjugating
        the contour REVERSES it, so a lower-half weight is -conj(w), not conj(w)."""
        Z = np.asarray(Z, dtype=complex)[:, None]
        k, y, w = 1.0 / (2j * np.pi), self.y[None, :], self.w[None, :]
        A_Lp = k * (-1j * w) / (-1 + 1j * y - Z)      # left edge, traversed downward
        A_Lm = k * (-1j * w) / (-1 - 1j * y - Z)
        A_Rp = k * (1j * w) / (1 + 1j * y - Z)        # right edge, traversed upward
        A_Rm = k * (1j * w) / (1 - 1j * y - Z)
        tu = np.concatenate([-1 + 1j * self.yo, 1 + 1j * self.yo, self.xt + 1j * self.M])
        wu = np.concatenate([-1j * self.wo, 1j * self.wo, -self.wt])
        tl, wl = np.conj(tu), -np.conj(wu)
        Ku = k * wu[None, :] / (tu[None, :] - Z)
        Kl = k * wl[None, :] / (tl[None, :] - Z)
        return (A_Lp, A_Lm, A_Rp, A_Rm,
                Ku.sum(1) * L + Kl.sum(1) * np.conj(L),
                Ku @ np.exp(L * tu), Kl @ np.exp(np.conj(L) * tl))

    def phi(self, h, mats):
        A_Lp, A_Lm, A_Rp, A_Rm, P0, P1, P2 = mats
        u, v = np.log(h), np.exp(h)
        c = (h[-1] - L) * np.exp(-1j * L * self.y[-1])
        return (A_Lp @ u + A_Lm @ np.conj(u) + A_Rp @ v + A_Rm @ np.conj(v)
                + P0 + P1 * c + P2 * np.conj(c))

    def dphi(self, h, mats):
        """dPhi = W dh + V conj(dh)."""
        A_Lp, A_Lm, A_Rp, A_Rm, P0, P1, P2 = mats
        du, dv = 1.0 / h, np.exp(h)
        dc = np.zeros(self.N, dtype=complex)
        dc[-1] = np.exp(-1j * L * self.y[-1])
        W = A_Lp * du[None, :] + A_Rp * dv[None, :] + np.outer(P1, dc)
        V = (A_Lm * np.conj(du)[None, :] + A_Rm * np.conj(dv)[None, :]
             + np.outer(P2, np.conj(dc)))
        return W, V

    def eval_at(self, h, Z):
        """F at arbitrary points strictly inside R."""
        return self.phi(h, self._mats(np.atleast_1d(np.asarray(Z, dtype=complex))))

    def residual(self, h):
        p0 = self.phi(h, self.mats[0.0])
        pL, pR = self.phi(h, self.mats[-0.5]), self.phi(h, self.mats[0.5])
        return np.concatenate([p0 - h, pR - np.exp(pL)]), pL

    def jac(self, h):
        _, pL = self.residual(h)
        W0, V0 = self.dphi(h, self.mats[0.0])
        WL, VL = self.dphi(h, self.mats[-0.5])
        WR, VR = self.dphi(h, self.mats[0.5])
        e = np.exp(pL)[:, None]
        W = np.vstack([W0 - np.eye(self.N), WR - e * WL])
        V = np.vstack([V0, VR - e * VL])
        m, n = W.shape
        J = np.empty((2 * m, 2 * n))
        J[0::2, 0::2] = (W + V).real
        J[0::2, 1::2] = -(W - V).imag
        J[1::2, 0::2] = (W + V).imag
        J[1::2, 1::2] = (W - V).real
        return J


def solve(Y0=14.0, M=26.0, hfine=0.25, n=16, verbose=False, tol=1e-13, maxit=25):
    S = Scheme(Y0, M, hfine, n)
    h = L + (1 - L) * np.exp(1j * L * S.y)            # asymptotically exact initial guess
    prev = np.inf
    for it in range(maxit):
        R, _ = S.residual(h)
        nr = np.abs(R).max()
        if verbose:
            print(f"    it {it:2d}  |R|inf = {nr:.3e}")
        if nr < tol or nr > 0.9 * prev:               # stop at the truncation floor
            break
        prev = nr
        b = np.empty(2 * len(R))
        b[0::2], b[1::2] = R.real, R.imag
        d, *_ = np.linalg.lstsq(S.jac(h), -b, rcond=1e-11)
        step = d[0::2] + 1j * d[1::2]
        h = h + step * min(1.0, 1.0 / max(1.0, np.abs(step).max()))
    return S, h


def normalise(S, h):
    """Newton-solve F(s0) = 1; the reported values are F(s0 + t), i.e. tet(t)."""
    F = lambda Z: S.eval_at(h, Z)
    s = 0.0
    for _ in range(60):
        r = F(s)[0].real - 1.0
        if abs(r) < 1e-15:
            break
        d = (F(s + 1e-5)[0].real - F(s - 1e-5)[0].real) / 2e-5
        s -= r / d
    return s, F


def main():
    print(f"L = {L!r}   |e^L - L| = {abs(np.exp(L) - L):.2e}\n")

    S, h = solve(verbose=True)
    s, F = normalise(S, h)
    k0, t5 = F(s - 0.5)[0], F(s + 0.5)[0]

    print("\n--- validation (facts the equations never saw) ---")
    zz = np.array([-0.3 + 0.4j, -0.6 + 2.0j, -0.2 + 7.0j, -0.9 + 0.3j,
                   -0.7 - 3.0j, -0.5 - 0.9j])
    print(f"  max |e^F(z) - F(z+1)|, z inside R : {np.abs(np.exp(F(zz)) - F(zz + 1)).max():.2e}")
    print(f"  |exp F(s0-1/2) - F(s0+1/2)|       : {abs(np.exp(k0) - t5):.2e}")
    print(f"  |F(s0 + 20i) - L|                 : {abs(F(s + 20j)[0] - L):.2e}")
    print(f"  |Im F| on [s0-0.8, s0+0.8]        : "
          f"{np.abs(F(s + np.linspace(-0.8, 0.8, 25)).imag).max():.2e}  (structural)")

    print("\n--- refinement (Y0, M, panel width, Gauss order) ---")
    print("   N     kappa(0) = tet(-1/2)      tet(1/2)             params")
    runs = [dict(Y0=10., M=20.), dict(Y0=14., M=26.), dict(Y0=18., M=32.),
            dict(Y0=14., M=26., hfine=0.5), dict(Y0=14., M=26., hfine=0.125),
            dict(Y0=14., M=26., n=12), dict(Y0=14., M=26., n=20)]
    vals = []
    for kw in runs:
        Sr, hr = solve(**kw)
        sr, Fr = normalise(Sr, hr)
        a_, b_ = Fr(sr - 0.5)[0].real, Fr(sr + 0.5)[0].real
        vals.append(a_)
        print(f"  {Sr.N:4d}  {a_:.16f}  {b_:.16f}   {kw}")
    print(f"\n  spread, all runs            : {max(vals) - min(vals):.2e}"
          f"   (driven by the deliberately under-resolved hfine=0.5 run)")
    res = [v for v, kw in zip(vals, runs) if kw.get('hfine', 0.25) <= 0.25]
    print(f"  spread, resolved runs only  : {max(res) - min(res):.2e}")

    print("\n--- result ---")
    print(f"  kappa(0) = tet(-1/2) = {k0.real:.13f}")
    print(f"  a = log kappa(0)     = {np.log(k0.real):.13f}   (f_{{1/2}}(a) = 0)")
    print(f"  tet(1/2)             = {t5.real:.13f}   (independent check)")
    print(f"  literature kappa(0) = 0.498563  ->  |diff| = {abs(k0.real - 0.498563):.2e}")


if __name__ == "__main__":
    main()
