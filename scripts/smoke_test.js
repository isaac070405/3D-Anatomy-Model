#!/usr/bin/env node
// Smoke test for the viewer: serves "Anatomical 3D Model/" on a local port, loads index.html in headless Chromium and checks that
//   1. the model finishes building with no page errors and no failed requests,
//   2. nothing is requested from another host except the Google Fonts the style sheet names (three.js is bundled in vendor/three/),
//   3. the part count of each system in the sidebar lists equals its row in the wiki/Home.md table, and that table adds up to its total,
//   4. every system has parts and the model holds meshes,
//   5. the language switch changes pack without reloading the page.
// Usage: node scripts/smoke_test.js        (needs: npm install playwright && npx playwright install chromium)
// Exit code 0 on success, 1 on any failed check.
const http = require('http'), fs = require('fs'), path = require('path');
const { chromium } = require('playwright');

const ROOT = path.join(__dirname, '..'), SITE = path.join(ROOT, 'Anatomical 3D Model');
const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.css': 'text/css', '.svg': 'image/svg+xml', '.png': 'image/png', '.ico': 'image/x-icon', '.glb': 'model/gltf-binary', '.webmanifest': 'application/manifest+json', '.txt': 'text/plain', '.bin': 'application/octet-stream' };
const server = http.createServer((req, res) => {
  const f = path.normalize(path.join(SITE, decodeURIComponent(req.url.split('?')[0]).replace(/\/$/, '/index.html')));
  if (!f.startsWith(SITE) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { res.writeHead(404); res.end('not found'); return; }
  res.writeHead(200, { 'content-type': TYPES[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(res);
});

const ALLOWED_HOSTS = ['fonts.googleapis.com', 'fonts.gstatic.com'];
// wiki/Home.md row name -> system key in SYS. The female reproductive row is counted from its own list in anatomy-part2.js, so it is not checked here.
const ROWS = { 'Skin': 'skin', 'Subcutaneous fat': 'fat', 'Skeletal': 'skeletal', 'Muscular': 'muscular', 'Circulatory': 'circulatory', 'Respiratory': 'respiratory', 'Digestive': 'digestive', 'Urinary': 'urinary',
  'Reproductive (male)': 'reproductive', 'Eye and ear': 'senses', 'Endocrine (thyroid, parathyroid, thymus)': 'endocrine', 'Nervous': 'nervous', 'Lymphatic': 'lymphatic' };
const fails = [], check = (ok, msg) => { console.log((ok ? 'ok    ' : 'FAIL  ') + msg); if (!ok) fails.push(msg); };

(async () => {
  await new Promise(r => server.listen(0, '127.0.0.1', r));
  const origin = 'http://127.0.0.1:' + server.address().port;
  const home = fs.readFileSync(path.join(ROOT, 'wiki', 'Home.md'), 'utf8');
  const docTotal = +(home.match(/\|\s*\*\*Total\*\*\s*\|\s*\*\*(\d+)\*\*/) || [])[1];
  const docRows = {}; for (const m of home.matchAll(/^\|\s*(?:\[([^\]]+)\]\([^)]*\)|([^|*\[]+?))\s*\|\s*(\d+)\s*\|$/gm)) docRows[(m[1] || m[2]).trim()] = +m[3];

  const browser = await chromium.launch();
  const page = await (await browser.newContext({ viewport: { width: 1200, height: 900 } })).newPage();
  const errors = [], external = [], failed = []; let navigations = 0;
  page.on('pageerror', e => errors.push(e.message));
  page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
  page.on('request', r => { if (!r.url().startsWith(origin) && !r.url().startsWith('data:') && !r.url().startsWith('blob:') && !ALLOWED_HOSTS.includes(new URL(r.url()).hostname)) external.push(r.url()); });
  page.on('requestfailed', r => failed.push(r.url()));
  page.on('framenavigated', f => { if (f === page.mainFrame()) navigations++; });
  try {
    await page.goto(origin + '/index.html');
    await page.waitForFunction(() => window.__anat && window.__anat.ready, null, { timeout: 120000 });
    await page.waitForTimeout(3000);

    check(errors.length === 0, 'no page or console errors' + (errors.length ? ': ' + errors.slice(0, 3).join(' | ') : ''));
    check(failed.length === 0, 'no failed requests' + (failed.length ? ': ' + failed.slice(0, 3).join(' | ') : ''));
    check(external.length === 0, 'no request leaves the local server (Google Fonts apart)' + (external.length ? ': ' + external.slice(0, 3).join(' | ') : ''));

    const m = await page.evaluate(async () => {
      const P = await import('./anatomy-part1.js'), per = P.SYS.map(s => [s.k, (s.parts || []).filter(p => p[0] !== '#').length]);
      let meshes = 0; window.__anat.model.traverse(o => { if (o.isMesh) meshes++; });
      return { per, meshes };
    });
    const byKey = Object.fromEntries(m.per);
    check(Number.isFinite(docTotal), 'wiki/Home.md has a total');
    check(Object.values(docRows).reduce((a, n) => a + n, 0) === docTotal, `the rows of the wiki/Home.md table add up to its total (${docTotal})`);
    for (const [row, key] of Object.entries(ROWS)) check(docRows[row] === byKey[key], `${row}: wiki/Home.md says ${docRows[row]}, the sidebar list has ${byKey[key]}`);
    check(m.per.every(([, n]) => n > 0), 'every system lists parts: ' + m.per.map(([k, n]) => k + ' ' + n).join(', '));
    check(m.meshes > 1000, `model holds ${m.meshes} meshes (more than 1000)`);

    // language switch: choose each pack in turn, the page must not navigate
    await page.getByRole('button').filter({ hasText: /Show all|顯示全部/ }).first().click().catch(() => { });
    const before = navigations;
    for (const id of ['es', 'zh-Hans', 'en']) {
      await page.evaluate(i => window.__lang.choose(i), id); await page.waitForTimeout(800);
      const s = await page.evaluate(() => ({ cur: window.__lang.current, pack: window.__zh.pack, on: document.body.classList.contains('zh-on'), sample: (document.querySelector('span.zh[data-en]') || {}).textContent }));
      check(s.cur === id && s.pack === (id === 'en' ? null : id) && s.on === (id !== 'en'), `language ${id}: pack ${s.pack}, labels ${s.on ? 'on' : 'off'}`);
      if (id !== 'en') check(!!s.sample, `language ${id}: a translated name is drawn (${s.sample})`);
    }
    check(navigations === before, 'switching language did not reload the page');
  } catch (e) { check(false, 'the run finished: ' + e.message); }
  await browser.close(); server.close();
  console.log(fails.length ? `\n${fails.length} check(s) failed` : '\nall checks passed');
  process.exit(fails.length ? 1 : 0);
})();
