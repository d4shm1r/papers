// fᵗ composition laws for every preset and both charts: f¹ = f, f^½∘f^½ = f, f^s∘f^t = f^{s+t}, f^{−t}∘f^t = id
const fs = require('fs'); const h = fs.readFileSync(__dirname + '/index.html', 'utf8');
const Core = require('./load.js').Core;
const cases = [['x + 1', 0.5, [0.3, 1.7, -2]], ['e^x - 1', 0.5, [0.3, 0.8, 1.4]], ['sqrt(2)^x', 0, [-1, 0.5, 1.6]], ['sin(x)', 1, [1.5, 0.9, 0.4]],
  ['x^2', 0.5, [0.93, 0.7, 0.3]], ['x + 1/x', 1.5, [1, 2.5, 4]], ['cos(x)', 0.5, [0.3, 0.6, 1.1]]];
let worst = 0;
for (const [t, b, xs] of cases) {
  const m = new Core.Model(Core.compile(t), t === 'x + 1/x' ? x => x * x / 2 - 0.5 * Math.log(Math.abs(x)) : null); m.setBase(b, 'auto');
  for (const ch of ['piece', 'smooth']) {
    let e = 0;
    for (const x of xs) {
      if (m.flip) { e = Math.max(e, Math.abs(m.ft(x, 2, ch) - m.f(m.f(x)))); continue; }
      const f1 = m.ft(x, 1, ch), h1 = m.ft(m.ft(x, 0.5, ch), 0.5, ch), a = m.ft(m.ft(x, 0.3, ch), 0.45, ch), b2 = m.ft(x, 0.75, ch), back = m.ft(m.ft(x, 0.6, ch), -0.6, ch);
      for (const d of [f1 - m.f(x), h1 - m.f(x), a - b2, back - x]) if (Number.isFinite(d)) e = Math.max(e, Math.abs(d) / (1 + Math.abs(m.f(x))));
    }
    worst = Math.max(worst, e);
    console.log(`${t.padEnd(10)} ${ch.padEnd(6)} ${m.flip ? '(flip: integer t only; f² checked)' : ''} max relative error ${e.toExponential(2)}${m.flip ? '  f^0.5 = ' + m.ft(0.3, 0.5, ch) : ''}`);
  }
}
console.log('worst', worst.toExponential(2));
