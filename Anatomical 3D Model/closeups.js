// Page switch between Explore Anatomy and Close-ups. Both pages share one 3D scene, so a switch only changes which controls show and which structures are on.
// Close-ups has no sex setting. The cycle focus needs the female pelvic organs, so on entering the page the body is switched to female behind the scenes
// (the saved sex in localStorage stays as it was), and leaving the page puts the earlier sex back.
// The address #closeups opens the Close-ups page directly.

const HASH = '#closeups', DEFAULT_FOCUS = 'chambers';
const INFO = {
  chambers: ['Heart: chambers and valves', 'The heart is cut open at the depth set below. The right atrium and ventricle (blue side) send blood to the lungs through the pulmonary valve. The left atrium and ventricle (red side) send it to the body through the aortic valve. The tricuspid and mitral valves sit between atrium and ventricle on each side, held by chordae tendineae and papillary muscles.'],
  cycle: ['Ovaries and uterus: the menstrual cycle', 'Move the day slider (day 1 to 28). The uterine lining sheds over days 1 to 5, regrows as a follicle matures in the ovary, ovulation releases the oocyte on day 14, and the corpus luteum keeps the lining thick in the luteal phase.'],
};

function init() {
  const $ = id => document.getElementById(id), body = document.body, info = $('closeinfo'), tabs = [...document.querySelectorAll('.pgtab')];
  const title0 = document.title;
  let page = 'explore', prevSex = null;
  const sexBtn = v => document.querySelector('#p-sex .b[data-v="' + v + '"]');
  const curSex = () => { const b = document.querySelector('#p-sex .b.on'); return b ? b.dataset.v : 'male'; };
  const store = v => { try { localStorage.setItem('anatomy-sex', v); } catch (e) { } };

  function showInfo(title, text) {
    info.textContent = '';
    if (!title) return;
    const b = document.createElement('b'); b.textContent = title; info.append(b, document.createTextNode(text || ''));
  }
  // the focus text follows the region engine's events, and the two older buttons (cycle) say theirs on click
  document.addEventListener('regionchange', e => {
    if (page !== 'close') return;
    const d = e.detail, v = d && d.view;
    if (v && v.blurb) showInfo(v.name, v.blurb);
    else if (d && d.key && INFO[d.key]) showInfo(...INFO[d.key]);
    else if (!d || !d.key) showInfo();
  });
  document.addEventListener('click', e => {
    if (page !== 'close') return;
    if (e.target.closest('[data-v="cycle"]')) showInfo(...INFO.cycle);
    else if (e.target.closest('#closepanel [data-r="reset"]')) showInfo();
  });
  // dragging the day slider also opens the cycle focus (part 2 clicks its button), so the cycle text follows the slider
  $('cycleday').addEventListener('input', () => { if (page === 'close') showInfo(...INFO.cycle); });

  function leaveViews() {
    const ex = document.querySelector('#exmode [data-m="assemble"]');
    if (body.classList.contains('exploded') && ex) ex.click();
    if (window.__expSet) window.__expSet(0);
    if (window.__regions) window.__regions.reset(false);
    $('oldreset').click();
  }

  function setPage(p, opts = {}) {
    if (p === page) return;
    leaveViews();
    page = p;
    const close = p === 'close';
    if (close) { prevSex = curSex(); if (prevSex !== 'female' && sexBtn('female')) { sexBtn('female').click(); store(prevSex); } }
    else if (prevSex) { if (curSex() !== prevSex && sexBtn(prevSex)) sexBtn(prevSex).click(); prevSex = null; }
    body.classList.toggle('page-close', close);
    tabs.forEach(t => { const on = t.dataset.pg === p; t.classList.toggle('on', on); t.setAttribute('aria-pressed', on); });
    document.title = close ? 'Human Anatomy · Close-ups' : title0;
    showInfo();
    if (window.__camHome) window.__camHome();
    if (close) { const first = document.querySelector('#closepanel [data-r="' + DEFAULT_FOCUS + '"]'); if (first && !opts.noFocus) setTimeout(() => first.click(), 60); }
    if (!opts.noHash) { try { history.replaceState(null, '', close ? HASH : location.pathname + location.search); } catch (e) { } }
    const live = $('live'); if (live) { live.textContent = ''; setTimeout(() => { live.textContent = close ? 'Close-ups page' : 'Explore Anatomy page'; }, 40); }
  }

  tabs.forEach(t => t.addEventListener('click', () => setPage(t.dataset.pg)));
  addEventListener('hashchange', () => setPage(location.hash === HASH ? 'close' : 'explore', { noHash: true }));
  window.__page = { set: setPage, get: () => page };
  if (location.hash === HASH) setPage('close', { noHash: true });
}

// the other modules finish later, so wait until the scene, the region engine and the controls this page drives all exist
const wait = setInterval(() => {
  if (window.__anat && window.__anat.ready && window.__regions && window.__camHome && window.__expSet && document.getElementById('oldreset') && document.getElementById('p-sex') && document.getElementById('closeinfo') && document.getElementById('cycleday')) { clearInterval(wait); init(); }
}, 150);
