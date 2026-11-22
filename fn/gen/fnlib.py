"""fnlib.py -- the numerical core of the F_n paper (~/papers/fn).

F_n(x) = sum_{k=0}^{n} x^k/k!   (F_0 = 1, F_1 = 1+x, F_2 = 1+x+x^2/2, ..., F_n -> exp).

Three ways to choose a half-iterate g_n (g_n o g_n = F_n), each normalised by the value h_n = g_n(0):
  * KNESER-TYPE  (end at the complex fixed point L_n near exp's L): Cauchy-integral solver for the
    superfunction S (S(z+1) = F_n(S(z)), S real on R, S -> L_n as Im z -> +inf), adapted from
    ~/papers/halfexp/code/kneser_value_at_zero.py (which reproduces Kneser's 0.4985632879 for exp);
  * REAL END     (n odd >= 3, end at the real repelling fixed point p_n): Koenigs/Schroeder function;
  * BOETTCHER    (end at infinity, superattracting of local degree n): alpha = log_n log phi.
"""
import math
import mpmath as mp
import numpy as np

KNESER_H = mp.mpf('0.4985632879403')          # tet(-1/2) for exp, Half-exp / halfexp/code


# ------------------------------------------------------------------ the maps
def F(n, x):
    """F_n(x) in mpmath (works for mpf and mpc)."""
    s = 0
    t = mp.mpf(1)
    for k in range(n + 1):
        s += t
        t = t * x / (k + 1)
    return s


def Fnp(n, z, m=None):
    """F_m(z) in numpy (complex), m defaults to n."""
    m = n if m is None else m
    z = np.asarray(z, dtype=complex)
    s = np.zeros_like(z)
    for k in range(m, -1, -1):
        s = s * z + 1.0 / math.factorial(k)
    return s


def bisect(f, lo, hi, it):
    flo = f(lo)
    for _ in range(it):
        mid = (lo + hi) / 2
        fm = f(mid)
        if (fm < 0) == (flo < 0):
            lo, flo = mid, fm
        else:
            hi = mid
    return (lo + hi) / 2


# ------------------------------------------------------------------ fixed points
def exp_fixed_points(K):
    """Fixed points L_k = -W_k(-1) of exp with Im > 0, k = 0..K-1 (L_0 = L)."""
    return [mp.conj(-mp.lambertw(-1, k)) if mp.im(-mp.lambertw(-1, k)) < 0 else -mp.lambertw(-1, k)
            for k in range(K)]


def fixed_points(n):
    co = [mp.mpf(1) / mp.factorial(k) for k in range(n + 1)]
    co[1] -= 1
    return mp.polyroots(co[::-1], maxsteps=3000, extraprec=max(400, 40 * n))


def upper_fixed_point(n):
    """The fixed point of F_n nearest exp's L (upper half-plane), by Newton from L (n >= 3) or exact (n = 2)."""
    if n == 2:
        return mp.mpc(0, mp.sqrt(2))
    L = exp_fixed_points(1)[0]
    z = L
    for _ in range(200):
        z = z - (F(n, z) - z) / (F(n - 1, z) - 1)
    return z


def real_end(n):
    """n odd >= 3: (p_n, d_n, lambda_n): F_{n-1}(d_n) = 1, d_n < 0; p_n < d_n the unique real fixed point."""
    lo = mp.mpf(-2 * n - 5)
    d = bisect(lambda x: F(n - 1, x) - 1, lo, mp.mpf('-1e-30'), mp.mp.prec + 20)
    p = bisect(lambda x: F(n, x) - x, lo, d, mp.mp.prec + 20)
    return p, d, F(n - 1, p)


