// Browser stress test: every function × {graph, compare, complex, Δ cylinder, circle}; flags page errors and main-thread
// tasks over 300 ms. Serve a copy of index.html as page.html on :8765 (with data/), then: node stress.js [f1;;f2;;…] [verbose]
const {chromium} = require('/home/dashmir/.npm/_npx/e41f203b7505f1fb/node_modules/playwright');
const FNS = process.argv[2] ? process.argv[2].split(';;') : ['x+1', 'x^2', 'x^3', 'x - x^3', 'x/2', '2x', '-x', '1/x', 'log(x)', 'sqrt(x)', 'tan(x)', 'atan(x)', 'x + sin(x)', 'cosh(x) - 1',
  'exp(x) - 2', 'x^2 + 0.25', 'x^2 - 2', '3', '0', 'x', 'abs(x)', 'foo', 'x^', '', 'x + 1e-9', '1e6*x', 'sin(x)/x', 'x*exp(-x)', 'e^x', 'x^2+x', 'x - x^2', '2^x', '0.5^x', 'x+0.5*sin(x)', 'zeta(x)', 'zeta(x+2)', '1/zeta(x)', 'x - zeta(x) + 1.6'];
(async () => {
  const b = await chromium.launch({executablePath: process.env.HOME + '/.cache/ms-playwright/chromium-1234/chrome-linux64/chrome'});
  const p = await b.newPage({viewport: {width: 1440, height: 900}});
  let errs = []; p.on('pageerror', e => errs.push('PAGEERR ' + (e.stack || e.message).split('\n').slice(0, 3).join(' ').slice(0, 300))); p.on('console', m => { if (m.type() === 'error' && !/404/.test(m.text())) errs.push('CONSOLE ' + m.text().slice(0, 160)); });
  await p.goto('http://localhost:8765/page.html'); await p.waitForTimeout(800);
  await p.evaluate(() => { window.__lt = []; new PerformanceObserver(l => { for (const e of l.getEntries()) window.__lt.push(e.duration); }).observe({entryTypes: ['longtask']}); });
  for (const f of FNS) for (const tab of ['graph', 'compare', 'complex', 'cyl', 'circle']) {
    errs = []; await p.evaluate(() => { window.__lt = []; });
    const t0 = Date.now();
    await p.evaluate(([f, tab]) => {
      const q = s => document.querySelector(s);
      if (tab === 'graph' || tab === 'circle') q('#tabGraph').click(); else if (tab === 'compare') q('#tabCompare').click(); else { q('#tabExplore').click(); q('#tabComplex').click(); }
      const fx = q('#fx'); fx.value = f; fx.dispatchEvent(new KeyboardEvent('keydown', {key: 'Enter'}));
      if (tab === 'cyl') q('[data-bview=cyl]').click(); else if (tab === 'complex') q('[data-bview=orbit]').click();
      if (tab === 'circle') q('#vCircle').click(); else if (tab === 'graph') q('#vLadder').click();
    }, [f, tab]);
    await p.waitForTimeout(tab === 'cyl' || tab === 'complex' ? 1500 : 400);
    const ms = Date.now() - t0;
    const status = await p.evaluate(() => (document.querySelector('.status, #status, footer') || {}).innerText || '');
    const lt = await p.evaluate(() => Math.max(0, ...window.__lt)); const bad = errs.length || lt > 300;
    if (bad || process.argv[3]) console.log(`${bad ? '!!' : 'ok'} ${JSON.stringify(f).padEnd(16)} ${tab.padEnd(8)} longest task ${String(Math.round(lt)).padStart(5)}ms ${status.replace(/\s+/g, ' ').slice(0, 110)} ${errs.join(' | ')}`);
  }
  console.log('done'); await b.close();
})();
