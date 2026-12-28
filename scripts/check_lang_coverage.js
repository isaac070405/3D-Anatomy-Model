#!/usr/bin/env node
// Language pack coverage. Loads the viewer in headless Chromium, operates every control, collects the English interface strings and the
// structure labels of the model, then asks each pack to translate them.
//   - structure labels: every pack must translate all of them, apart from the known gaps in lang_coverage_baseline.json;
//   - interface strings: the ones seen on the page plus every line of every pack's ui.js. Every pack with a ui.js is reported; the packs
//     in UI_REQUIRED must translate all of them.
// Usage: node scripts/check_lang_coverage.js [--list] [--update-baseline]   (--list prints every untranslated string; needs playwright, as scripts/smoke_test.js)
// Exit code 0 when the required packs are complete, 1 otherwise.
const http = require('http'), fs = require('fs'), path = require('path');
const { chromium } = require('playwright');

const SITE = path.join(__dirname, '..', 'Anatomical 3D Model');
const UI_REQUIRED = ['zh-Hant', 'zh-Hans', 'es'];
const BASELINE = path.join(__dirname, 'lang_coverage_baseline.json');
// strings that stay as they are in every language (codes, colour values, units, key names)
const SAME = [/^#[0-9A-F]{6}$/i, /^[\W\d_]*$/, /^(C|T|L|S|CN)?\s?[IVX\d\/–-]+$/, /^(mm|cm|m|Esc|Enter|Tab|Ctrl|Shift)$/i];
const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.css': 'text/css', '.svg': 'image/svg+xml', '.png': 'image/png', '.glb': 'model/gltf-binary' };
const server = http.createServer((req, res) => {
  const f = path.normalize(path.join(SITE, decodeURIComponent(req.url.split('?')[0]).replace(/\/$/, '/index.html')));
  if (!f.startsWith(SITE) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { res.writeHead(404); res.end(); return; }
  res.writeHead(200, { 'content-type': TYPES[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(res);
});

// runs in the page before its scripts: record every text and tooltip that appears, in English mode
function record() {
  const seen = window.__seen = new Set(), ATTRS = ['placeholder', 'title', 'aria-label'];
  const skip = el => !el || el.closest('script,style,textarea,#langsw,.zh,[data-en],[data-zh],[lang]:not(html),.latin-card');
  const add = s => { s = (s || '').trim(); if (/[A-Za-z]{2}/.test(s)) seen.add(s); };
  const visit = n => {
    if (n.nodeType === 3) { const p = n.parentElement, next = p && n.nextSibling; if (!skip(p) && !(next && next.classList && next.classList.contains('zh'))) add(n.data); return; }
    if (n.nodeType === 1) { if (skip(n)) return; ATTRS.forEach(a => add(n.getAttribute(a))); if (n.shadowRoot) watch(n.shadowRoot); }
    n.childNodes.forEach(visit);
  };
  const watched = new Set();
  const watch = r => { if (watched.has(r)) return; watched.add(r); new MutationObserver(l => l.forEach(m => m.type === 'childList' ? m.addedNodes.forEach(visit) : visit(m.target))).observe(r, { subtree: true, childList: true, characterData: true, attributes: true, attributeFilter: ATTRS }); visit(r); };
  window.__scan = () => { watch(document.body); const st = document.querySelector('three-d-stage'); if (st && st.shadowRoot) watch(st.shadowRoot); };
}

// click every control once, again for the controls that each click reveals
async function operate() {
  const wait = ms => new Promise(r => setTimeout(r, ms)), done = new Set();
  const roots = () => [document, document.querySelector('three-d-stage')?.shadowRoot].filter(Boolean);
  const all = q => roots().flatMap(r => [...r.querySelectorAll(q)]);
  const key = e => [e.tagName, e.id, e.className, e.textContent.trim().slice(0, 60), e.getAttribute('aria-label')].join('|');
  for (let round = 0, fresh = true; fresh && round < 8; round++) {
    fresh = false;
    for (const e of all('button, summary, [role=button], [role=tab], input[type=checkbox], input[type=radio]')) {
      if (!e.isConnected || e.closest('#langsw') || done.has(key(e))) continue;
      done.add(key(e)); fresh = true; e.click(); await wait(60);
    }
    for (const e of all('select')) for (const o of [...e.options]) { e.value = o.value; e.dispatchEvent(new Event('change', { bubbles: true })); await wait(60); }
    for (const e of all('input[type=range]')) for (const v of [e.min || 0, e.max || 100]) { e.value = v; e.dispatchEvent(new Event('input', { bubbles: true })); await wait(60); }
    for (const e of all('input[type=search], input[type=text], input:not([type])')) for (const v of ['femur', 'zzzz', '']) { e.value = v; e.dispatchEvent(new Event('input', { bubbles: true })); await wait(150); }
  }
}

(async () => {
  await new Promise(r => server.listen(0, '127.0.0.1', r));
  const browser = await chromium.launch();
  const context = await browser.newContext({ viewport: { width: 1200, height: 900 } });
  await context.addInitScript(() => localStorage.setItem('anatomy-lang', 'en'));
  await context.addInitScript(record);
  // only the text matters here, and software rendering of the model is what takes the time, so the draw calls do nothing
  await context.addInitScript(() => [window.WebGLRenderingContext, window.WebGL2RenderingContext].forEach(C => C && ['drawArrays', 'drawElements', 'drawArraysInstanced', 'drawElementsInstanced'].forEach(f => { if (C.prototype[f]) C.prototype[f] = () => { }; })));
  const page = await context.newPage();
  page.on('dialog', d => d.dismiss());
  context.on('page', p => p !== page && p.close());
  await page.route('**/*', r => r.request().isNavigationRequest() && r.request().frame() === page.mainFrame() && !/\/(index\.html)?(\?.*)?$/.test(r.request().url()) ? r.abort() : r.continue());
  await page.goto('http://127.0.0.1:' + server.address().port + '/index.html');
  await page.waitForFunction(() => window.__anat && window.__anat.ready, null, { timeout: 120000 });
  await page.waitForTimeout(2000);
  await page.evaluate(() => window.__scan());
  await page.evaluate(operate);
  await page.waitForTimeout(1000);

  const { ui, labels, packs } = await page.evaluate(() => {
    const labels = new Set(); window.__anat.model.traverse(o => { if (o.isMesh && o.userData.label) labels.add(o.userData.label); });
    const own = ['Language', ...window.__lang.LANGS.flatMap(l => [l.label, l.native])];   // the language switch is not translated
    return { ui: [...window.__seen].filter(s => !own.includes(s)).sort(), labels: [...labels].sort(), packs: window.__lang.LANGS.map(l => l.id).filter(i => i !== 'en') };
  });
  const listed = fs.readdirSync(path.join(SITE, 'lang')).map(d => path.join(SITE, 'lang', d, 'ui.js')).filter(f => fs.existsSync(f))
    .flatMap(f => ((fs.readFileSync(f, 'utf8').match(/const TEXT = `([\s\S]*?)`;/) || [])[1] || '').split('\n').filter(l => l.includes('|')).map(l => l.slice(0, l.indexOf('|')).trim()));
  const interfaceStrings = [...new Set([...ui, ...listed])].filter(s => !SAME.some(re => re.test(s))).sort();
  const update = process.argv.includes('--update-baseline'), baseline = fs.existsSync(BASELINE) ? JSON.parse(fs.readFileSync(BASELINE, 'utf8')) : {}, next = {};
  console.log(`${labels.length} structure labels, ${interfaceStrings.length} interface strings\n`);

  let failed = 0;
  for (const id of packs) {
    await page.evaluate(i => window.__lang.choose(i), id);
    const m = await page.evaluate(([ui, labels, id]) => {
      const u = (window.__zhUiAll || {})[id];
      return { labels: labels.filter(s => !window.__zh.zh(s)), ui: u ? ui.filter(s => !u.tr(s)) : null };
    }, [interfaceStrings, labels, id]);
    if (m.labels.length) next[id] = m.labels;
    const added = m.labels.filter(s => !(baseline[id] || []).includes(s));
    const bad = (!update && added.length > 0) || (UI_REQUIRED.includes(id) && (!m.ui || m.ui.length > 0));
    if (bad) failed++;
    console.log(`${bad ? 'FAIL' : 'ok  '}  ${id}: ${m.labels.length} structure labels untranslated (${added.length} not in the baseline), ${m.ui ? m.ui.length + ' interface strings untranslated' : 'no interface text (ui.js)'}`);
    if (!process.argv.includes('--list')) added.slice(0, 10).forEach(s => console.log('      new\t' + JSON.stringify(s)));
    if (process.argv.includes('--list')) for (const [k, l] of [['label', m.labels], ['ui', m.ui || []]]) l.forEach(s => console.log(`      ${k}\t${JSON.stringify(s)}`));
  }
  if (update) fs.writeFileSync(BASELINE, JSON.stringify(next, null, 2) + '\n');
  await browser.close(); server.close();
  process.exit(failed ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
