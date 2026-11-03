// Halfstep engine: fractional iteration fᵗ for practical maps, on top of Abel Lab's real core (Core.Model).
// A map is a formula or a table of points. The engine splits the working range at fixed points, builds the
// regular Abel chart of each piece at both of its ends where possible, and reports which answer is canonical,
// how far the other natural answer is from it, and how well the numbers check out.
/*ENGINE-START*/
const Engine = ((Core) => {
  'use strict';

  // ---------- monotone cubic interpolation (Fritsch–Carlson), NaN outside the data ----------
  function pchip(xs, ys) {
    const n = xs.length;
    if (n < 2) throw new Error('Give at least two points.');
    for (let i = 1; i < n; i++) if (!(xs[i] > xs[i - 1])) throw new Error('The x values must increase.');
    const h = [], d = [], m = new Float64Array(n);
    for (let i = 0; i < n - 1; i++) { h.push(xs[i + 1] - xs[i]); d.push((ys[i + 1] - ys[i]) / h[i]); }
    if (n === 2) { m[0] = m[1] = d[0]; }
    else {
      for (let i = 1; i < n - 1; i++) {
        if (d[i - 1] * d[i] <= 0) { m[i] = 0; continue; }
        const w1 = 2 * h[i] + h[i - 1], w2 = h[i] + 2 * h[i - 1];
        m[i] = (w1 + w2) / (w1 / d[i - 1] + w2 / d[i]);
      }
      const end = (h0, h1, d0, d1) => {
        let v = ((2 * h0 + h1) * d0 - h0 * d1) / (h0 + h1);
        if (Math.sign(v) !== Math.sign(d0)) v = 0;
        else if (Math.sign(d0) !== Math.sign(d1) && Math.abs(v) > Math.abs(3 * d0)) v = 3 * d0;
        return v;
      };
      m[0] = end(h[0], h[1], d[0], d[1]);
      m[n - 1] = end(h[n - 2], h[n - 3], d[n - 2], d[n - 3]);
    }
    const lo = xs[0], hi = xs[n - 1];
    return x => {
      if (!(x >= lo && x <= hi)) return NaN;
      let a = 0, b = n - 1;
      while (b - a > 1) { const c = (a + b) >> 1; if (xs[c] <= x) a = c; else b = c; }
      const t = (x - xs[a]) / h[a], t2 = t * t, t3 = t2 * t;
      return (2 * t3 - 3 * t2 + 1) * ys[a] + (t3 - 2 * t2 + t) * h[a] * m[a] + (-2 * t3 + 3 * t2) * ys[a + 1] + (t3 - t2) * h[a] * m[a + 1];
    };
  }

  // "x, y" per line (comma, tab, semicolon or spaces); a header line is skipped
  function parseTable(text) {
    const xs = [], ys = [];
    for (const line of text.split(/\r?\n/)) {
      const s = line.trim(); if (!s || s.startsWith('#')) continue;
      const p = s.split(/[\s,;]+/).map(Number);
      if (p.length < 2 || !Number.isFinite(p[0]) || !Number.isFinite(p[1])) { if (!xs.length) continue; throw new Error(`Can't read the line “${s}”. Use two numbers per line: x, f(x).`); }
      xs.push(p[0]); ys.push(p[1]);
    }
    const ord = xs.map((_, i) => i).sort((i, j) => xs[i] - xs[j]);
    return {xs: ord.map(i => xs[i]), ys: ord.map(i => ys[i])};
  }

  // ---------- the session: one map, one working range ----------
  // The core's fixed-point scan works on [-1000, 1000] with step 0.005 near the origin, so a range far from that
  // scale is moved there by an affine change x = a + s·y (fᵗ commutes with affine conjugacy).
  const KIND_TEXT = {
    attr: 'regular iteration at an attracting fixed point (Koenigs)',
    rep: 'regular iteration at a repelling fixed point (Koenigs)',
    para: 'the Fatou coordinate at a parabolic fixed point (Écalle)',
    inf: 'the asymptotic coordinate at infinity',
  };

  class Session {
    constructor(spec, range) {
      this.spec = spec; this.range = range; this.notes = [];
      let f0;
      if (spec.kind === 'table') { f0 = pchip(spec.xs, spec.ys); this.label = `table of ${spec.xs.length} points`; }
      else { f0 = Core.compile(spec.text); this.label = spec.text; }
      this.f0 = f0;
      const [a, b] = range, w = b - a;
      const need = spec.kind === 'table' || Math.max(Math.abs(a), Math.abs(b)) > 50 || w < 0.5 || w > 100;
      this.sc = need ? {a, s: w / 20} : {a: 0, s: 1};
      const {a: A0, s} = this.sc;
      this.toY = x => (x - A0) / s; this.toX = y => A0 + s * y;
      const f = need ? (y => (f0(A0 + s * y) - A0) / s) : f0;
      this.f = f;
      this.model = new Core.Model(f, spec.phiInf || null);
      this.buildRegions();
    }

    // fixed points inside the range, in user units
    get fixed() { return this.model.fixed.map(p => ({...p, x: this.toX(p.x)})); }

    buildRegions() {
      const M = this.model, ya = this.toY(this.range[0]), yb = this.toY(this.range[1]);
      const cuts = [-Infinity, ...M.bounds.map(q => q.x), Infinity];
      this.regions = [];
      for (let i = 0; i + 1 < cuts.length; i++) {
        const lo = cuts[i], hi = cuts[i + 1];
        if (hi <= ya || lo >= yb) continue;
        const L = Math.max(lo, ya), H = Math.min(hi, yb);
        if (H - L < 1e-9) continue;
        this.regions.push(this.buildRegion(lo, hi, L, H));
      }
    }

    // a base point b with b and f(b) in the piece and f increasing between them
    buildRegion(lo, hi, L, H) {
      const M = this.model, reg = {lo, hi, L, H, canon: null, alt: null, flip: false, err: ''};
      const cands = [];
      for (const fr of [0.5, 0.35, 0.65, 0.2, 0.8, 0.1, 0.9, 0.05, 0.95, 0.02, 0.98]) cands.push(L + (H - L) * fr);
      let m1 = null;
      for (const b of cands) {
        const m = M.fork(); m.setBase(b, 'attr');
        if (m.ok) { m1 = m; reg.b = b; break; }
        if (!reg.err) reg.err = m.err;
      }
      if (!m1) return reg;
      reg.err = '';
      if (m1.flip) { reg.flip = true; reg.canon = m1; return reg; }
      const m2 = M.fork(); m2.setBase(reg.b, 'rep');
      const desc = m => m.sm ? {side: m.sm.pick.side, kind: m.sm.pick.side === 'inf' ? 'inf' : m.sm.pick.fp.type, at: m.sm.pick.fp ? this.toX(m.sm.pick.fp.x) : Infinity, lam: m.sm.pick.fp ? m.sm.pick.fp.lam : NaN, err: m.sm.err} : null;
      reg.canon = m1; reg.canonInfo = desc(m1);
      if (m2.ok && m2.sm && m1.sm && m2.sm.pick.side !== m1.sm.pick.side) { reg.alt = m2; reg.altInfo = desc(m2); }
      if (!m1.sm && m2.ok && m2.sm) { reg.canon = m2; reg.canonInfo = desc(m2); }
      reg.dir = m1.R.s;     // +1: orbits move right, -1: left
      return reg;
    }

    regionOf(y) { return this.regions.find(r => y > r.lo && y < r.hi) || null; }

    // fᵗ(x) in user units. which: 'canon' | 'alt' | 'seed' (the piecewise-linear seed chart, a valid but arbitrary answer)
    ft(x, t, which = 'canon') {
      const y = this.toY(x);
      if (this.model.fixed.some(p => Math.abs(p.x - y) < 1e-12 * Math.max(1, Math.abs(y)))) return x;
      const r = this.regionOf(y); if (!r || !r.canon) return NaN;
      const m = which === 'alt' ? r.alt : r.canon; if (!m) return NaN;
      const chart = which === 'seed' || !m.sm ? 'piece' : 'smooth';
      const v = m.ft(y, t, chart);
      return Number.isFinite(v) ? this.toX(v) : NaN;
    }
    // the Abel coordinate (normalised A(b) = 0 on each piece) and its inverse
    A(x, which = 'canon') {
      const y = this.toY(x), r = this.regionOf(y); if (!r || !r.canon) return NaN;
      const m = which === 'alt' ? r.alt : r.canon; if (!m) return NaN;
      return m.A(y, m.sm ? 'smooth' : 'piece');
    }

    // ---------- the verdict for one piece ----------
    // gap: max |fᵗ_canon − fᵗ_alt| over x in the piece and t in (0, 1), relative to the full step |f(x) − x|
    verdict(r, nx = 48) {
      const out = {lo: this.toX(r.L), hi: this.toX(r.H), loEnd: this.toX(r.lo), hiEnd: this.toX(r.hi)};
      if (!r.canon) { out.status = 'none'; out.why = r.err || 'No fundamental domain was found on this piece.'; return out; }
      if (r.flip) { out.status = 'flip'; out.why = 'f reverses direction at the fixed point next to this piece (its slope there is negative). Then no continuous real fᵗ exists for non-integer t: a half-step h would need h∘h = f, but h∘h is increasing for every continuous one-to-one h.'; return out; }
      const xs = [];
      for (let i = 1; i < nx; i++) {
        const y = r.L + (r.H - r.L) * i / nx;
        if (Number.isFinite(this.f(y))) xs.push(this.toX(y));
      }
      out.canon = r.canonInfo; out.alt = r.altInfo || null;
      if (!r.canonInfo) {
        out.status = 'choice';
        out.why = 'Neither end of this piece is a fixed point or an end with a natural coordinate, so nothing singles out one answer: every smooth seed on one step gives a valid fᵗ. The answer shown uses a straight-line seed and is one choice among infinitely many.';
        out.seedOnly = true;
        return out;
      }
      // numerical self-checks: f¹ = f and f^½∘f^½ = f
      let selfErr = 0, n = 0;
      for (const x of xs) {
        const fx = this.f0(x), sc = Math.abs(fx - x) || 1;
        const e1 = Math.abs(this.ft(x, 1) - fx) / sc, h = this.ft(x, 0.5), e2 = Math.abs(this.ft(h, 0.5) - fx) / sc;
        if (Number.isFinite(e1) && Number.isFinite(e2)) { selfErr = Math.max(selfErr, e1, e2); n++; }
      }
      out.selfErr = n ? selfErr : NaN;
      if (r.alt) {
        // Δ = A_alt − A_canon is 1-periodic in A_canon (the Mather invariant of the piece). Its oscillation over one
        // fundamental domain is how far apart the two answers are, in fractions of a full step, for every t.
        // The floor is what rebuilding each chart on a shifted base changes.
        const M = this.model, b2 = r.canon.Ainv(0.43, 'smooth');
        const rb = anchor => { const m = M.fork(); m.smCache = null; m.setBase(b2, anchor); return m.ok && m.sm ? m : null; };
        const c2 = rb('attr'), a2 = rb('rep');
        let lo = Infinity, hi = -Infinity, noise = 0, off = NaN;
        for (let j = 0; j < 64; j++) {
          const y = r.canon.Ainv(j / 64 + 0.5, 'smooth'); if (!Number.isFinite(y)) continue;
          const d = r.alt.A(y, 'smooth') - r.canon.A(y, 'smooth');
          if (!Number.isFinite(d)) continue;
          lo = Math.min(lo, d); hi = Math.max(hi, d);
          if (c2 && a2) {
            const d2 = a2.A(y, 'smooth') - c2.A(y, 'smooth');
            if (Number.isFinite(d2)) { if (Number.isNaN(off)) off = d2 - d; else noise = Math.max(noise, Math.abs(d2 - d - off)); }
          }
        }
        out.gap = hi - lo;
        out.floor = Math.max(10 * noise, 10 * Math.max(r.canonInfo.err, r.altInfo.err), 5e-9);
        out.status = out.gap <= out.floor ? 'agree' : 'two';
      } else out.status = 'unique';
      out.why = whyText(out);
      return out;
    }
    verdicts() { return this.regions.map(r => this.verdict(r)); }

    // ---------- step conversion: g = f^{1/n}, checked by composing it n times ----------
    stepCheck(n, xs) {
      let worst = 0;
      for (const x of xs) {
        let y = x; for (let k = 0; k < n; k++) y = this.ft(y, 1 / n);
        const fx = this.f0(x), st = Math.abs(fx - x), e = Math.abs(y - fx) / st;
        if (st > 1e-9 * (1 + Math.abs(x)) && Number.isFinite(e)) worst = Math.max(worst, e);
      }
      return worst;
    }
  }

  const fmt = (v, d = 4) => {
    if (!Number.isFinite(v)) return String(v);
    const a = Math.abs(v);
    return a !== 0 && (a < 1e-3 || a >= 1e5) ? v.toExponential(2).replace(/e([+-]?)(\d+)/, (_, s, d) => '·10' + (s === '-' ? '⁻' : '') + [...d].map(c => '⁰¹²³⁴⁵⁶⁷⁸⁹'[c]).join('')) : String(+v.toFixed(d));
  };
  function whyText(v) {
    const k = v.canon, end = Number.isFinite(k.at) ? `x = ${fmt(k.at)}` : '∞';
    const rule = `${KIND_TEXT[k.kind]} at ${end}`;
    if (v.status === 'unique') return `Canonical: ${rule}. It is the only fractional iterate on this piece that stays smooth (C¹) up to ${end} (Szekeres–Kopell), and the other end gives no competing rule.`;
    const a = v.alt, aend = Number.isFinite(a.at) ? `x = ${fmt(a.at)}` : '∞';
    if (v.status === 'agree') return `Both natural rules give the same answer to within the numerical floor: ${rule}, and ${KIND_TEXT[a.kind]} at ${aend}. Exact answers smooth at both ends exist only in special cases such as Möbius maps (Karlin–McGregor 1968), so for other maps the two still differ, by less than ${fmt(v.floor)} of a full step.`;
    return `Two natural answers: smooth at ${end} (${KIND_TEXT[k.kind]}) or smooth at ${aend} (${KIND_TEXT[a.kind]}). Each is the unique C¹ answer at its own end (Szekeres–Kopell); they differ by up to ${fmt(v.gap, 3)} of a full step for every t, so no answer is smooth at both ends. Choose the end where your model must be right.`;
  }

  // ---------- Kneser's tetration for base e, from the C0 approximant (|tet − u₀| ≤ 2.3·10⁻⁶ on the core) ----------
  const Kneser = {
    data: null,
    load(j) {
      const n = j.t.length, tr = new Float64Array(n), ti = new Float64Array(n), qr = new Float64Array(n), qi = new Float64Array(n);
      for (let k = 0; k < n; k++) { tr[k] = j.t[k][0]; ti[k] = j.t[k][1]; qr[k] = j.q[k][0]; qi[k] = j.q[k][1]; }
      this.data = {s0: j.s0, tr, ti, qr, qi, n};
      this.lo = this.u0(-0.5); this.hi = this.u0(0.5);
    },
    u0(x) {                    // u₀ on the real segment: Re Σ q / (t − (s₀ + x))
      const D = this.data, Z = D.s0 + x; let s = 0;
      for (let k = 0; k < D.n; k++) { const dr = D.tr[k] - Z, di = D.ti[k], den = dr * dr + di * di; s += (D.qr[k] * dr + D.qi[k] * di) / den; }
      return s;
    },
    tet(x) {                   // tet(0) = 1, tet(x + 1) = e^{tet(x)}, defined for x > −2
      if (!(x > -2)) return NaN;
      const n = Math.round(x); let w = this.u0(x - n);
      for (let k = 0; k < n; k++) { w = Math.exp(w); if (!Number.isFinite(w)) return Infinity; }
      for (let k = 0; k < -n; k++) { if (!(w > 0)) return NaN; w = Math.log(w); }
      return w;
    },
    slog(y) {                  // the inverse of tet on ℝ (values in (−2, ∞))
      if (!Number.isFinite(y)) return NaN;
      let n = 0;
      while (y > this.hi) { y = Math.log(y); n++; }
      while (y < this.lo) { y = Math.exp(y); n--; if (n < -3) return NaN; }
      let a = -0.5, b = 0.5;
      for (let i = 0; i < 60; i++) { const c = (a + b) / 2; if (this.u0(c) < y) a = c; else b = c; }
      return (a + b) / 2 + n;
    },
    ft(x, t) { const s = this.slog(x); return Number.isFinite(s) ? this.tet(s + t) : NaN; },
  };

  return {Session, pchip, parseTable, Kneser, KIND_TEXT, fmt};
});
/*ENGINE-END*/
if (typeof module !== 'undefined') module.exports = Engine;
