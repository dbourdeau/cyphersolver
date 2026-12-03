// The reading room's catalogue: every book in books/index.json, searchable and filtered by century and outcome.
// A book that stands on this room's shelf is fetched from it (the camera goes to its bay and it is taken down);
// any other opens directly. It is a page dialog, not furniture, so it adds nothing to the rooms themselves.
// Language, cipher type and outcome method come from books/facets.json (the build reads them from each target's
// profile.json); "Decipher at the table" from books/align/index.json. Each entry has a link that opens that book.
// "In the texts" also looks through every book's readings and translations (books/fulltext.json, written by the
// build from each write-up's Full texts; fetched only when first asked for) and lists the lines that hold the words;
// a line opens its book at that line in Read along (reading.js picks it up from sessionStorage 'library-find').
const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const century = d => { const m = String(d).match(/\b(1[0-9]{3})\b/); return m ? Math.floor(+m[1] / 100) + 1 : null; };
const getJSON = (f, empty) => fetch(new URL(f, import.meta.url)).then(r => r.ok ? r.json() : empty).catch(() => empty);
const facetsP = getJSON('books/facets.json', { methods: {}, books: {} });
const alignedP = getJSON('books/align/index.json', []);
const ordinal = n => `${n}${n % 10 === 1 && n !== 11 ? 'st' : n % 10 === 2 && n !== 12 ? 'nd' : n % 10 === 3 && n !== 13 ? 'rd' : 'th'} century`;

