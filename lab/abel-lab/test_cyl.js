// v3.3: Δ on the cylinder. Reproduce R8's |c₁(a)| for aˣ between its two real fixed points (reference: ~/book/numerics/r8_mather_below_eta.py)
const fs = require('fs'); const h = fs.readFileSync(__dirname + '/index.html', 'utf8');
const C = require('./load.js').CCore;
const REF = {1.05: 1.10160e-4, 1.1: 1.31075e-5, 1.2: 1.32439e-7, 1.25: 6.17348e-9, 1.3: 8.76123e-11, 1.4142135623730951: 3.626e-25};
let fails = 0;
for (const a of Object.keys(REF).map(Number)) {
  const t = `${a}^z`, m = new C.CModel(C.compile(t), {ff: C.compileFast(t)});
  const p = m.fixed.find(P => P.type === 'attracting' && Math.abs(P.z.im) < 1e-9), q = m.fixed.find(P => P.type === 'repelling' && Math.abs(P.z.im) < 1e-9);
  if (!p || !q) { console.log(`a = ${a.toFixed(4)}  q lies outside the scan (|Re z| ≤ 48): skipped`); continue; }
  const ch1 = m.chart(p), ch2 = m.chart(q), lim = Math.PI / Math.abs(p.logLam.re), ys = [];
  for (let i = -24; i <= 24; i++) ys.push(lim * i / 25);
  const t0 = Date.now(), rows = C.cylinderModes(ch1, ch2, ys), f1 = C.cylinderFit(rows, 1), fm = C.cylinderFit(rows, -1);
  const ok = rows.filter(r => r.ok).length;
  const pass = f1 && Math.abs(f1.est / REF[a] - 1) < 1e-3; fails += !pass;
  console.log(`${pass ? 'PASS' : 'FAIL'}  a = ${a.toFixed(4)}  lines ${ok}/${ys.length}  |c₁| ${f1 ? f1.est.toExponential(4) : '—'} (y ${f1 ? f1.y.toFixed(2) : ''}, snr ${f1 ? f1.snr.toExponential(1) : ''}, spread ${f1 ? f1.spread.toFixed(3) : ''} dex)  |c₋₁| ${fm ? fm.est.toExponential(4) : '—'}  ref ${REF[a].toExponential(4)}  ${Date.now() - t0} ms`);
}
// smoke: complex maps run without throwing and say how many lines they could follow
for (const [t, k1, k2] of [['z^2 + (-0.2+0.3i)', 'attracting', 'repelling'], ['e^z', 'repelling', 'repelling2']]) {
  const m = new C.CModel(C.compile(t), {ff: C.compileFast(t)}), fx = m.fixed.filter(P => !P.inf);
  const p = fx.find(P => P.type === k1), q = k2 === 'repelling2' ? fx.find(P => P.type === 'repelling' && P !== p && Math.abs(P.z.re - p.z.re) < 1e-9) : fx.find(P => P.type === k2);
  if (!p || !q) { console.log(t, 'no pair'); continue; }
  const ys = []; for (let i = -10; i <= 10; i++) ys.push(Math.min(Math.PI / Math.abs(p.logLam.re), 12) * i / 11);
  const rows = C.cylinderModes(m.chart(p), m.chart(q), ys), f1 = C.cylinderFit(rows, 1), fm = C.cylinderFit(rows, -1);
  console.log(`smoke ${t}: lines ${rows.filter(r => r.ok).length}/${ys.length}  |c₁| ${f1 ? f1.est.toExponential(3) : '—'}  |c₋₁| ${fm ? fm.est.toExponential(3) : '—'}`);
}
console.log(fails ? `${fails} FAIL` : 'all pass');
