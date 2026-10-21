const fs=require('fs');
const src=fs.readFileSync(__dirname + '/index.html','utf8').split('/*CCORE-START*/')[1].split('/*CCORE-END*/')[0];
const CCore=require('./load.js').CCore;
const {c,H,absz}=CCore, s=z=>`${z.re.toFixed(10)}${z.im>=0?'+':''}${z.im.toFixed(10)}i`;
// parser
for (const [t,z,want] of [['z^2+0.25',c(1,1),c(0.25,2)],['e^z',c(0,Math.PI),c(-1,0)],['exp(i*z)',c(Math.PI,0),c(-1,0)],['sqrt(2)^z',c(2,0),c(2,0)],['sin z',c(0,1),c(0,Math.sinh(1))],['2z(1-z)',c(0.5,0),c(0.5,0)]]) {
  const v=CCore.compile(t)(z); if (absz(H.sub(v,want))>1e-12) console.log('PARSE FAIL',t,s(v));
}
function report(name, text, pts) {
  const t0=Date.now(); const m=new CCore.CModel(CCore.compile(text),{ff:CCore.compileFast(text)}); const t1=Date.now();
  console.log(`\n== ${name}  (${m.fixed.length} fixed points in |Re|,|Im| ≤ ${m.R}, ${t1-t0} ms)`);
  for (const P of m.fixed.slice(0,6)) console.log('   p =', s(P.z), ' λ =', s(P.lam), ' |λ| =', P.mod.toFixed(6), P.type);
  return m;
}
function testChart(m, P, pts, label) {
  let ch = m.chart(P); if (Array.isArray(ch)) ch = ch;
  for (const C of (Array.isArray(ch)?ch:[ch])) {
    let mx=0, nn=0, nul=0;
    for (const z of pts) { const r=m.residual(C,z); if(!r){nul++;continue} mx=Math.max(mx,absz(r)); nn++; }
    console.log(`   ${label} ${C.label}: max|R_A| = ${mx.toExponential(2)} over ${nn} points (${nul} outside the domain)  period2 = ${C.period2?s(C.period2):'-'}`);
  }
}
const grid=(cx,cy,r,n)=>{const o=[];for(let i=0;i<n;i++)for(let j=0;j<n;j++)o.push(c(cx-r+2*r*i/(n-1),cy-r+2*r*j/(n-1)));return o};
let m=report('z^2 + (-0.2+0.3i)','z^2 + (-0.2+0.3i)');
let A=m.fixed.find(P=>P.type==='attracting'); testChart(m,A,grid(A.z.re,A.z.im,0.6,12),'attr');
let Rp=m.fixed.find(P=>P.type==='repelling'); testChart(m,Rp,grid(Rp.z.re,Rp.z.im,0.15,8),'rep ');
m=report('e^z','e^z');
const L=m.fixed.find(P=>Math.abs(P.z.re-0.3181315)<1e-6&&P.z.im>0);
console.log('   L found:', !!L, L&&s(L.z), ' λ - L =', L&&absz(H.sub(L.lam,L.z)).toExponential(2));
testChart(m,L,grid(L.z.re,L.z.im,0.4,10),'L   ');
m=report('e^z - 1','e^z - 1');
const P0=m.fixed.find(P=>absz(P.z)<1e-8); console.log('   parabolic at 0: a =', s(P0.a), ' beta =', s(P0.beta), ' attr dir', s(P0.dirsAttr[0]));
testChart(m,P0,[...grid(-0.5,0,0.3,6), ...grid(-0.2,0.2,0.1,5)],'para');
testChart(m,P0,[...grid(0.3,0,0.2,6)],'para');
// accuracy: the same chart read off at a 10x smaller |w| (differences are the chart error, mod period)
function acc(m, P, pts, label) {
  const A1 = m.chart(P), A2 = m.chart(P, {tol: 3e-5}); let mx = 0;
  for (const z of pts) { const a = A1.eval(z), b = A2.eval(z); if (!a || !b) continue; let r = H.sub(a, b); const s2 = H.div(r, A1.period2); r = H.sub(r, H.mul(c(Math.round(s2.re)), A1.period2)); mx = Math.max(mx, absz(r)); }
  console.log(`   ${label} accuracy (|w| 1e-5 vs 3e-5): ${mx.toExponential(2)}`);
}
{ const m1=new CCore.CModel(CCore.compile('z^2 + (-0.2+0.3i)')); const P=m1.fixed.find(P=>P.type==='attracting'); acc(m1,P,grid(P.z.re,P.z.im,0.6,8),'z^2+c attr');
  const m2=new CCore.CModel(CCore.compile('e^z')); const L=m2.fixed[0]; acc(m2,L,grid(L.z.re,L.z.im,0.4,8),'e^z at L'); }

{ const m=report('sin z (order-2 parabolic)','sin(z)'); const P=m.fixed.find(P=>P.type==='parabolic'); console.log('   k =',P.k,' beta =',P.beta.re.toFixed(6),'(exact 6/5)');
  testChart(m,P,[...grid(0.4,0,0.3,6),...grid(-0.4,0,0.3,6),...grid(0,0.4,0.3,6)],'sin ');
  const ch=m.chart(P).find(C=>C.petal==='attracting'&&C.dir.re>0), v=x=>ch.eval(c(x,0)).re-(3/x/x+1.2*Math.log(x)+79/1050*x*x);
  console.log('   sin accuracy vs 3/x²+6/5 log x+79/1050 x²+C:', Math.abs(v(0.1)-v(0.2)).toExponential(2)); }
