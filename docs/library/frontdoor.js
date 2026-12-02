// The front door of The Library. A visit with no book, room or view in the address starts here instead of at one
// book: the three reading rooms, a few books to begin with, the book last read in this browser, and the ways in
// (catalogue, tours). It is a sheet over the room, which goes on loading behind it; closing it leaves the room as it
// always was, with LJS 51 on the table. Everything listed comes from the shelf's own files (books/index.json,
// books/writeups.json, books/align/index.json, tours.json); nothing is described here that they do not say.
const params = new URLSearchParams(location.search);
const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const get = f => fetch(new URL(f, import.meta.url)).then(r => r.ok ? r.json() : []).catch(() => []);
const LAST = 'library.last';
const bookId = /^[a-z0-9_-]{1,64}$/.test(params.get('book') || '') ? params.get('book') : null;
const direct = bookId || params.has('room') || params.has('view') || params.has('tour') || params.has('embed') || params.has('open')
  || location.hash.length > 1;

const style = document.createElement('style');
style.textContent = `
  #homeBtn { display:block; margin:0 0 2px; padding:0; border:0; background:none; color:var(--accent); font-size:11.5px; letter-spacing:.14em;
    text-transform:uppercase; cursor:pointer; } #homeBtn:hover { background:none; text-decoration:underline; }
  #frontdoor { position:fixed; inset:0; z-index:40; display:grid; place-items:center; padding:18px; background:rgba(12,9,6,.78); }
  #frontdoor[hidden] { display:none; }
  #frontdoor.opening { cursor:progress; }
  #frontdoor.opening .fd { opacity:.25; pointer-events:none; transition:opacity .3s ease; }
  #frontdoor .opening-note { position:fixed; inset:0; display:none; place-items:center; color:#cbbf9f; font-size:16px; letter-spacing:.04em; pointer-events:none; }
  #frontdoor.opening .opening-note { display:grid; }
  #frontdoor .fd { width:min(60rem, 100%); max-height:100%; overflow:auto; overscroll-behavior:contain; padding:22px 26px 20px;
    background:var(--panel-solid); border:1px solid var(--line); border-radius:18px; box-shadow:var(--shadow); }
  #frontdoor h2 { margin:0; font-size:30px; font-weight:600; letter-spacing:.01em; }
  #frontdoor .lede { margin:6px 0 0; color:#cbbf9f; font-size:15px; max-width:44rem; }
  #frontdoor h3 { margin:20px 0 8px; font-size:12px; font-weight:600; letter-spacing:.14em; text-transform:uppercase; color:var(--dim); }
  #frontdoor .fdgrid { display:grid; grid-template-columns:repeat(auto-fill, minmax(16rem, 1fr)); gap:10px; }
  #frontdoor a.card, #frontdoor button.card { display:flex; gap:11px; align-items:stretch; text-align:left; white-space:normal; padding:11px 13px;
    border:1px solid var(--line); border-radius:12px; background:rgba(239,230,212,.05); color:var(--ink); text-decoration:none; font-size:14px; }
  #frontdoor .card:hover { background:rgba(239,230,212,.11); border-color:rgba(217,166,90,.55); color:var(--ink); }
  #frontdoor .spine { flex:none; width:9px; border-radius:3px; background:var(--c, #6a4a2c); box-shadow:inset 0 0 0 1px rgba(0,0,0,.25); }
  #frontdoor .card b { display:block; font-weight:600; font-size:14.5px; line-height:1.25; }
  #frontdoor .card small { display:block; margin-top:3px; color:var(--dim); font-size:12.5px; line-height:1.35; }
  #frontdoor .tag { display:inline-block; margin-top:5px; padding:0 7px; border:1px solid rgba(217,166,90,.5); border-radius:999px; color:var(--accent); font-size:11.5px; }
  #frontdoor .ways { display:flex; flex-wrap:wrap; gap:8px; margin-top:20px; }
  #frontdoor .ways button { font-size:14px; padding:8px 14px; }
  #frontdoor .ways .go { color:var(--accent-ink); background:var(--accent); border-color:var(--accent); font-weight:600; }
  #frontdoor .foot { margin:14px 0 0; color:var(--dim); font-size:12.5px; }
  @media (max-width:760px) { #frontdoor { padding:8px; } #frontdoor .fd { padding:16px 15px; } #frontdoor h2 { font-size:24px; } }
`;
document.head.append(style);

const HERE = ['mogila', 'sultanhasan'].includes(params.get('room')) ? params.get('room') : '';
const ROOMS = [
  { name: 'Damascus · the Ẓāhirīya Library', when: 'as it stood about 1900', note: 'The room around the table: glazed cases, a prayer niche, the lent books nearest the table.', room: '' },
  { name: 'Kraków · the Mogiła abbey library', when: 'a Gothic library, from a 3D scan', note: 'A long vaulted room; the books stand on its low case.', room: 'mogila' },
  { name: 'Cairo · the Sultan Hasan complex', when: 'fourteenth century', note: 'The great court and its iwans, to walk through.', room: 'sultanhasan' },
].map(r => ({ ...r, here: r.room === HERE, href: r.room ? `index.html?room=${r.room}` : 'index.html' }));

