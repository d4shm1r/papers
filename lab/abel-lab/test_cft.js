// complex fᵗ: f¹ = f, f^½∘f^½ = f, f^0.3∘f^0.45 = f^0.75, and A(fᵗ z) − A(z) = t (mod the period), for every chart type
const fs = require('fs'); const h = fs.readFileSync(__dirname + '/index.html', 'utf8');
const C = require('./load.js').CCore; const c = C.c, H = C.H;
// (z = 0.1 − 0.2i was dropped: it is next to the critical point 0, where A is not injective and f^½ is genuinely two-valued)
const cases = [['z^2 + (-0.2+0.3i)', 'attracting', [c(0.05, 0.4), c(-0.4, 0.1), c(-0.1, 0.25)]], ['z^2 + (-0.2+0.3i)', 'repelling', [c(1.25, -0.2), c(1.18, -0.25)]],
  ['e^z', 'repelling', [c(0.5, 1.4), c(0.25, 1.2)]], ['e^z - 1', 'parabolic', [c(-0.4, 0.05), c(-0.3, -0.1)]], ['sin(z)', 'parabolic', [c(0.5, 0.05), c(0.35, -0.08)]],
  ['z + 1/z', 'inf', [c(3, 0.4), c(2.2, -0.5)]]];
let worst = 0;
for (const [t, kind, zs] of cases) {
  const m = new C.CModel(C.compile(t), {ff: C.compileFast(t)});
  const P = kind === 'inf' ? m.fixed.find(P => P.inf) : m.fixed.find(P => P.type === kind && !P.inf);
  const ch = [].concat(m.chart(P))[0];
  let e = 0, ea = 0, nn = 0;
  for (const z of zs) {
    const fz = m.f(z), f1 = ch.ft(z, 1), hh = ch.ft(z, 0.5), h2 = hh && ch.ft(hh, 0.5), a = ch.ft(z, 0.3), a2 = a && ch.ft(a, 0.45), b = ch.ft(z, 0.75);
    if (!f1 || !h2 || !a2 || !b) continue; nn++;
    e = Math.max(e, C.absz(H.sub(f1, fz)), C.absz(H.sub(h2, fz)), C.absz(H.sub(a2, b)));
    const u0 = ch.eval(z), ut = ch.eval(hh); let r = H.sub(H.sub(ut, u0), c(0.5)); const s = H.div(r, ch.period2); r = H.sub(r, H.mul(c(Math.round(s.re)), ch.period2)); ea = Math.max(ea, C.absz(r));
  }
  worst = Math.max(worst, e);
  console.log(`${t.padEnd(18)} ${ch.label.padEnd(34)} points ${nn}/${zs.length}  composition ${e.toExponential(2)}  A(f^½ z) − A(z) − ½: ${ea.toExponential(2)}`);
}
console.log('worst composition error', worst.toExponential(2));
