// ζ against mpmath (30 digits): 418 points on −25 ≤ Re s ≤ 8, |Im s| ≤ 30, plus real points, the pole's neighbourhood and
// zeros on the critical line. Error relative to max(1, |ζ|). Reference values: data/zeta_ref.json.
const {ZETA} = require('./load.js');
const ref = JSON.parse(require('fs').readFileSync(__dirname + '/data/zeta_ref.json', 'utf8')); let worst = 0;
for (const [sr, si, zr, zi] of ref) { const o = [0, 0]; ZETA(sr, si, o); worst = Math.max(worst, Math.hypot(o[0] - zr, o[1] - zi) / Math.max(1, Math.hypot(zr, zi))); }
const o = [0, 0]; ZETA(0, 0, o);
console.log(worst < 1e-12 && o[0] === -0.5 ? 'ok' : 'FAIL', `ζ: ${ref.length} points, worst error ${worst.toExponential(2)}; ζ(0) = ${o[0]}`);