# ------------------------------------------------------------------ real end: Koenigs
def half_real_end(n, t=mp.mpf(1) / 2):
    """Regular (Koenigs) iteration at p_n, n odd >= 3.  Returns (p, d, lam, F_n^t(0))."""
    p, d, lam = real_end(n)
    f2 = F(n - 2, p) / 2
    s2 = f2 / (lam - lam ** 2)                     # sigma(p+u) = u + s2 u^2 + O(u^3)
    tol = mp.mpf(10) ** (-(mp.mp.dps // 3))

    def finv(y):
        # F_n is an increasing bijection of R (n odd); Newton with a bracket
        lo, hi = min(y, p) - 1, max(y, p) + 1
        while F(n, lo) > y:
            lo = 2 * lo - 1
        while F(n, hi) < y:
            hi = 2 * hi + 1
        x = (lo + hi) / 2
        for _ in range(200):
            fx = F(n, x) - y
            if fx > 0:
                hi = x
            else:
                lo = x
            dx = F(n - 1, x)
            xn = x - fx / dx
            if not (lo < xn < hi):
                xn = (lo + hi) / 2
            if abs(xn - x) < mp.mpf(10) ** (-mp.mp.dps + 5):
                return xn
            x = xn
        return x

    def alpha(x):
        z, k = x, 0
        while abs(z - p) > tol:
            z = finv(z)
            k += 1
        u = z - p
        return mp.log(lam ** k * (u + s2 * u * u)) / mp.log(lam)

    a0, a1 = alpha(mp.mpf(0)), alpha(mp.mpf(1))
    assert abs(a1 - a0 - 1) < mp.mpf(10) ** -12, (n, a1 - a0)
    target = a0 + t
    lo, hi = mp.mpf(0), mp.mpf(1)
    for _ in range(60):
        mid = (lo + hi) / 2
        if alpha(mid) < target:
            lo = mid
        else:
            hi = mid
    return p, d, lam, (lo + hi) / 2


# ------------------------------------------------------------------ end at infinity: Boettcher
def alpha_boettcher(n, x):
    """alpha(x) = lim_k log_n log(a F^k(x)) - k,  a = (1/n!)^(1/(n-1)) (monic conjugate)."""
    a = (1 / mp.factorial(n)) ** (mp.mpf(1) / (n - 1))
    y, k = x, 0
    while not (y > 0 and mp.log10(y) > 200 and mp.log(a * y) > 1):
        y = F(n, y)
        k += 1
        assert k < 100
    v1 = mp.log(mp.log(a * y)) / mp.log(n) - k
    y = F(n, y)
    v2 = mp.log(mp.log(a * y)) / mp.log(n) - (k + 1)
    assert abs(v1 - v2) < mp.mpf(10) ** -25, (n, x, v1 - v2)
    return v2


def half_boettcher(n, t=mp.mpf(1) / 2):
    a0 = alpha_boettcher(n, mp.mpf(0))
    assert abs(alpha_boettcher(n, mp.mpf(1)) - a0 - 1) < mp.mpf(10) ** -20
    target = a0 + t
    lo, hi = mp.mpf(0), mp.mpf(1)
    for _ in range(70):
        mid = (lo + hi) / 2
        if alpha_boettcher(n, mid) < target:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


# ------------------------------------------------------------------ complex end: Kneser-type solver
def _panel_nodes(edges, m):
    gx, gw = np.polynomial.legendre.leggauss(m)
    ys, ws = [], []
    for a, b in zip(edges[:-1], edges[1:]):
        mid, r = 0.5 * (a + b), 0.5 * (b - a)
        ys.append(mid + r * gx)
        ws.append(r * gw)
    return np.concatenate(ys), np.concatenate(ws)


class KneserScheme:
    """Unknowns h_j = S(i y_j) on the line Re z = 0; contour = boundary of [-1,1] x [-M,M]; data from the
    functional equation (left edge S(z-1) = g(S(z)), right edge S(z+1) = F(S(z))) and, high up, from the
    fixed-point asymptotic S = L_n + c lam^z.  Residual: interior consistency + the FE off the data lines."""

    def __init__(self, n, Y0=20.0, M=36.0, hfine=0.25, m=16):
        self.n = n
        Ln = complex(upper_fixed_point(n))
        self.L = Ln
        self.lam = complex(Fnp(n, Ln, n - 1))
        self.ell = np.log(self.lam)
        self.co = np.array([1.0 / math.factorial(k) for k in range(n + 1)])
        inner = np.unique(np.concatenate([np.arange(0, 4, hfine), np.arange(4, 8, 2 * hfine),
                                          np.arange(8, Y0, 4 * hfine), [Y0]]))
        outer = np.unique(np.concatenate([np.arange(Y0, M, 1.0), [M]]))
        self.y, self.w = _panel_nodes(inner, m)
        self.yo, self.wo = _panel_nodes(outer, m)
        self.xt, self.wt = _panel_nodes(np.linspace(-1, 1, 5), m)
        self.M = M
        self.N = len(self.y)
        self.mats = {x: self._mats(x + 1j * self.y) for x in (0.0, 0.5, -0.5)}

    def F(self, z):
        return Fnp(self.n, z)

    def Fp(self, z):
        return Fnp(self.n, z, self.n - 1)

    def g(self, w):
        """Inverse branch: n = 2 exactly (-1 + sqrt(2w-1)); otherwise the preimage nearest Log w, polished."""
        w = np.atleast_1d(np.asarray(w, dtype=complex))
        if self.n == 2:
            return -1 + np.sqrt(2 * w - 1)
        out = np.empty_like(w)
        for i, wi in enumerate(w):
            if self.n <= 6:
                c = self.co.astype(complex).copy()
                c[0] -= wi
                r = np.roots(c[::-1])
                z = r[np.argmin(np.abs(r - np.log(wi)))]
            else:
                z = np.log(wi)
            for _ in range(60):
                dz = (Fnp(self.n, z) - wi) / Fnp(self.n, z, self.n - 1)
                z = z - dz
                if abs(dz) < 1e-15 * max(1.0, abs(z)):
                    break
            out[i] = z
        return out

    def _mats(self, Z):
        L, ell = self.L, self.ell
        Z = np.asarray(Z, dtype=complex)[:, None]
        k, y, w = 1.0 / (2j * np.pi), self.y[None, :], self.w[None, :]
        A_Lp = k * (-1j * w) / (-1 + 1j * y - Z)
        A_Lm = k * (-1j * w) / (-1 - 1j * y - Z)
        A_Rp = k * (1j * w) / (1 + 1j * y - Z)
        A_Rm = k * (1j * w) / (1 - 1j * y - Z)
        tu = np.concatenate([-1 + 1j * self.yo, 1 + 1j * self.yo, self.xt + 1j * self.M])
        wu = np.concatenate([-1j * self.wo, 1j * self.wo, -self.wt])
        tl, wl = np.conj(tu), -np.conj(wu)
        Ku = k * wu[None, :] / (tu[None, :] - Z)
        Kl = k * wl[None, :] / (tl[None, :] - Z)
        return (A_Lp, A_Lm, A_Rp, A_Rm, Ku.sum(1) * L + Kl.sum(1) * np.conj(L),
                Ku @ np.exp(ell * tu), Kl @ np.exp(np.conj(ell) * tl))

    def phi(self, h, mats):
        A_Lp, A_Lm, A_Rp, A_Rm, P0, P1, P2 = mats
        u, v = self.g(h), self.F(h)
        c = (h[-1] - self.L) * np.exp(-1j * self.ell * self.y[-1])
        return A_Lp @ u + A_Lm @ np.conj(u) + A_Rp @ v + A_Rm @ np.conj(v) + P0 + P1 * c + P2 * np.conj(c)

    def dphi(self, h, mats):
        A_Lp, A_Lm, A_Rp, A_Rm, P0, P1, P2 = mats
        du, dv = 1.0 / self.Fp(self.g(h)), self.Fp(h)
        dc = np.zeros(self.N, dtype=complex)
        dc[-1] = np.exp(-1j * self.ell * self.y[-1])
        W = A_Lp * du[None, :] + A_Rp * dv[None, :] + np.outer(P1, dc)
        V = A_Lm * np.conj(du)[None, :] + A_Rm * np.conj(dv)[None, :] + np.outer(P2, np.conj(dc))
        return W, V

    def eval_at(self, h, Z):
        return self.phi(h, self._mats(np.atleast_1d(np.asarray(Z, dtype=complex))))

    def residual(self, h):
        p0 = self.phi(h, self.mats[0.0])
        pL, pR = self.phi(h, self.mats[-0.5]), self.phi(h, self.mats[0.5])
        return np.concatenate([p0 - h, pR - self.F(pL)]), pL

    def jac(self, h):
        _, pL = self.residual(h)
        W0, V0 = self.dphi(h, self.mats[0.0])
        WL, VL = self.dphi(h, self.mats[-0.5])
        WR, VR = self.dphi(h, self.mats[0.5])
        e = self.Fp(pL)[:, None]
        W = np.vstack([W0 - np.eye(self.N), WR - e * WL])
        V = np.vstack([V0, VR - e * VL])
        m_, n_ = W.shape
        J = np.empty((2 * m_, 2 * n_))
        J[0::2, 0::2] = (W + V).real
        J[0::2, 1::2] = -(W - V).imag
        J[1::2, 0::2] = (W + V).imag
        J[1::2, 1::2] = (W - V).real
        return J


def kneser_type(n, tol=1e-13, maxit=40, **kw):
    """Solve; return dict with h = F_n^{1/2}(0), S(1/2), residual and validation numbers."""
    S = KneserScheme(n, **kw)
    h = S.L + (1 - S.L) * np.exp(1j * S.ell * S.y)
    prev, nr = np.inf, np.inf
    for it in range(maxit):
        R, _ = S.residual(h)
        nr = np.abs(R).max()
        if nr < tol or (it > 8 and nr > 0.9 * prev):
            break
        prev = nr
        b = np.empty(2 * len(R))
        b[0::2], b[1::2] = R.real, R.imag
        d, *_ = np.linalg.lstsq(S.jac(h), -b, rcond=1e-11)
        step = d[0::2] + 1j * d[1::2]
        h = h + step * min(1.0, 1.0 / max(1.0, np.abs(step).max()))
    Fv = lambda Z: S.eval_at(h, Z)
    s = 0.0
    for _ in range(60):                                   # normalise S(s) = 1, so S(s-1) = 0
        r = Fv(s)[0].real - 1.0
        if abs(r) < 1e-15:
            break
        dd = (Fv(s + 1e-5)[0].real - Fv(s - 1e-5)[0].real) / 2e-5
        s -= r / dd
    zz = np.array([-0.3 + 0.4j, -0.6 + 2.0j, -0.2 + 7.0j, -0.7 - 3.0j])
    # t -> F_n^t(0) = S(s-1+t), t in [0,1]; evaluated at interior points only (|Re z| <= 1/2 + |s|):
    # t <= 1/2 as g(S(s+t)), t >= 1/2 directly
    curve = []
    for t in np.linspace(0, 1, 11):
        if t < 0.5:
            v = S.g(np.array([Fv(s + t)[0]]))[0]
        else:
            v = Fv(s - 1 + t)[0]
        curve.append(float(v.real))
    return dict(n=n, h=float(Fv(s - 0.5)[0].real), S_half=float(Fv(s + 0.5)[0].real), res=float(nr),
                fe=float(np.abs(S.F(Fv(zz)) - Fv(zz + 1)).max()),
                top=float(abs(Fv(s + 20j)[0] - S.L)),
                imag=float(np.abs(Fv(s + np.linspace(-0.8, 0.8, 9)).imag).max()),
                L=[S.L.real, S.L.imag], curve=curve, s0=float(s),
                params=dict(kw))


# ------------------------------------------------------------------ the inverse-branch test (D2)
def branch_test(n, h=0.04):
    """Component B0 of {Im F_n > 0} just above (c_n, inf): which critical points lie in it.
    (Riemann-Hurwitz: an inverse branch g: H -> B0 exists iff B0 contains none.)"""
    from scipy import ndimage
    co = np.array([1.0 / math.factorial(k) for k in range(n + 1)])
    R = 1.4 * n + 6
    xs = np.arange(-R, R, h)
    ys = np.arange(h / 2, R, h)
    X, Y = np.meshgrid(xs, ys)
    Z = X + 1j * Y
    s = np.zeros_like(Z)
    for k in range(n, -1, -1):
        s = s * Z + co[k]
    lab, _ = ndimage.label(s.imag > 0)
    B0 = lab[0, int(np.argmin(np.abs(xs - 1.0)))]
    crit = np.roots(co[:-1][::-1]) if n >= 2 else np.array([])
    upper = [c for c in crit if c.imag > 1e-9]
    inB0 = []
    for c in upper:
        i = int(round((c.imag - h / 2) / h))
        j = int(round((c.real + R) / h))
        if lab[i, j] == B0:
            v = complex(Fnp(n, c))
            inB0.append(dict(c=[c.real, c.imag], v=[v.real, v.imag]))
    return dict(n=n, upper=len(upper), inB0=inB0)
