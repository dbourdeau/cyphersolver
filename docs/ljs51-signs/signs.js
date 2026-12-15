// The master list of Penn LJS 51's cipher signs: catalogue.json (by cipher and sign) drawn from the 3D viewer's glyph
// sprites (../library/glyphs/<image>.jpg, 32-px tiles, 16 a row, in signs.json order).
(async () => {
  const $ = id => document.getElementById(id);
  const get = u => fetch(u).then(r => { if (!r.ok) throw new Error(u); return r.json(); });
  let cat, signs, pages, shapeOf = {};
  try { [cat, signs, pages] = await Promise.all([get('catalogue.json'), get('../library/signs.json'), get('../library/pages.json')]); }
  catch (e) { $('loading').textContent = 'The sign catalogue could not be loaded.'; return; }
  try { shapeOf = (await get('shape_of.json')).shapes; } catch (e) { /* the shape column is optional */ }
  // ciphers the shape grouping covered (a label missing from shape_of.json there is a shape of its own)
  const shaped = new Set(Object.keys(shapeOf).map(k => k.slice(0, k.lastIndexOf('/'))));
  // ciphers written up as targets of their own, not as ljs51-cipher-<id>.html
  const OWN_PAGES = { '48r.8': 'ljs51f48r.html', '106v.6': 'qaysarani1350.html' };
  const chains = Object.keys(cat.chains);
  const folio = {}; pages.forEach(p => { folio[p.id] = p.label.replace(/^fol\. /, 'f. '); });
  const pageIndex = {}; pages.forEach((p, i) => { pageIndex[p.id] = i; });
  // opening of a page in the 3D book: leaf k holds pages 2k (front, opening k) and 2k+1 (back, opening k+1)
  const opening = id => { const i = pageIndex[id]; return i % 2 ? (i - 1) / 2 + 1 : i / 2; };
  const tileOf = (id, line, k) => { let i = 0; for (const row of signs[id] || []) { if (row[0] === line) return i + k; i += row[3].length; } return null; };
  let total = 0, labels = 0;
  for (const c of chains) for (const l in cat.chains[c]) { labels++; total += cat.chains[c][l].length; }
  $('summary').insertAdjacentHTML('beforeend', ` <strong>${chains.length} ciphers · ${labels} signs · ${total} occurrences.</strong>`);
  const list = $('list');
  for (const c of chains) {
    const a = document.createElement('a'); a.href = '#' + c; a.textContent = c; a.dataset.c = c; list.append(a);
  }
  $('find').addEventListener('input', e => {
    const q = e.target.value.trim().toLowerCase();
    for (const a of list.children) a.hidden = q && !a.dataset.c.toLowerCase().startsWith(q) && !a.dataset.c.toLowerCase().includes(q);
  });
  $('find').addEventListener('keydown', e => { if (e.key === 'Enter') { const a = [...list.children].find(x => !x.hidden); if (a) location.hash = a.dataset.c; } });
  const PX = 52, S = PX / 32;
  function show() {
    const [c0, lab] = decodeURIComponent(location.hash.slice(1)).split('/');
    const c = cat.chains[c0] ? c0 : chains[0];
    const labs = cat.chains[c];
    $('loading').hidden = true; $('article').hidden = false;
    for (const a of list.children) a.toggleAttribute('aria-current', a.dataset.c === c);
    const i = chains.indexOf(c);
    const prev = chains[i - 1], next = chains[i + 1];
    $('prev').textContent = prev ? '← ' + prev : ''; $('prev').href = prev ? '#' + prev : '#';
    $('next').textContent = next ? next + ' →' : ''; $('next').href = next ? '#' + next : '#';
    $('title').textContent = 'Cipher ' + c;
    const n = Object.values(labs).reduce((s, v) => s + v.length, 0);
    const pagesOf = [...new Set(Object.values(labs).flat().map(x => x[0]))].map(id => folio[id]).join(', ');
    $('meta').innerHTML = `${Object.keys(labs).length} signs · ${n} occurrences · ${pagesOf} · <a href="../${OWN_PAGES[c] || 'ljs51-cipher-' + c.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '') + '.html'}">write-up</a>`;
    const rows = $('rows'); rows.replaceChildren();
    for (const [l, inst] of Object.entries(labs)) {
      const row = document.createElement('div'); row.className = 'row'; row.id = c + '/' + l;
      const letters = {}; for (const x of inst) if (x[3]) letters[x[3]] = (letters[x[3]] || 0) + 1;
      const letter = Object.keys(letters).sort((a, b) => letters[b] - letters[a]).join(' / ') || '—';
      const sh = shapeOf[c + '/' + l];
      row.innerHTML = `<div class="lab"><b>${l}</b> · ${inst.length}<span class="ar" lang="ar">${letter}</span>` +
        (sh ? `<a class="shp" href="shapes.html#shape-${sh[0]}" title="the same shape in ${sh[1]} ciphers">shape ${sh[0]} · ${sh[1]} ciphers</a>` : (shaped.has(c) ? '<span class="shp">own shape</span>' : '<span class="shp" title="this cipher was added after the shape grouping">not grouped by shape</span>')) + `</div>`;
      const sn = document.createElement('div'); sn.className = 'sn';
      inst.forEach(([id, line, k, let_, how], j) => {
        const t = tileOf(id, line, k); if (t == null) return;
        const a = document.createElement('a');
        a.href = `../library/index.html#o=${opening(id)}&v=reader&s=1`;
        a.title = `${folio[id]}, line ${line}, sign ${k + 1} from the right${let_ ? ' · ' + let_ : ''}${how === 'relabelled' ? ' · moved to this sign in review' : how === 'off-key' ? ' · moved to this sign in review; off-key: the plaintext has this letter here (a slip or a variant)' : how === 'clear' ? ' · the letter written in plain script in place of a sign' : how === 'doubtful' ? ' · doubtful' : ''}`;
        if (how === 'relabelled' || how === 'off-key') a.className = 'moved'; else if (how === 'doubtful') a.className = 'doubtful';
        a.style.cssText = `width:${PX}px;height:${PX}px;background-image:url(../library/glyphs/${id}.jpg);background-position:${-(t % 16) * 32 * S}px ${-Math.floor(t / 16) * 32 * S}px;background-size:${16 * 32 * S}px auto`;
        a.innerHTML = `<span>${j + 1}</span>`;
        sn.append(a);
      });
      row.append(sn); rows.append(row);
    }
    if (lab) { const el = document.getElementById(c + '/' + lab); if (el) { el.classList.add('on'); el.scrollIntoView({ block: 'center' }); } }
    else window.scrollTo(0, 0);
    document.title = `Cipher ${c}: all signs · Penn LJS 51`;
  }
  addEventListener('hashchange', show);
  show();
})();