export function addCatalogue({ list, button, onShelf, fetchFromShelf, open, current, quiet = false }) {
  const dlg = document.createElement('dialog');
  dlg.id = 'catalogue';
  dlg.setAttribute('aria-label', 'Catalogue of the reading room');
  const cents = [...new Set(list.map(b => century(b.date)).filter(Boolean))].sort((a, b) => a - b);
  dlg.innerHTML = `
    <form method="dialog" class="cat-head">
      <h2>Catalogue <small>${list.length} books · ${list.filter(b => b.gen).length} in the closed stacks</small></h2>
      <button value="close" aria-label="Close the catalogue">×</button>
    </form>
    <div class="cat-filters">
      <input type="search" id="catQ" placeholder="Search title, place, shelfmark" aria-label="Search the catalogue">
      <select id="catC" aria-label="Century"><option value="">All centuries</option>${cents.map(c => `<option value="${c}">${ordinal(c)}</option>`).join('')}</select>
      <select id="catK" aria-label="Outcome"><option value="">All books</option><option value="solved">Deciphered</option><option value="unsolved">Not yet deciphered</option><option value="special">Special collections</option><option value="stacks">From the stacks</option></select>
      <select id="catL2" aria-label="Language"><option value="">All languages</option></select>
      <select id="catT" aria-label="Cipher type"><option value="">All cipher types</option></select>
      <select id="catM" aria-label="How it was deciphered"><option value="">Any outcome method</option></select>
      <label class="cat-chk"><input type="checkbox" id="catD"> Decipher at the table</label>
      <label class="cat-chk" title="Look for the words in every book's readings and translations, not only in the catalogue"><input type="checkbox" id="catX"> In the texts</label>
      <select id="catS" aria-label="Order"><option value="">Shelf order</option><option value="new">Newest write-ups first</option><option value="date">By date of the document</option></select>
    </div>
    <p class="cat-count" id="catN" role="status"></p>
    <ul class="cat-list" id="catL"></ul>`;
  const css = document.createElement('style');
  css.textContent = `
    #catalogue { width: min(46rem, 94vw); max-height: 86vh; padding: 0; border: 1px solid rgba(239,230,212,.22); border-radius: 10px;
      background: #1a1612; color: #efe6d4; font: 14px/1.4 "Iowan Old Style","Palatino Linotype",Palatino,Georgia,serif; }
    #catalogue::backdrop { background: rgba(10,8,6,.55); }
    #catalogue .cat-head { display: flex; align-items: center; justify-content: space-between; padding: 12px 16px 4px; margin: 0; }
    #catalogue h2 { font-size: 18px; margin: 0; } #catalogue h2 small { color: #a99f8c; font-weight: 400; font-size: 13px; margin-left: 6px; }
    #catalogue .cat-head button { font-size: 20px; line-height: 1; padding: 2px 9px; }
    #catalogue .cat-filters { display: flex; gap: 8px; padding: 6px 16px; flex-wrap: wrap; }
    #catalogue input, #catalogue select { font: inherit; font-size: 13px; color: #efe6d4; background: rgba(239,230,212,.07);
      border: 1px solid rgba(239,230,212,.2); border-radius: 6px; padding: 5px 8px; }
    #catalogue input[type=search] { flex: 1 1 14rem; } #catalogue select option { background: #1a1612; }
    #catalogue .cat-chk { display: inline-flex; align-items: center; gap: 5px; font-size: 13px; color: #cfc4ad; white-space: nowrap; }
    #catalogue .cat-chk input { accent-color: #d9a65a; margin: 0; }
    #catalogue li .f { color: #8f8673; font-size: 12px; }
    #catalogue li.th-head { display: block; color: #d9a65a; font-size: 12.5px; border-top: 0; padding: 6px 8px 2px; }
    #catalogue li.th { display: block; } #catalogue li.th .t { display: block; margin-bottom: 3px; }
    #catalogue li.th button.hit { display: block; width: 100%; text-align: left; font: inherit; font-size: 13px; line-height: 1.45; color: #e6dcc8;
      background: rgba(239,230,212,.04); border: 1px solid transparent; border-radius: 6px; padding: 4px 8px; margin: 2px 0; cursor: pointer; }
    #catalogue li.th button.hit:hover, #catalogue li.th button.hit:focus-visible { border-color: rgba(217,166,90,.55); background: rgba(217,166,90,.08); }
    #catalogue li.th button.hit small { color: #8f8673; margin-right: 6px; } #catalogue li.th mark { background: rgba(217,166,90,.35); color: #fff4df; border-radius: 2px; padding: 0 1px; }
    #catalogue li.th .more { color: #8f8673; font-size: 12px; padding-left: 8px; }
    #catalogue li .acts .lnk { font-size: 12px; padding: 2px 6px; background: none; border: 1px solid rgba(239,230,212,.18); color: #cfc4ad; border-radius: 5px; cursor: pointer; }
    #catalogue li .acts .lnk:hover { color: #efe6d4; border-color: rgba(217,166,90,.5); }
    #catalogue .cat-count { margin: 2px 16px 6px; color: #a99f8c; font-size: 12.5px; }
    #catalogue .cat-list { list-style: none; margin: 0; padding: 0 8px 12px; overflow-y: auto; max-height: calc(86vh - 140px); }
    #catalogue li { display: grid; grid-template-columns: 1fr auto; gap: 2px 12px; padding: 8px; border-top: 1px solid rgba(239,230,212,.08); }
    #catalogue li .t { font-weight: 600; } #catalogue li .m { color: #a99f8c; font-size: 12.5px; }
    #catalogue li .o { font-size: 12.5px; color: #b8c7a6; } #catalogue li .o.open { color: #c9a0a0; }
    #catalogue li .acts { grid-row: 1 / span 4; grid-column: 2; display: flex; flex-direction: column; gap: 4px; align-items: stretch; justify-content: center; }
    #catalogue li .acts a { color: #d9a65a; font-size: 12.5px; text-align: center; }
    #catalogue li[aria-current="true"] { background: rgba(217,166,90,.08); }
    .callslip { position: fixed; left: 50%; top: 50%; z-index: 60; width: min(23rem, 88vw); transform: translate(-50%, -40%) rotate(-1.5deg);
      opacity: 0; transition: opacity .35s, transform .45s; background: #efe6d2; color: #2a2016; padding: 14px 16px 12px; border-radius: 3px;
      box-shadow: 0 10px 30px rgba(0,0,0,.45); font: 14px/1.35 "Courier New", ui-monospace, monospace; }
    .callslip.in { opacity: 1; transform: translate(-50%, -50%) rotate(-1.5deg); }
    .callslip .cs-h { font: italic 600 13px/1.2 "Iowan Old Style","Palatino Linotype",Palatino,Georgia,serif; border-bottom: 1px solid #b9a98a; padding-bottom: 6px; margin-bottom: 8px; }
    .callslip dl { display: grid; grid-template-columns: 6.5em 1fr; gap: 3px 8px; margin: 0; } .callslip dt { color: #7a6a52; } .callslip dd { margin: 0; }
    .callslip .cs-stamp { position: absolute; right: 14px; bottom: 10px; border: 2px solid #8a2f22; color: #8a2f22; padding: 2px 8px; font: 700 13px/1 system-ui, sans-serif;
      letter-spacing: .12em; text-transform: uppercase; transform: rotate(-9deg) scale(1.6); opacity: 0; transition: opacity .2s, transform .25s; }
    .callslip.stamped .cs-stamp { opacity: .85; transform: rotate(-9deg) scale(1); }
    #catalogue .tag { font-style: normal; font-weight: 400; font-size: 11px; color: #d9a65a; border: 1px solid rgba(217,166,90,.4);
      border-radius: 4px; padding: 0 4px; margin-left: 4px; vertical-align: 1px; } #catalogue .tag.new { color: #b8c7a6; border-color: rgba(184,199,166,.4); }
    #catalogue .tag.letter { color: #cfc4ad; border-color: rgba(207,196,173,.35); }
    #catalogue { border-radius: 14px; box-shadow: 0 18px 50px rgba(0,0,0,.5); }
    #catalogue li { border-radius: 8px; } #catalogue li:hover { background: rgba(239,230,212,.04); }
    @media (max-width: 760px) {
      #catalogue { width: 100vw; max-width: 100vw; max-height: 88dvh; margin: auto 0 0; border-radius: 16px 16px 0 0; padding-bottom: env(safe-area-inset-bottom); }
      #catalogue .cat-filters { display: grid; grid-template-columns: 1fr 1fr; gap: 6px; }
      #catalogue .cat-filters #catQ { grid-column: 1 / -1; } #catalogue .cat-filters select { min-width: 0; width: 100%; }
      #catalogue .cat-list { max-height: calc(88dvh - 230px); }
      #catalogue li { grid-template-columns: 1fr; } #catalogue li .acts { grid-row: auto; grid-column: 1; flex-direction: row; flex-wrap: wrap; }
    }`;
  document.head.append(css);
  document.body.append(dlg);
  const q = dlg.querySelector('#catQ'), cSel = dlg.querySelector('#catC'), kSel = dlg.querySelector('#catK'), sSel = dlg.querySelector('#catS');
  const lSel = dlg.querySelector('#catL2'), tSel = dlg.querySelector('#catT'), mSel = dlg.querySelector('#catM'), dChk = dlg.querySelector('#catD');
  const xChk = dlg.querySelector('#catX');
  // ---- the words of the texts: loaded once, each line also kept folded (no accents, no case, no [ ]) for matching
  const fold = s => s.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().replace(/[\[\]]/g, '').replace(/\s+/g, ' ');
  let TEXTS = null, textsP = null;
  const loadTexts = () => textsP ??= getJSON('books/fulltext.json', {}).then(d => {
    TEXTS = [];
    for (const [slug, docs] of Object.entries(d)) for (const [title, parts] of docs) for (const [kind, part, lines] of parts)
      lines.forEach((l, i) => { if (l.trim()) TEXTS.push([slug, title, kind, part, i, l, fold(l)]); });
    return TEXTS;
  });
  // the match marked in the line as written: each written character's folded form, so [ ] and accents still line up
  const markIn = (line, fq) => {
    let f = '', at = [];
    for (let i = 0; i < line.length; i++) { const c = fold(line[i]); f += c; for (let k = 0; k < c.length; k++) at.push(i); }
    const j = f.indexOf(fq); if (j < 0) return esc(line);
    const a = at[j], z = (at[j + fq.length - 1] ?? line.length - 1) + 1;
    return esc(line.slice(0, a)) + '<mark>' + esc(line.slice(a, z)) + '</mark>' + esc(line.slice(z));
  };
  // the words as a phrase that starts a word (so "malta" is not found inside a run-on string of letters)
  const atWord = (f, fq) => { for (let i = f.indexOf(fq); i >= 0; i = f.indexOf(fq, i + 1)) if (!i || !/[a-z0-9]/.test(f[i - 1])) return true; return false; };
  const clip = (line, fq) => {             // a long line cut down around the match
    if (line.length <= 220) return markIn(line, fq);
    const j = Math.max(0, fold(line).indexOf(fq) - 80);
    const s = line.slice(j, j + 220);
    return (j ? '… ' : '') + markIn(s, fq) + (j + 220 < line.length ? ' …' : '');
  };
  // the facets: [languages, cipher types, method key] per write-up slug; filled in when the two files arrive
  let F = {}, METHODS = {}, ALIGNED = new Set();
  const facet = b => F[b.slug || b.id] || [[], [], ''];
  const hasDecipher = b => ALIGNED.has(b.slug || b.id);
  const fill = (sel, counts, label = x => x) => {
    const opts = [...counts].filter(([, n]) => n > 0).sort((a, b) => b[1] - a[1] || String(a[0]).localeCompare(b[0]));
    sel.insertAdjacentHTML('beforeend', opts.map(([v, n]) => `<option value="${esc(v)}">${esc(label(v))} (${n})</option>`).join(''));
  };
  const facetsReady = Promise.all([facetsP, alignedP]).then(([f, a]) => {
    F = f.books || {}; METHODS = f.methods || {}; ALIGNED = new Set(a);
    const count = pick => { const m = new Map(); for (const b of list) for (const v of [].concat(pick(facet(b)))) if (v) m.set(v, (m.get(v) || 0) + 1); return m; };
    fill(lSel, count(x => x[0]));
    fill(tSel, count(x => x[1]), t => t[0].toUpperCase() + t.slice(1));
    fill(mSel, count(x => x[2]), k => { const l = METHODS[k] || k; return l[0].toUpperCase() + l.slice(1); });
    dChk.parentElement.lastChild.textContent = ` Decipher at the table (${list.filter(hasDecipher).length})`;
  });
  // a link that opens the book on the table in the Ẓāhirīya room, for sharing
  const bookLink = b => { const u = new URL(b.id === 'ljs51' ? 'index.html' : `index.html?book=${encodeURIComponent(b.id)}`, import.meta.url); u.searchParams.set('view', 'book'); return u.href; };
  // new acquisitions: written up within 30 days of the newest book's write-up
  const newest = list.map(b => b.added).filter(Boolean).sort().at(-1);
  const isNew = b => b.added && newest && (Date.parse(newest) - Date.parse(b.added)) / 864e5 <= 30;
  const year = b => { const m = String(b.date).match(/(1[0-9]{3})/); return m ? +m[1] : 9999; };
  const ul = dlg.querySelector('#catL'), n = dlg.querySelector('#catN');
  function render() {
    const words = q.value.toLowerCase().split(/\s+/).filter(Boolean);
    const shown = list.filter(b => passes(b) && (() => { const [langs, types, mk] = facet(b);
      const hay = [b.title, b.shortTitle, b.place, b.shelf, b.date, b.outcome, ...langs, ...types, METHODS[mk] || ''].join(' ').toLowerCase();
      return words.every(w => hay.includes(w)); })());
    function passes(b) {   // the filters, without the words
      if (cSel.value && century(b.date) !== +cSel.value) return false;
      if (kSel.value === 'special' ? !b.special : kSel.value === 'stacks' ? onShelf(b.id) : kSel.value && (b.kind || 'solved') !== kSel.value) return false;
      const [langs, types, mk] = facet(b);
      if (lSel.value && !langs.includes(lSel.value)) return false;
      if (tSel.value && !types.includes(tSel.value)) return false;
      if (mSel.value && mk !== mSel.value) return false;
      if (dChk.checked && !hasDecipher(b)) return false;
      return true;
    }
    if (sSel.value === 'new') shown.sort((a, b) => (b.added || '').localeCompare(a.added || ''));
    if (sSel.value === 'date') shown.sort((a, b) => year(a) - year(b));
    n.textContent = `${shown.length} of ${list.length}`;
    // in the texts: lines of the readings and translations holding the words (as one phrase), in the books the
    // filters leave, grouped by book, four lines a book
    let hits = '';
    const fq = fold(q.value.trim());
    if (xChk.checked && fq.length >= 3) {
      if (!TEXTS) { hits = '<li class="th-head">Loading the readings and translations…</li>'; loadTexts().then(() => { if (dlg.open) render(); }); }
      else {
        const filtered = list.filter(b => passes(b));
        const bySlug = new Map(filtered.filter(b => b.slug || b.id).map(b => [b.slug || b.id, b]));
        const groups = new Map(); let total = 0;
        for (const t of TEXTS) if (bySlug.has(t[0]) && atWord(t[6], fq)) { total++; (groups.get(t[0]) || groups.set(t[0], []).get(t[0])).push(t); }
        hits = `<li class="th-head">In the texts: ${total ? `${total} line${total === 1 ? '' : 's'} in ${groups.size} book${groups.size === 1 ? '' : 's'}` : 'no line of a reading or translation holds these words'}</li>` +
          [...groups].slice(0, 60).map(([slug, ts]) => { const b = bySlug.get(slug); return `<li class="th"><span class="t">${esc(b.title)}</span>` +
            ts.slice(0, 4).map(t => `<button type="button" class="hit" data-find="${esc(JSON.stringify({ id: b.id, slug, title: t[1], kind: t[2], part: t[3], line: t[4], q: q.value.trim() }))}"><small>${esc(t[2])}, line ${t[4] + 1}</small>${clip(t[5], fq)}</button>`).join('') +
            (ts.length > 4 ? `<span class="more">and ${ts.length - 4} more line${ts.length - 4 === 1 ? '' : 's'} in this book</span>` : '') + '</li>'; }).join('') +
          (groups.size > 60 ? `<li class="th-head">… and ${groups.size - 60} more books; add words to narrow it</li>` : '');
      }
    }
    ul.innerHTML = hits + shown.map(b => {
      const here = onShelf(b.id);
      const outcome = b.kind === 'unsolved' ? `Not solved · open in the catalogue${b.catalogueId ? ` (no. ${b.catalogueId})` : ''}` : (b.outcome || '');
      const link = b.slug ? `<a href="../${esc(b.slug)}.html" target="_top">Write-up</a>` : b.catalogueId ? `<a href="../catalogue.html" target="_top">Catalogue</a>` : '';
      return `<li${b.id === current ? ' aria-current="true"' : ''}>
        <span class="t">${esc(b.title)}${b.special ? ' <em class="tag">special collection</em>' : ''}${isNew(b) ? ' <em class="tag new">new</em>' : ''}${b.form === 'letter' ? ' <em class="tag letter" title="Laid on the table as a folded letter">letter</em>' : ''}</span>
        <span class="m">${esc([b.date, b.place, b.shelf].filter(Boolean).join(' · '))}</span>
        <span class="o${b.kind === 'unsolved' ? ' open' : ''}">${esc(outcome)}${hasDecipher(b) ? ' <em class="tag" title="The key under each sign, the reading beneath">Decipher</em>' : ''}</span>
        ${(() => { const [langs, types] = facet(b); const t = [langs.join(', '), types.join(', ')].filter(Boolean).join(' · '); return t ? `<span class="f">${esc(t)}</span>` : ''; })()}
        <span class="acts"><button type="button" data-id="${esc(b.id)}">${b.id === current ? 'On the table' : here ? 'Take from the shelf' : 'Order from the stacks'}</button>${link}<button type="button" class="lnk" data-link="${esc(bookLink(b))}" title="Copy a link that opens this book">Copy link</button></span>
      </li>`;
    }).join('');
  }
  ul.addEventListener('click', e => {
    const fb = e.target.closest('button[data-find]');
    if (fb) {                               // a line in the texts: its book, open at that line in Read along
      const f = JSON.parse(fb.dataset.find);
      dlg.close();
      if (f.id === current) { dispatchEvent(new CustomEvent('library-find', { detail: f })); return; }
      try { sessionStorage.setItem('library-find', JSON.stringify(f)); } catch {}
      if (onShelf(f.id)) fetchFromShelf(f.id); else callSlip(list.find(b => b.id === f.id), () => open(f.id));
      return;
    }
    const lb = e.target.closest('button[data-link]');
    if (lb) {
      const show = () => {   // no clipboard here: put the link in a field, selected, to copy by hand
        const f = document.createElement('input'); f.type = 'text'; f.readOnly = true; f.value = lb.dataset.link; f.className = 'lnk';
        f.setAttribute('aria-label', 'Link to this book'); lb.replaceWith(f); f.select();
      };
      if (!navigator.clipboard) { show(); return; }
      navigator.clipboard.writeText(lb.dataset.link).then(() => { lb.textContent = 'Copied'; setTimeout(() => { lb.textContent = 'Copy link'; }, 1600); }, show);
      return;
    }
    const id = e.target.closest('button[data-id]')?.dataset.id;
    if (!id) return;
    dlg.close();
    if (id === current) return;
    if (onShelf(id)) fetchFromShelf(id); else callSlip(list.find(b => b.id === id), () => open(id));
  });
  let typing = 0;   // the text search waits for a pause in the typing
  for (const el of [q, cSel, kSel, sSel, lSel, tSel, mSel, dChk, xChk]) el.addEventListener('input', () => { clearTimeout(typing); typing = setTimeout(render, el === q && xChk.checked ? 220 : 0); });
  xChk.addEventListener('change', () => { try { localStorage.setItem('library-cat-texts', xChk.checked ? '1' : ''); } catch {} });
  try { xChk.checked = localStorage.getItem('library-cat-texts') === '1'; } catch {}
  facetsReady.then(() => { if (dlg.open) render(); });
  // A book not on this room's shelf is ordered from the closed stacks with a call slip, as in a real reading room:
  // the slip is filled in, stamped, and the book is brought to the table. Plain paper, no names; under
  // prefers-reduced-motion (and in the rooms that are places of burial, quietly) it opens at once.
  function callSlip(b, then) {
    if (!b || matchMedia('(prefers-reduced-motion: reduce)').matches) { then(); return; }
    const slip = document.createElement('div');
    slip.className = 'callslip'; slip.setAttribute('role', 'status');
    const today = new Date().toLocaleDateString(undefined, { day: 'numeric', month: 'short', year: 'numeric' });
    slip.innerHTML = `<div class="cs-h">Reading room · request for a volume</div>
      <dl><dt>Call no.</dt><dd>${esc(b.shelf || (b.slug ? 'Write-up ' + b.slug : b.id))}</dd>
      <dt>Title</dt><dd>${esc(b.title)}</dd><dt>Date</dt><dd>${esc(b.date || '')}</dd>
      <dt>To</dt><dd>the reading table</dd><dt>Requested</dt><dd>${esc(today)}</dd></dl>
      <div class="cs-stamp">${quiet ? 'Brought' : 'Brought up'}</div>`;
    document.body.append(slip);
    requestAnimationFrame(() => slip.classList.add('in'));
    setTimeout(() => slip.classList.add('stamped'), quiet ? 500 : 1100);
    setTimeout(then, quiet ? 1100 : 2100);
  }
  button.hidden = false;
  button.onclick = () => { render(); dlg.showModal(); q.focus(); };
  return { dialog: dlg, render };
}
