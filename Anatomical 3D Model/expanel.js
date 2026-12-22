// Side panel for Explode anatomy mode. It lives inside the main panel, so the phone drawer in dock.js works unchanged.
// It drives explode.js through window.__explode and redraws on the 'explodelayout' event.

const NOTES = {
  bones: 'Support, protection, movement leverage and mineral store.',
  muscles: 'Contraction moves joints, holds posture and produces heat.',
  nerves: 'Receives, integrates and transmits signals.',
  arteries: 'Carry blood away from the heart.',
  veins: 'Return blood to the heart.',
  organs: 'Heart, airway, digestive, urinary, reproductive and other viscera.',
  lymph: 'Return tissue fluid and support immune defence.',
};

function init() {
  const X = window.__explode, st = X.st, $ = id => document.getElementById(id), panel = document.querySelector('.panel');
  const css = document.createElement('style');
  css.textContent = `
  #exsec{display:none}
  body.exploded #exsec{display:block}
  body.exploded .panel>*:not(.pgtabs):not(#exsec){display:none!important}
  body.exploded .panel{--color-bg:#10141d;--color-text:#e8eaf0;--color-divider:#2a303b;--color-neutral-700:#aab0ba;--color-accent-700:#e6e9ef;--color-accent-500:#3d4658;--color-accent-100:#1b2232;--color-accent-200:#2b3345;color:var(--color-text);color-scheme:dark}
  #exsec h1{margin:2px 0 8px}
  #exsec .lede{margin:0 0 12px}
  .exrow{display:grid;grid-template-columns:16px 1fr auto;gap:10px;align-items:start;padding:8px 0;border-top:1px solid var(--color-divider)}
  .exrow input{margin-top:2px}
  .exrow b{display:block;font-size:14px}
  .exrow small{display:block;font-size:11.5px;line-height:1.35;color:var(--color-neutral-700)}
  .exrow .n{font-size:12px;font-variant-numeric:tabular-nums;color:var(--color-neutral-700);margin-left:6px;font-weight:400}
  .exrow .b{font-size:11px;padding:3px 8px}
  #exsec .wide{width:100%;margin-top:8px}`;
  document.head.appendChild(css);
  const sec = document.createElement('div'); sec.id = 'exsec';
  sec.innerHTML = `<div class="kicker">Plate IV · Separated systems</div><h1>Exploded anatomy</h1>
    <p class="lede">Each column holds one system at its true height, so levels can be compared across systems.</p>
    <div class="sec"><h2>Systems shown</h2><div id="exlist"></div><button class="b wide" type="button" id="exall">Show all systems</button></div>
    <div class="sec"><div class="rowl"><span>Column spacing</span></div><input type="range" id="exgap" min="0.8" max="1.6" step="0.05" value="1" aria-label="Column spacing"></div>
    <div class="sec"><h2>Body</h2><div class="sx" id="exsex" role="group" aria-label="Sex of the body"><button class="b" type="button" data-v="male">Male</button><button class="b" type="button" data-v="female">Female</button></div>
      <label class="chk" style="display:flex;gap:8px;align-items:center;font-size:13px;cursor:pointer;margin-top:8px"><input type="checkbox" id="expriv"> Hide private parts</label></div>
    <button class="b wide" type="button" id="exback">← Assemble anatomy</button>
    <p class="disc">Counts are named structures in this model, not totals for the human body.</p>`;
  panel.appendChild(sec);

  function syncBody() {
    const cur = document.querySelector('#p-sex .b.on'), sex = cur ? cur.dataset.v : 'male';
    $('exsex').querySelectorAll('.b').forEach(b => { b.classList.toggle('on', b.dataset.v === sex); b.setAttribute('aria-pressed', b.dataset.v === sex); });
    $('expriv').checked = $('privhide').checked;
  }
  // rows are built once per region and then updated in place, so keyboard focus survives a click
  let built = '';
  function render() {
    const key = st.region + ':' + st.avail.map(c => c.k + c.count).join();
    if (key !== built) {
      built = key;
      $('exlist').innerHTML = st.avail.map(c => `<div class="exrow" data-k="${c.k}"><input type="checkbox" aria-label="${c.label}"><div><b><span style="color:${c.color}">${c.label}</span><span class="n">${c.count}</span></b><small>${NOTES[c.k]}</small></div><button class="b" type="button">Only</button></div>`).join('');
    }
    $('exlist').querySelectorAll('.exrow').forEach(r => {
      r.querySelector('input').checked = st.solo ? st.solo === r.dataset.k : !st.off.has(r.dataset.k);
      r.querySelector('button').classList.toggle('on', st.solo === r.dataset.k);
    });
    syncBody();
  }
  document.addEventListener('explodelayout', render);

  $('exlist').addEventListener('change', e => {
    const k = e.target.closest('.exrow').dataset.k, keys = st.avail.map(c => c.k);
    if (st.solo) { st.off = new Set(keys.filter(x => x !== st.solo)); st.solo = null; }
    if (e.target.checked) st.off.delete(k); else st.off.add(k);
    if (keys.every(x => st.off.has(x))) st.off.delete(k); // one column always stays
    X.layout();
  });
  $('exlist').addEventListener('click', e => { const b = e.target.closest('button'); if (!b) return; const k = b.closest('.exrow').dataset.k; st.solo = st.solo === k ? null : k; X.layout(); });
  $('exall').onclick = () => { st.off.clear(); st.solo = null; X.layout(); };
  $('exgap').addEventListener('input', e => { st.spread = +e.target.value; X.layout(); });
  $('exback').onclick = () => X.setMode('assemble');

  // sex and privacy are owned by the main panel; these controls press the originals, then lay the columns out again
  const relayout = () => setTimeout(() => { if (st.mode === 'explode') X.layout(); }, 30);
  $('exsex').addEventListener('click', e => { const b = e.target.closest('.b'); if (b) document.querySelector('#p-sex .b[data-v="' + b.dataset.v + '"]').click(); });
  $('p-sex').addEventListener('click', relayout);
  $('expriv').addEventListener('change', e => { $('privhide').checked = e.target.checked; $('privhide').dispatchEvent(new Event('change')); });
  $('privhide').addEventListener('change', relayout);
}

const wait = setInterval(() => {
  if (window.__explode && document.querySelector('.panel') && document.getElementById('p-sex') && document.getElementById('privhide')) { clearInterval(wait); init(); }
}, 150);
