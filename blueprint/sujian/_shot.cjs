// 把 <目录>/<名字>.svg 截成 2 倍透明底 PNG（_make_assets.py 调用）
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
(async () => { const [dir, ...names] = process.argv.slice(2);
  const b = await chromium.launch(fs.existsSync('/usr/bin/google-chrome') ? { executablePath: '/usr/bin/google-chrome' } : {}); const p = await b.newPage({ deviceScaleFactor: 2 });
  for (const n of names) { await p.setContent(`<html><body style="margin:0;background:transparent">${fs.readFileSync(path.join(dir, n + '.svg'), 'utf8')}</body></html>`); await p.waitForTimeout(250);
    await p.locator('svg').screenshot({ path: path.join(dir, n + '.png'), omitBackground: true }); }
  await b.close(); })();