let box = null;
async function build() {
  const [shelf, stacks, aligned, tours] = await Promise.all([get('books/index.json'), get('books/writeups.json'), get('books/align/index.json'), get('tours.json')]);
  const byId = new Map([...stacks, ...shelf].map(b => [b.id, b]));
  const hasDecipher = b => aligned.includes(b.slug || b.id);
  const url = id => { const u = new URL(id === 'ljs51' ? 'index.html' : `index.html?book=${id}`, location.href); if (HERE) u.searchParams.set('room', HERE); u.searchParams.set('view', 'book'); return u.href; };
  const card = b => `<a class="card" href="${esc(url(b.id))}"><span class="spine" style="--c:${esc(b.spine?.color || '#6a4a2c')}"></span><span>
      <b>${esc(b.shortTitle || b.title)}</b><small>${esc([b.date, b.place].filter(Boolean).join(' · '))}</small>
      <small>${esc(b.outcome || '')}</small>${hasDecipher(b) ? '<span class="tag">Decipher at the table</span>' : ''}</span></a>`;
  // books to begin with: the first tour's stops (the collection's own choice)
  const first = (tours.find(t => t.id === 'first-visit') || tours[0])?.stops || [];
  const start = first.map(id => byId.get(id)).filter(Boolean).slice(0, 6);
  let last = null;
  try { const l = JSON.parse(localStorage.getItem(LAST) || 'null'); if (l && byId.has(l.id)) last = byId.get(l.id); } catch { /* no storage */ }
  const total = new Set([...shelf, ...stacks].map(b => b.slug || b.id)).size;
  box = document.createElement('div'); box.id = 'frontdoor'; box.setAttribute('role', 'dialog'); box.setAttribute('aria-modal', 'true'); box.setAttribute('aria-labelledby', 'fdTitle');
  box.innerHTML = `<div class="fd">
    <h2 id="fdTitle">The Library</h2>
    <p class="lede">${total} books from the Cyphersolver write-ups, bound from their manuscript images and read at a table in reconstructed reading rooms.
      ${aligned.length} of them can be deciphered at the table: the key under each sign, the reading beneath.</p>
    ${last ? `<h3>Continue reading</h3><div class="fdgrid">${card(last)}</div>` : ''}
    <h3>Books to begin with</h3><div class="fdgrid">${start.map(card).join('')}</div>
    <h3>Reading rooms</h3><div class="fdgrid">${ROOMS.map(r => r.here
      ? `<button type="button" class="card" data-close><span class="spine" style="--c:#8a6a3a"></span><span><b>${esc(r.name)}</b><small>${esc(r.when)}</small><small>${esc(r.note)}</small></span></button>`
      : `<a class="card" href="${esc(r.href)}"><span class="spine" style="--c:#56606a"></span><span><b>${esc(r.name)}</b><small>${esc(r.when)}</small><small>${esc(r.note)}</small></span></a>`).join('')}</div>
    <div class="ways"><button type="button" class="go" data-close>Enter the reading room</button>
      <button type="button" data-do="catalogueBtn">Browse the catalogue</button>
      <button type="button" data-do="toursBtn">Take a guided tour</button>
      <a class="card" style="padding:8px 14px" href="../writeups.html">All write-ups</a></div>
    <p class="foot">The rooms are reconstructions; the Ẓāhirīya and Sultan Hasan are places of burial and prayer. Images are credited on each book.</p>
  </div><div class="opening-note" aria-live="polite">Opening…</div>`;
  box.addEventListener('click', e => {
    const a = e.target.closest('a[href]');   // a book or a room: say it is coming, at once
    if (a && e.button === 0 && !e.metaKey && !e.ctrlKey && !e.shiftKey && !e.altKey) { box.classList.add('opening'); return; }
    const d = e.target.closest('[data-do]');
    if (d) { close(); const b = document.getElementById(d.dataset.do); if (b && !b.hidden) b.click(); return; }
    if (e.target.closest('[data-close]') || e.target === box) close();
  });
  box.addEventListener('keydown', e => { if (e.key === 'Escape') { e.stopPropagation(); close(); } e.stopPropagation(); }, true);
  document.body.append(box);
}
let opener = null;
async function open() {
  if (!box) await build();
  box.classList.remove('opening');
  opener = document.activeElement;
  box.hidden = false; box.querySelector('.go')?.focus({ preventScroll: true }); box.querySelector('.fd').scrollTop = 0;
}
function close() { if (box) box.hidden = true; opener?.focus?.(); }

// the way back: "The Library" above the book's title
const h1 = document.getElementById('bookTitle');
if (h1 && !params.has('embed')) {
  const b = document.createElement('button'); b.id = 'homeBtn'; b.type = 'button'; b.textContent = 'The Library'; b.title = 'The front door: rooms, books to begin with, the catalogue';
  b.onclick = open; h1.parentElement.before(b);
}
addEventListener('pageshow', e => { if (e.persisted) box?.classList.remove('opening'); });
if (!direct) open();
else if (!params.has('embed')) { try { localStorage.setItem(LAST, JSON.stringify({ id: bookId || 'ljs51', t: Date.now() })); } catch { /* no storage */ } }
