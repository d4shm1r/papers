const fs=require('fs');
const src=fs.readFileSync(__dirname + '/index.html','utf8');
const core=src.split('/*CORE-START*/')[1].split('/*CORE-END*/')[0];
const Core=require('./load.js').Core;
// parser
for (const [s,x,want] of [['e^x - 1',1,Math.E-1],['sqrt(2)^x',2,2],['x + 1/x',2,2.5],['sin x',1,Math.sin(1)],['2x^2',3,18],['-x^2',3,-9],['2^-x',1,.5],['x(1-x)',.5,.25],['log(8,2)',0,3],['|x-3|',1,2],['exp(x)-1',0,0],['sinx',1,Math.sin(1)],['√2^x',2,2]]) {
  const v=Core.compile(s)(x); if(Math.abs(v-want)>1e-12) console.log('PARSE FAIL',s,v,want);
}
for (const bad of ['x+','foo(x)','(x','1..2']) { try{Core.compile(bad);console.log('no error for',bad)}catch(e){console.log('ok error:',bad,'->',e.message)} }

function test(name, fstr, b, xs, phiInf, anchor='auto'){
  const t0=Date.now(); const m=new Core.Model(Core.compile(fstr), phiInf); const t1=Date.now();
  m.setBase(b, anchor); const t2=Date.now();
  console.log(`\n== ${name}: scan ${t1-t0}ms, build ${t2-t1}ms, ok=${m.ok} ${m.err}`);
  console.log(' fixed:', m.fixed.map(p=>`${p.x.toPrecision(10)} ${p.type} λ=${p.lam.toFixed(6)}${p.k?' k='+p.k+' β='+p.beta.toFixed(6):''}`).join(' | '));
  console.log(' region', m.R.lo.x, m.R.hi.x, 's', m.R.s, 'smooth', m.sm? (m.sm.pick.side+' err '+m.sm.err.toExponential(2)) : m.smNote);
  for (const ch of ['piece','smooth']) {
    let mx=0; for (const x of xs){ const a=m.A(x,ch), a1=m.A(m.f(x),ch); if(Number.isFinite(a)&&Number.isFinite(a1)) mx=Math.max(mx,Math.abs(a1-a-1)); else console.log('  NaN at',x,ch,a,a1); }
    let mi=0; for (const u of [-2.3,-0.5,0.2,1.7,3.1]) { const x=m.Ainv(u,ch); if(Number.isFinite(x)) mi=Math.max(mi,Math.abs(m.A(x,ch)-u)); }
    console.log(`  ${ch}: max|A(f)-A-1|=${mx.toExponential(2)}  max|A(Ainv(u))-u|=${mi.toExponential(2)}`);
  }
  const t3=Date.now(); let n=0; for(let i=0;i<600;i++){ const x=m.R.lo.x>-1e9? m.R.lo.x+ (i+.5)/600*4 : b-2+i/150; if(Number.isFinite(m.A(x,'smooth')))n++ } console.log('  600 evals', Date.now()-t3,'ms finite',n);
  return m;
}
let m=test('e^x-1 (0,inf)','e^x - 1',0.5,[0.05,0.2,0.3,0.7,1.2,2.5]);
// compare with Fatou asymptotic at 0: A ~ -2/x + (1/3)log x + C
console.log('  Fatou diffs:', [0.01,0.02,0.05].map(x=>(m.A(x,'smooth')-(-2/x+Math.log(x)/3)).toFixed(6)).join(' '));
test('e^x-1 (-inf,0)','e^x - 1',-1,[-3,-1.5,-0.5,-0.1,-0.02]);
m=test('sqrt2 (-inf,2)','sqrt(2)^x',0,[-3,-1,0.5,1.5,1.9]);
m=test('sqrt2 (2,4) attr','sqrt(2)^x',3,[2.1,2.5,3.5,3.9]);
const m2=test('sqrt2 (2,4) rep','sqrt(2)^x',3,[2.1,2.5,3.5,3.9],null,'rep');
console.log('  difference attr-rep chart (should be 1-periodic in u, nonconstant):', [2.2,2.5,3,3.5,3.8].map(x=>(m.A(x,'smooth')-m2.A(x,'smooth')).toExponential(3)).join(' '));
test('sqrt2 (4,inf)','sqrt(2)^x',5,[4.1,4.5,6,8]);
m=test('x+1/x','x + 1/x',1.5,[0.5,1,2,3,5],x=>x*x/2-0.5*Math.log(Math.abs(x)));
m=test('sin','sin(x)',1,[0.05,0.3,0.9,1.4,2]);
console.log('  sin vs 3/x^2+6/5 log x:', [0.02,0.05,0.1].map(x=>(m.A(x,'smooth')-(3/x/x+1.2*Math.log(x))).toFixed(6)).join(' '));
test('x/2+x^2','x/2 + x^2',0.2,[0.05,0.1,0.3]);
test('e^x','e^x',0,[-1,0,1,2]);
// regression (2026-10-08): preimages near a superattracting point. solve() used to give up after 80 steps and return the
// bracket midpoint, so A(4.4e-43) for x³ came out 1.63 instead of A(0.3) + 4
{ const m = new Core.Model(Core.compile('x^3')); m.setBase(0.5, 'auto'); let x = 0.3, a0 = m.A(x, 'smooth'), worst = 0;
  for (let k = 1; k <= 5; k++) { x = x * x * x; worst = Math.max(worst, Math.abs(m.A(x, 'smooth') - a0 - k)); }
  console.log(worst < 1e-9 ? 'ok' : 'FAIL', 'x³ down to 1e-128: max|A(xₖ) − A(x₀) − k| =', worst.toExponential(2)); }
