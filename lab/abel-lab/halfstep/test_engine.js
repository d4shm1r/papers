const {Core} = require('../load.js');
const Engine = require('./engine.js')(Core);
const fs = require('fs');
const show = (label, S) => {
  console.log('\n==', label, '| fixed:', S.fixed.map(p => `${p.x.toFixed(5)}(${p.type},λ=${p.lam.toFixed(4)})`).join(' '));
  for (const v of S.verdicts()) console.log(`  [${Engine.fmt(v.lo)}, ${Engine.fmt(v.hi)}] ${v.status} canon=${v.canon && v.canon.kind}@${v.canon && Engine.fmt(v.canon.at)} alt=${v.alt && v.alt.kind} gap=${v.gap!=null?v.gap.toExponential(2):'-'} floor=${v.floor!=null?v.floor.toExponential(1):'-'} self=${v.selfErr!=null?v.selfErr.toExponential(1):'-'}\n    ${v.why}`);
};
// Beverton–Holt: exact fᵗ is BH with R^t
const R = 2.5, K = 100;
let S = new Engine.Session({kind: 'formula', text: `${R}*x/(1+${(R-1)/K}*x)`}, [0, 200]);
show('Beverton–Holt', S);
let e = 0; for (const x of [5, 30, 80, 150]) for (const t of [0.5, 1/12, 0.3]) { const Rt = R ** t, ex = Rt * x / (1 + (Rt - 1) / K * x); e = Math.max(e, Math.abs(S.ft(x, t) - ex) / K); }
console.log('  BH vs closed form, max rel err', e.toExponential(2), ' step12 check', S.stepCheck(12, [5, 50, 150]).toExponential(2));
// gamma: x^2.2 on [0,1], exact fᵗ = x^{2.2^t}
S = new Engine.Session({kind: 'formula', text: 'x^2.2'}, [0, 1]);
show('gamma', S);
e = 0; for (const x of [0.1, 0.5, 0.9]) for (const t of [0.5, 0.25]) e = Math.max(e, Math.abs(S.ft(x, t) - x ** (2.2 ** t)));
console.log('  gamma vs closed form', e.toExponential(2));
show('Ricker r=0.8', new Engine.Session({kind: 'formula', text: 'x*exp(0.8*(1-x))'}, [0, 1.2]));
show('Ricker r=1.8', new Engine.Session({kind: 'formula', text: 'x*exp(1.8*(1-x))'}, [0, 2]));
show('pgf', new Engine.Session({kind: 'formula', text: '0.2+0.3*x+0.5*x^2'}, [0, 1]));
show('logistic-ish tone S-curve', new Engine.Session({kind: 'formula', text: 'x+0.4*x*(1-x)'}, [0, 1]));
show('sqrt2^x', new Engine.Session({kind: 'formula', text: 'sqrt(2)^x'}, [-2, 6]));
show('sin', new Engine.Session({kind: 'formula', text: 'sin(x)'}, [0, 1.5]));
// table: Beverton-Holt sampled, population scale (needs rescaling)
const xs = [], ys = []; for (let i = 0; i <= 40; i++) { const x = i * 250; xs.push(x); ys.push(R * x / (1 + (R - 1) / 5000 * x)); }
S = new Engine.Session({kind: 'table', xs, ys}, [0, 10000]);
show('BH table, K=5000', S);
e = 0; for (const x of [500, 2000, 4000, 8000]) { const Rt = R ** 0.5, ex = Rt * x / (1 + (Rt - 1) / 5000 * x); e = Math.max(e, Math.abs(S.ft(x, 0.5) - ex) / 5000); }
console.log('  table BH half-step rel err', e.toExponential(2));
// Kneser
Engine.Kneser.load(JSON.parse(fs.readFileSync('../data/c0_u0.json')));
const Kn = Engine.Kneser;
console.log('\n== Kneser tet(0)', Kn.tet(0), 'tet(1)-e', Kn.tet(1) - Math.E, 'tet(-1)', Kn.tet(-1), 'tet(0.5)', Kn.tet(0.5), 'tet(1.5)', Kn.tet(1.5));
console.log('   half-exp(0)', Kn.ft(0, 0.5), ' h(h(1))-e', Kn.ft(Kn.ft(1, 0.5), 0.5) - Math.E, ' slog(tet(0.3))', Kn.slog(Kn.tet(0.3)), 'slog(10)', Kn.slog(10));
let t0 = Date.now(); for (let i = 0; i < 200; i++) Kn.ft(1 + i / 100, 0.5); console.log('   200 ft evals ms', Date.now() - t0);
