// Load the app's cores into Node: the shared ζ block, then the real core (Core) and the complex core (CCore).
const h = require('fs').readFileSync(__dirname + '/index.html', 'utf8');
const block = (a, b) => h.split(a)[1].split(b)[0];
const Z = block('/*ZETA-START*/', '/*ZETA-END*/');
module.exports = {
  Core: new Function(Z + block('/*CORE-START*/', '/*CORE-END*/') + ';return Core;')(),
  CCore: new Function(Z + block('/*CCORE-START*/', '/*CCORE-END*/') + ';return CCore;')(),
  ZETA: new Function(Z + ';return ZETA;')(),
};
