// Language packs. Each folder under lang/ is one optional pack with an index.js that lists its own scripts.
// To add a pack, copy its folder here, add its folder name to PACKS and its menu entry to LANGS. To remove one, delete the name, the entry and the folder.
// The page works in English with no pack, because the page code only calls a pack through window.__zh, which this file defines before any pack loads.
// This file owns everything the packs used to repeat: the language switch, the saved choice, the styles for translated names, window.__zh
// and the loading of packs. A pack only registers its id, its font and its function tr() through window.__langRegister (see lang/es/names.js).
// The first pack loads with the page (the saved one, else the first in PACKS; none when the saved choice is English). Another pack loads on demand
// when it is chosen, and every translated name and interface text is relabelled in place, so switching never reloads the page.
// ADDONS are extra folders that load after the pack and work with any of them (latin = word origins). Remove the name and the folder to drop one.
(function () {
  const PACKS = ['zh-Hant', 'zh-Hans', 'es', 'la'], ADDONS = ['latin'], KEY = 'anatomy-lang', LEGACY_KEY = 'anatomy-zh-hant';
  // LANGS-BEGIN
  const LANGS = [
    { id: 'zh-Hant', label: 'Traditional Chinese', native: '繁體中文' },
    { id: 'en', label: 'English' },
    { id: 'zh-Hans', label: 'Simplified Chinese', native: '简体中文' },
    { id: 'es', label: 'Spanish', native: 'Español' },
    { id: 'la', label: 'Latin', native: 'Latina' },
  ];
  // LANGS-END
  const store = { get: k => { try { return localStorage.getItem(k); } catch (e) { return null; } }, set: (k, v) => { try { localStorage.setItem(k, v); } catch (e) { } } };

  // the saved choice: a pack id or 'en'. The old key 'anatomy-zh-hant' = 'off' still means English when nothing else is saved.
  let saved = store.get(KEY); if (saved === 'zh-Yue') { saved = 'zh-Hant'; store.set(KEY, saved); }
  let current = saved ? (PACKS.includes(saved) ? saved : 'en') : (store.get(LEGACY_KEY) === 'off' ? 'en' : PACKS[0]);

  const packs = {}, loadedSrc = new Set(), esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const active = () => (current !== 'en' && packs[current]) || null;
  const zh = en => { const p = active(); if (!en || !p) return null; if (!p.cache.has(en)) p.cache.set(en, p.tr(en)); return p.cache.get(en); };
  const roots = () => { const r = [document]; const st = document.querySelector('three-d-stage'); if (st && st.shadowRoot) r.push(st.shadowRoot); return r; };

  // window.__zh keeps one identity for the life of the page, because tree.js and other files keep a reference to it. Its methods follow the active pack.
  // tag() and set() record the English name in data-en, so relabel() can redraw the translated name when another pack is chosen.
  window.__zh = {
    get pack() { return current !== 'en' ? current : null; },
    zh,
    // html to place after a name that is built with innerHTML; the span stays empty (and hidden) when there is no translated name
    tag: en => ' <span class="zh" lang="' + (current !== 'en' ? current : '') + '" data-en="' + esc(en) + '">' + esc(zh(en) || '') + '</span>',
    // for an element whose text is set with textContent: the translated name is drawn by CSS and never enters textContent
    set: (el, en) => { el.dataset.en = en; const z = zh(en); if (z) { el.dataset.zh = z; el.lang = 'en'; } else delete el.dataset.zh; },
    get on() { return document.body.classList.contains('zh-on'); },
  };

  const style = document.createElement('style');
  const css = () => {
    const p = active(), f = p ? 'font-family:' + p.font + ';' : '', it = p && p.italic ? 'font-style:italic;' : '';
    return `.zh{display:none;margin-left:.4em;${it}${f}font-size:.94em;font-weight:400;letter-spacing:.02em;color:var(--color-neutral-700,#6b6458)}
  body.zh-on .zh{display:inline}
  body.zh-on .zh:empty{display:none}
  body.zh-on [data-zh]::after{content:" " attr(data-zh);${it}${f}font-weight:400;font-size:.94em;letter-spacing:.02em;opacity:.85}
  #tip[data-zh]::after{display:block;margin-top:2px}
  #langsw{position:fixed;right:24px;top:24px;z-index:5;display:flex;flex-direction:column;align-items:flex-end}
  body.present #langsw{display:none}
  #langsw .lbtn{display:flex;align-items:center;gap:8px;font:inherit;font-size:13px;color:var(--color-accent-700);background:color-mix(in oklab,var(--color-bg) 94%,transparent);border:1px solid var(--color-accent-500);border-radius:var(--radius-md,4px);padding:6px 10px;cursor:pointer;box-shadow:var(--shadow-sm)}
  #langsw .lbtn:hover,#langsw .lbtn[aria-expanded=true]{background:var(--color-accent-100)}
  #langsw .lbtn::after{content:"";width:6px;height:6px;border:solid currentColor;border-width:0 1.5px 1.5px 0;transform:rotate(45deg) translateY(-2px)}
  #langsw .lm{margin-top:4px;min-width:100%;background:var(--color-bg);border:1px solid var(--color-divider);border-radius:var(--radius-md,4px);box-shadow:var(--shadow-sm);overflow:hidden}
  #langsw .lm[hidden]{display:none}
  #langsw .lo{display:flex;align-items:baseline;gap:8px;width:100%;text-align:left;font:inherit;font-size:13px;white-space:nowrap;color:var(--color-accent-700);background:transparent;border:0;padding:7px 12px;cursor:pointer}
  #langsw .lo+.lo{border-top:1px solid var(--color-accent-200)}
  #langsw .lo:hover{background:var(--color-accent-100)}
  #langsw .lo.on{background:var(--color-accent-200);font-weight:600}
  #langsw .lo:focus-visible,#langsw .lbtn:focus-visible{outline:2px solid var(--color-accent-700);outline-offset:-2px}
  #langsw .lz{font-family:inherit;font-size:.94em}`;
  };
  document.head.appendChild(style);

  // redraw every translated name from the English name stored beside it
  function relabel() {
    const pk = current !== 'en' ? current : '';
    for (const r of roots()) {
      r.querySelectorAll('span.zh[data-en]').forEach(s => { s.textContent = zh(s.dataset.en) || ''; s.lang = pk; });
      r.querySelectorAll('[data-en]:not(span.zh)').forEach(e => { const z = zh(e.dataset.en); if (z) { e.dataset.zh = z; e.lang = 'en'; } else delete e.dataset.zh; });
    }
  }
  // the interface text (ui.js of each pack): packs that are off restore the English first, then the active pack translates
  function applyUi() {
    const all = Object.entries(window.__zhUiAll || {});
    all.filter(([id]) => id !== current).forEach(([, u]) => u.apply());
    all.filter(([id]) => id === current).forEach(([, u]) => u.apply());
    if (current === 'en') document.documentElement.lang = 'en';
  }
  let paint = () => { };
  function show() {
    style.textContent = css();
    document.body.classList.toggle('zh-on', current !== 'en');
    relabel(); applyUi(); paint();
    document.dispatchEvent(new CustomEvent('anatomy-langchange', { detail: { lang: current } }));
  }

  // packs call this once their names.js has run
  window.__langRegister = p => { p.cache = new Map(); packs[p.id] = p; if (p.id === current && document.body) show(); };
  // a pack's index.js lists its scripts here. While the page is parsing they are written in place, in order. After that they are added in order
  // and window.__langFilesDone resolves when all have run. A script that already ran (for example latin/compose.js) is not loaded twice.
  window.__langFiles = (base, files) => {
    const urls = files.map(f => new URL(base + f, document.baseURI).href).filter(u => !loadedSrc.has(u));
    urls.forEach(u => loadedSrc.add(u));
    if (document.readyState === 'loading') { urls.forEach(u => document.write('<script src="' + u + '"><\/script>')); window.__langFilesDone = Promise.resolve(); return; }
    window.__langFilesDone = Promise.all(urls.map(u => new Promise((ok, fail) => {
      const s = document.createElement('script'); s.src = u; s.async = false; s.onload = ok; s.onerror = () => { loadedSrc.delete(u); fail(new Error('could not load ' + u)); }; document.head.appendChild(s);
    })));
  };
  const base = document.currentScript.src.replace(/loader\.js(\?.*)?$/, '');
  const loading = {};
  const loadPack = id => loading[id] || (loading[id] = new Promise((ok, fail) => {
    const s = document.createElement('script'); s.src = base + id + '/index.js';
    s.onload = () => Promise.resolve(window.__langFilesDone).then(ok, fail); s.onerror = () => fail(new Error('could not load pack ' + id));
    document.head.appendChild(s);
  }).catch(e => { delete loading[id]; throw e; }));

  // first load, written in place so the pack is ready before the page scripts that follow
  if (current !== 'en') document.write('<script src="' + base + current + '/index.js"><\/script>');
  ADDONS.forEach(a => document.write('<script src="' + base + a + '/index.js"><\/script>'));

  let busy = false;
  async function choose(id) {
    if (busy || id === current) return;
    busy = true; box && box.setAttribute('aria-busy', 'true');
    try {
      if (id !== 'en' && !packs[id]) await loadPack(id);
      store.set(KEY, id); current = id; show();
    } catch (e) { console.warn(e.message); } finally { busy = false; box && box.removeAttribute('aria-busy'); paint(); }
  }

  // the language switch: a button that opens a radiogroup. Arrow keys, Home and End move between the languages, Enter or Space chooses one.
  let box = null;
  function build() {
    const lede = document.querySelector('.panel .lede'); if (!lede || box) return;
    box = document.createElement('div'); box.id = 'langsw';
    box.innerHTML = '<button type="button" class="lbtn" id="langbtn" aria-haspopup="true" aria-expanded="false" aria-label="Language"><span id="langcur"></span></button><div class="lm" id="langmenu" role="radiogroup" aria-label="Language" hidden>' +
      LANGS.map(l => '<button type="button" role="radio" class="lo" data-l="' + l.id + '" aria-checked="false" tabindex="-1"' + (l.planning ? ' disabled' : '') + '>' +
        '<span class="ln">' + l.label + '</span>' + (l.native ? '<span class="lz" lang="' + l.id + '">' + l.native + '</span>' : '') + '</button>').join('') + '</div>';
    const btn = box.querySelector('#langbtn'), menu = box.querySelector('#langmenu'), opts = () => [...box.querySelectorAll('.lo:not(:disabled)')];
    const setOpen = (v, focus) => { menu.hidden = !v; btn.setAttribute('aria-expanded', v); if (v && focus) (opts().find(o => o.dataset.l === current) || opts()[0]).focus(); };
    btn.addEventListener('click', () => setOpen(menu.hidden, true));
    btn.addEventListener('keydown', e => { if (e.key === 'ArrowDown' || e.key === 'ArrowUp') { e.preventDefault(); setOpen(true, true); } });
    document.addEventListener('click', e => { if (!box.contains(e.target)) setOpen(false); });
    document.addEventListener('keydown', e => { if (e.key === 'Escape' && !menu.hidden) { setOpen(false); btn.focus(); } });
    menu.addEventListener('keydown', e => {
      const o = opts(), i = o.indexOf(document.activeElement); if (i < 0) return;
      const to = { ArrowDown: i + 1, ArrowRight: i + 1, ArrowUp: i - 1, ArrowLeft: i - 1, Home: 0, End: o.length - 1 }[e.key];
      if (to === undefined) { if (e.key === 'Tab') setOpen(false); return; }
      e.preventDefault(); o[(to + o.length) % o.length].focus();
    });
    box.addEventListener('click', e => { const o = e.target.closest('.lo'); if (!o || o.disabled) return; choose(o.dataset.l).then(() => { setOpen(false); btn.focus(); }); });
    paint = () => { box.querySelectorAll('.lo').forEach(o => { const v = o.dataset.l === current; o.classList.toggle('on', v); o.setAttribute('aria-checked', v); if (v) box.querySelector('#langcur').textContent = o.querySelector('.ln').textContent; }); };
    paint(); document.body.appendChild(box);
  }
  const ready = () => { build(); if (active()) show(); else { style.textContent = css(); document.body.classList.toggle('zh-on', false); } };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', ready); else ready();
  window.__lang = { choose, get current() { return current; }, LANGS };
})();
