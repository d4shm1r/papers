// usage: node shoot.js <url> <out.png> "<js to run>" <wait ms> [w] [h]
const {chromium} = require('/home/dashmir/.npm/_npx/e41f203b7505f1fb/node_modules/playwright');
(async () => {
  const [url, out, action, wait, w, h] = process.argv.slice(2);
  const b = await chromium.launch({executablePath: process.env.HOME + '/.cache/ms-playwright/chromium-1234/chrome-linux64/chrome', args: ['--allow-file-access-from-files']});
  const p = await b.newPage({viewport: {width: +(w || 1440), height: +(h || 900)}});
  const errs = []; p.on('pageerror', e => errs.push(e.message)); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  await p.goto(url); await p.waitForTimeout(800);
  if (action) await p.evaluate(action);
  await p.waitForTimeout(+(wait || 3000));
  await p.screenshot({path: out});
  console.log('errors:', errs.length ? errs.join(' | ') : 'none');
  await b.close();
})();
