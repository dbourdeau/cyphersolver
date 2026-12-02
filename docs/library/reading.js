// Deciphering at the table. For any book with a write-up, the write-up page is read when asked for, and its
// work is laid beside the book:
//  - Decipher (targets with a key replay, books/align/<slug>.json from docs/_align_export.py): the transcription
//    word by word, the key's value under each sign and the reading's words under that; point at (or tap) a sign
//    and every occurrence of it lights up, with its cell on the key sheet lying on the table; Play walks through
//    the letter a word at a time;
//  - Read along: each document of the write-up's "Full texts" section, its transcription and its decryption
//    side by side, line against line (point at or tap a line to see its partner), under the document's summary;
//  - Key: the key the replay used (sign and value, how often each sign occurs), then the write-up's key tables;
//  - a loose sheet on the table with the key drawn on it, as a reader would keep the key beside the letter.
// Everything shown is the target's own published material; nothing is decided here.
const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const SERIF = '"Palatino Linotype", Palatino, Georgia, serif';
// A reading's [x] marks letters the reading gives where the key gives other letters or none (an emendation it marks):
// they are shown in the text as marked letters, so the word reads whole and the emendation stays visible.
const EM_TITLE = 'Marked by the reading: the key gives other letters here, or none';
const em = s => esc(s).replace(/\[([^\]\[]*)\]/g, (m, x) => /^[\s…\d.?]*$/.test(x)
  ? `<mark class="gap" title="Unread in the reading">${x.trim() ? m : '[…]'}</mark>` : `<mark class="em" title="${EM_TITLE}">${x}</mark>`);

async function readWriteup(slug) {
  const page = await fetch(new URL(`../${slug}.html`, import.meta.url)).then(r => r.ok ? r.text() : '');
  const doc = new DOMParser().parseFromString(page, 'text/html');
  const section = id => {                              // the nodes after <h2 id=...> up to the next <h2>
    const h = doc.getElementById(id); if (!h) return [];
    const out = []; for (let n = h.nextElementSibling; n && n.tagName !== 'H2'; n = n.nextElementSibling) out.push(n);
    return out;
  };
  // full texts: one entry per <h3> document
  const docs = []; let cur = null;
  for (const n of section('texts')) {
    if (n.tagName === 'H3') { cur = { title: n.textContent.replace(/\s+/g, ' ').trim(), summary: '', parts: [] }; docs.push(cur); continue; }
    if (!cur) continue;
    if (n.tagName === 'P' && !n.classList.contains('muted') && !cur.summary) cur.summary = n.textContent.trim();
    for (const d of (n.matches?.('details') ? [n] : n.querySelectorAll?.('details') || [])) {
      const pre = d.querySelector('pre'); if (!pre) continue;
      const kind = (d.querySelector('summary')?.textContent || 'Text').trim();
      // the file's own notes (# comments, <!-- --> blocks) are left out: the text is what the reader sees
      cur.parts.push({ kind, lines: pre.textContent.replace(/<!--[\s\S]*?-->/g, '').replace(/^\s*\n/, '').split('\n').filter(l => !/^\s*#/.test(l)) });
    }
  }
  const key = section('key');
  const keyHTML = key.filter(n => n.tagName === 'TABLE' || (n.tagName === 'P' && key.indexOf(n) < 3)).map(n => n.outerHTML).join('');
  const keyTables = key.filter(n => n.tagName === 'TABLE').map(t => [...t.rows].map(r => [...r.cells].map(c => c.textContent.trim())));
  return { docs: docs.filter(d => d.parts.length), keyHTML, keyTables, keyTitle: doc.getElementById('key')?.textContent.replace(/^\s*\d+\s*/, '').trim() };
}

// the key replay's word-level alignment, when the target has one
let alignIndex = null;
async function readAlignment(slug) {
  alignIndex ??= fetch(new URL('books/align/index.json', import.meta.url)).then(r => r.ok ? r.json() : []).catch(() => []);
  if (!(await alignIndex).includes(slug)) return null;
  return fetch(new URL(`books/align/${slug}.json`, import.meta.url)).then(r => r.ok ? r.json() : null).catch(() => null);
}
const unitOrder = (a, b) => {
  const na = /^\d+$/.test(a), nb = /^\d+$/.test(b);
  if (na && nb) return a.length - b.length || +a - +b;
  if (na !== nb) return na ? -1 : 1;
  return a.localeCompare(b);
};

// ---- the key, drawn on a loose sheet --------------------------------------------------------------------
const SW = 1500, SH = 2050;
function sheetPaper(g, title) {
  g.fillStyle = '#efe5cf'; g.fillRect(0, 0, SW, SH);
  let seed = 99; const r = () => ((seed = Math.imul(seed ^ (seed >>> 15), 2246822507) ^ Math.imul(seed ^ (seed >>> 13), 3266489909)) >>> 0) / 4294967296;
  for (let i = 0; i < 1400; i++) { g.fillStyle = `rgba(120,90,50,${r() * .05})`; g.fillRect(r() * SW, r() * SH, 2, 2); }
  const v = g.createRadialGradient(SW / 2, SH / 2, SW * .35, SW / 2, SH / 2, SH * .75);
  v.addColorStop(0, 'rgba(0,0,0,0)'); v.addColorStop(1, 'rgba(110,80,40,.18)'); g.fillStyle = v; g.fillRect(0, 0, SW, SH);
  g.fillStyle = '#2a2016'; g.textAlign = 'center';
  g.font = `italic 600 48px ${SERIF}`; g.fillText(title || 'The key', SW / 2, 92);
}
// from the write-up's tables (books without a replay)
function tableSheet(c, tables, title) {
  const g = c.getContext('2d'); sheetPaper(g, title);
  let y = 150; const m = 70;
  const blocks = [];                                  // a wide table is set in blocks of 8 columns
  for (const rows of tables) {
    const cols = Math.max(...rows.map(r => r.length));
    if (cols <= 10) { blocks.push(rows); continue; }
    for (let j = 0; j < cols; j += 8) blocks.push(rows.map(r => r.slice(j, j + 8)));
  }
  for (const rows of blocks) {
    if (y > SH - 140) break;
    const cols = Math.max(...rows.map(r => r.length));
    g.font = `36px ${SERIF}`;
    const widths = Array.from({ length: cols }, (_, j) => Math.max(...rows.map(r => g.measureText(r[j] || '').width)) + 22);
    const total = widths.reduce((a, b) => a + b, 0), k = Math.min(1.9, (SW - 2 * m) / total);
    const size = Math.max(19, Math.min(56, Math.floor(36 * k))); g.font = `${size}px ${SERIF}`;
    const ws = widths.map(w => w * k), rowH = size * 1.45;
    const x0 = (SW - ws.reduce((a, b) => a + b, 0)) / 2;
    for (const [i, r] of rows.entries()) {
      if (y + rowH > SH - 70) { g.font = `italic 28px ${SERIF}`; g.fillText('… continued in the Key panel', SW / 2, SH - 46); return {}; }
      let x = x0;
      g.strokeStyle = 'rgba(80,60,40,.35)'; g.lineWidth = 1;
      for (let j = 0; j < cols; j++) {
        g.strokeRect(x, y, ws[j], rowH);
        g.fillStyle = i === 0 ? '#7a2e1c' : '#2a2016';
        g.fillText((r[j] || '').slice(0, 40), x + ws[j] / 2, y + rowH * .7, ws[j] - 6);
        x += ws[j];
      }
      y += rowH;
    }
    y += 30;
  }
  return {};
}
// from the replay's key: every sign and its value, in a grid; returns each sign's cell, for highlighting
function alignSheet(c, key, title, lit = new Set()) {
  const g = c.getContext('2d'); sheetPaper(g, title);
  const units = Object.keys(key).sort(unitOrder), n = units.length;
  const m = 60, top = 140, bottom = SH - 70, availH = bottom - top;
  let cols = 4;
  while (cols < 16 && Math.ceil(n / cols) * 30 > availH) cols++;
  while (cols > 3 && Math.ceil(n / (cols - 1)) * 54 <= availH) cols--;
  const rows = Math.ceil(n / cols), rowH = Math.min(70, availH / rows), cw = (SW - 2 * m) / cols;
  const size = Math.max(13, Math.min(34, rowH * .58));
  const cells = {};
  units.forEach((u, i) => {
    const col = Math.floor(i / rows), row = i % rows;        // down the columns, as a key is read
    const x = m + col * cw, y = top + row * rowH;
    cells[u] = [x, y, cw, rowH];
    if (lit.has(u)) { g.fillStyle = 'rgba(217,150,40,.55)'; g.fillRect(x + 2, y + 2, cw - 4, rowH - 4); }
    g.strokeStyle = 'rgba(80,60,40,.25)'; g.lineWidth = 1; g.strokeRect(x, y, cw, rowH);
    g.textAlign = 'right'; g.fillStyle = '#7a2e1c'; g.font = `600 ${size}px ${SERIF}`;
    g.fillText(u, x + cw * .38, y + rowH * .7, cw * .36);
    g.textAlign = 'left'; g.fillStyle = key[u][0] == null ? '#8a7a66' : '#2a2016'; g.font = `${key[u][0] == null ? 'italic ' : ''}${size}px ${SERIF}`;
    g.fillText(key[u][0] == null ? 'open' : key[u][0] === '' ? '(null)' : key[u][0], x + cw * .45, y + rowH * .7, cw * .52);
  });
  return cells;
}

export function addReading({ slug, button, THREE, scene, camera, element, S = 1, redraw, mx = 1, embedded = false, onPanel = () => {} }) {
  if (!slug || !button) return;
  button.hidden = false;
  let data = null, align = null, panel = null, sheet = null, sheetCanvas = null, sheetTex = null, sheetTitle = '';
  const load = () => data ??= readWriteup(slug);
  const loadAlign = () => align ??= readAlignment(slug);
  // the loose key sheet lies on the table to the right of the book once there is a key to draw
  Promise.all([load(), loadAlign()]).then(([d, al]) => {
    if (embedded || !scene || (!al && !d.keyTables.length)) return;
    sheetCanvas = document.createElement('canvas'); sheetCanvas.width = SW; sheetCanvas.height = SH;
    sheetTitle = al ? 'The key, as the replay applies it' : (d.keyTitle || 'The key');
    if (al) alignSheet(sheetCanvas, al.key, sheetTitle); else tableSheet(sheetCanvas, d.keyTables, sheetTitle);
    sheetTex = new THREE.CanvasTexture(sheetCanvas);
    sheetTex.colorSpace = THREE.SRGBColorSpace; sheetTex.anisotropy = 8;
    sheet = new THREE.Mesh(new THREE.PlaneGeometry(.95, .95 * SH / SW),
      new THREE.MeshStandardMaterial({ map: sheetTex, roughness: .92 }));
    sheet.rotation.set(-Math.PI / 2, 0, -.14);
    sheet.position.set(mx * (1.15 * S + .75), .004, .25);
    sheet.receiveShadow = true; sheet.name = 'key sheet';
    scene.add(sheet); redraw();
    // a click (or tap) on the sheet opens the key beside the book
    if (camera && element) {
      const ray = new THREE.Raycaster(), ndc = new THREE.Vector2(); let down = null;
      element.addEventListener('pointerdown', e => { down = [e.clientX, e.clientY]; });
      element.addEventListener('pointerup', e => {
        if (!down || Math.hypot(e.clientX - down[0], e.clientY - down[1]) > 6) return;
        const r = element.getBoundingClientRect();
        ndc.set((e.clientX - r.left) / r.width * 2 - 1, -(e.clientY - r.top) / r.height * 2 + 1);
        ray.setFromCamera(ndc, camera);
        if (ray.intersectObject(sheet, false).length) show('key');
      });
    }
  }).catch(() => {});
  // light signs on the sheet (a set of units), redrawing only when the set changes
  let litKey = '';
  function lightSheet(units) {
    const k = [...units].sort().join(' ');
    if (!sheetTex || k === litKey) return;
    litKey = k;
    align.then(al => { if (!al) return; alignSheet(sheetCanvas, al.key, sheetTitle, new Set(units)); sheetTex.needsUpdate = true; redraw(); });
  }

  const css = document.createElement('style');
  css.textContent = `
    #readingPanel { position: fixed; right: 12px; top: 12px; bottom: 12px; width: min(40rem, 46vw); z-index: 25; display: flex; flex-direction: column;
      background: var(--panel-solid, rgba(24,20,16,.97)); color: #efe6d4; border: 1px solid rgba(239,230,212,.18); border-radius: 14px;
      font: 14px/1.45 "Iowan Old Style","Palatino Linotype",Palatino,Georgia,serif; box-shadow: 0 18px 50px rgba(0,0,0,.45); }
    #readingPanel[hidden] { display: none; }
    #readingPanel .phead { display: flex; gap: 6px; align-items: center; padding: 10px 12px 8px; border-bottom: 1px solid rgba(239,230,212,.1); flex-wrap: wrap; }
    #readingPanel .phead h2 { font-size: 16px; margin: 0 auto 0 0; }
    #readingPanel .tabs { display: inline-flex; gap: 2px; background: rgba(239,230,212,.06); border-radius: 9px; padding: 2px; }
    #readingPanel .tabs button { border: 0; background: none; border-radius: 7px; }
    #readingPanel .tabs button[aria-selected="true"] { background: rgba(217,166,90,.28); color: #fff4df; }
    #readingPanel .body { overflow: auto; padding: 10px 14px 16px; flex: 1; overscroll-behavior: contain; }
    #readingPanel .sum { color: #cfc4ad; margin: 0 0 10px; }
    #readingPanel .muted { color: #a99f8c; font-size: 12.5px; }
    #readingPanel .credit { color: #e7c98f; font-size: 13px; margin: 0 0 6px; }
    #readingPanel .cols { display: grid; grid-template-columns: 1fr 1fr; gap: 0 12px; font: 12.5px/1.5 ui-monospace, "Cascadia Mono", Consolas, monospace; }
    #readingPanel .col { max-height: calc(100vh - 250px); overflow: auto; }
    #readingPanel .ln { padding: 1px 4px; border-radius: 3px; white-space: pre-wrap; word-break: break-word; cursor: default; }
    #readingPanel .ln.on { background: rgba(217,166,90,.22); }
    #readingPanel .ln.found { outline: 1px solid rgba(217,166,90,.8); }
    #readingPanel .one .ln { font-family: inherit; }
    #readingPanel table { border-collapse: collapse; margin: 8px 0 14px; font-size: 13px; }
    #readingPanel td, #readingPanel th { border: 1px solid rgba(239,230,212,.18); padding: 2px 6px; text-align: center; }
    #readingPanel select { font: inherit; font-size: 13px; color: #efe6d4; background: rgba(239,230,212,.07); border: 1px solid rgba(239,230,212,.2); border-radius: 6px; max-width: 100%; padding: 3px 6px; }
    #readingPanel .bar2 { display: flex; gap: 6px; align-items: center; flex-wrap: wrap; margin: 0 0 8px; position: sticky; top: -10px; background: inherit; padding: 6px 0; z-index: 2; }
    #readingPanel .info { min-height: 1.5em; color: #f0d9a8; font-size: 13px; margin: 0 0 6px; }
    #readingPanel .stats { display: flex; gap: 10px; flex-wrap: wrap; font-size: 12px; color: #b9ad97; margin: 0 0 10px; }
    #readingPanel .stats i { display: inline-block; width: 10px; height: 10px; border-radius: 2px; margin-right: 4px; vertical-align: -1px; }
    #readingPanel .flow { display: flex; flex-wrap: wrap; gap: 8px 6px; align-items: flex-start; }
    #readingPanel .w { display: inline-flex; flex-direction: column; align-items: center; padding: 3px 5px 4px; border-radius: 7px;
      background: rgba(239,230,212,.045); border-bottom: 2px solid transparent; transition: background .15s; }
    #readingPanel .w.exact { border-bottom-color: rgba(150,180,120,.55); }
    #readingPanel .w.marked { border-bottom-color: rgba(217,166,90,.8); }
    #readingPanel .w.other { border-bottom-color: rgba(205,120,110,.85); }
    #readingPanel .w.unread, #readingPanel .w.no-value { border-bottom: 2px dashed rgba(169,159,140,.6); }
    #readingPanel .w.exact { background: rgba(150,180,120,.10); } #readingPanel .w.marked { background: rgba(217,166,90,.17); }
    #readingPanel .w.other { background: rgba(205,120,110,.18); }
    #readingPanel .w.clear { background: none; font-style: italic; color: #b9ad97; }
    #readingPanel mark.em { background: none; color: #f6c784; text-decoration: underline 1.5px rgba(217,166,90,.95); text-underline-offset: 3px; }
    #readingPanel mark.gap { background: none; color: #8f8574; }
    #readingPanel [hidden] { display: none !important; }
    #readingPanel .stats .chip { font: inherit; font-size: 12px; color: inherit; background: none; border: 1px solid transparent; border-radius: 999px; padding: 1px 8px 1px 6px; cursor: pointer; }
    #readingPanel .stats .chip:hover { border-color: rgba(239,230,212,.2); } #readingPanel .stats .chip[aria-pressed="true"] { border-color: rgba(217,166,90,.8); color: #fff4df; }
    #readingPanel .focus .w:not(.hit):not(.clear), #readingPanel .focus .t:not(.hit) { opacity: .25; }
    #readingPanel .seg { display: inline-flex; margin-left: auto; } #readingPanel .seg button { border-radius: 0; padding: 3px 10px; }
    #readingPanel .seg button:first-child { border-radius: 8px 0 0 8px; } #readingPanel .seg button:last-child { border-radius: 0 8px 8px 0; margin-left: -1px; }
    #readingPanel .prose { font-size: 15.5px; line-height: 2; color: #f3e9d6; margin: 4px 0 12px; }
    #readingPanel .prose .t { padding: 2px 2px; border-radius: 4px; cursor: pointer; transition: opacity .15s; }
    #readingPanel .prose .t.exact { background: rgba(150,180,120,.13); } #readingPanel .prose .t.marked { background: rgba(217,166,90,.2); }
    #readingPanel .prose .t.other { background: rgba(205,120,110,.24); } #readingPanel .prose .t.unread, #readingPanel .prose .t.no-value { color: #8f8574; }
    #readingPanel .prose .t:hover { outline: 1px solid rgba(239,230,212,.35); }
    #readingPanel .w.now { background: rgba(217,166,90,.25); }
    #readingPanel .us, #readingPanel .vs { display: flex; gap: 3px; }
    #readingPanel .u, #readingPanel .v { min-width: 1.4em; text-align: center; }
    #readingPanel .u { font: 600 12px/1.3 ui-monospace, "Cascadia Mono", Consolas, monospace; color: #e7b98a; cursor: pointer; border-radius: 3px; padding: 0 2px; }
    #readingPanel .u.on { background: #d9a65a; color: #1d160d; }
    #readingPanel .v { font: 12px/1.3 ui-monospace, Consolas, monospace; color: #cfc4ad; }
    #readingPanel .v.bad { color: #e09a90; } #readingPanel .v.open { color: #8f8574; font-style: italic; }
    #readingPanel .rw { margin-top: 2px; font-size: 14px; color: #fff4df; }
    #readingPanel .keygrid { display: grid; grid-template-columns: repeat(auto-fill, minmax(7.5rem, 1fr)); gap: 3px; margin: 8px 0 16px; }
    #readingPanel .keygrid div { display: flex; gap: 6px; padding: 2px 6px; border-radius: 4px; background: rgba(239,230,212,.04); font-size: 13px; }
    #readingPanel .keygrid b { color: #e7b98a; font: 600 12px/1.6 ui-monospace, Consolas, monospace; min-width: 2.6em; text-align: right; }
    #readingPanel .keygrid span { flex: 1; } #readingPanel .keygrid small { color: #8f8574; }
    #readingPanel .keygrid div.on { background: rgba(217,166,90,.35); }
    @media (max-width: 760px) {
      #readingPanel { left: 0; right: 0; top: auto; bottom: 0; width: auto; height: 64dvh; border-radius: 16px 16px 0 0; padding-bottom: env(safe-area-inset-bottom); }
      #readingPanel .phead::before { content: ''; position: absolute; left: 50%; top: 5px; width: 40px; height: 4px; margin-left: -20px; border-radius: 2px; background: rgba(239,230,212,.25); }
      #readingPanel .col { max-height: calc(64dvh - 190px); }
      #readingPanel .u { font-size: 13px; padding: 1px 3px; }
    }`;
  document.head.append(css);

  let playTimer = null;
  const stopPlay = () => { clearInterval(playTimer); playTimer = null; panel?.querySelector('[data-play]')?.replaceChildren('Play'); };
  function show(tab) {
    if (!panel) {
      panel = document.createElement('section');
      panel.id = 'readingPanel'; panel.setAttribute('aria-label', 'Deciphering at the table: the write-up and its key');
      panel.innerHTML = `<div class="phead"><h2>At the table</h2><span class="tabs" role="tablist">
        <button type="button" role="tab" data-tab="decipher" hidden>Decipher</button><button type="button" role="tab" data-tab="read">Read along</button><button type="button" role="tab" data-tab="key">Key</button></span>
        <button type="button" data-close aria-label="Close">×</button></div><div class="body" tabindex="0"></div>`;
      document.body.append(panel);
      panel.querySelector('[data-close]').onclick = () => { panel.hidden = true; stopPlay(); lightSheet([]); button.setAttribute('aria-pressed', 'false'); onPanel(0); };
      new ResizeObserver(() => { if (!panel.hidden) onPanel(panel.getBoundingClientRect().width + 12); }).observe(panel);
      panel.querySelectorAll('[data-tab]').forEach(b => b.onclick = () => render(b.dataset.tab));
      loadAlign().then(al => { panel.querySelector('[data-tab="decipher"]').hidden = !al; });
    }
    panel.hidden = false; button.setAttribute('aria-pressed', 'true');
    requestAnimationFrame(() => onPanel(panel.getBoundingClientRect().width + 12));
    return loadAlign().then(al => render(tab || (al ? 'decipher' : 'read')));
  }
  // A line found by the catalogue's search in the texts: Read along at that document, that text, that line.
  async function find(f) {
    if (!f || f.slug !== slug) return;
    await show('read');
    const body = panel.querySelector('.body'), sel = body.querySelector('select');
    const di = sel ? [...sel.options].findIndex(o => o.textContent === f.title) : -1;
    if (di < 0) return;
    sel.value = String(di); sel.onchange();
    const side = body.querySelector('select[data-side="1"]');
    if (side && side.value !== String(f.part)) { side.value = String(f.part); side.dispatchEvent(new Event('change')); }
    const col = body.querySelector('.col[data-col="1"]') || body.querySelector('.col');
    const ln = col?.querySelector(`.ln[data-i="${f.line}"]`); if (!ln) return;
    body.querySelectorAll('.ln.on').forEach(x => x.classList.remove('on'));
    ln.classList.add('on', 'found'); ln.scrollIntoView({ block: 'center' });
  }
  addEventListener('library-find', e => find(e.detail));
  try { const f = JSON.parse(sessionStorage.getItem('library-find') || 'null'); if (f?.slug === slug) { sessionStorage.removeItem('library-find'); setTimeout(() => find(f), 600); } } catch {}
  async function render(tab) {
    stopPlay();
    panel.querySelectorAll('[data-tab]').forEach(b => b.setAttribute('aria-selected', String(b.dataset.tab === tab)));
    const body = panel.querySelector('.body');
    body.innerHTML = '<p class="sum">Reading the write-up…</p>';
    const [d, al] = await Promise.all([load(), loadAlign()]);
    if (tab === 'decipher' && al) return renderDecipher(body, al);
    if (tab === 'key') {
      const replay = al ? `<h3>The key the replay applies</h3><p class="muted">Each sign of the transcription, the key's value for it, and how many times it occurs. Signs with no value are open codes.</p>
        <div class="keygrid">${Object.keys(al.key).sort(unitOrder).map(u => `<div data-u="${esc(u)}"><b>${esc(u)}</b><span>${al.key[u][0] == null ? '<i>open</i>' : esc(al.key[u][0]) || '<i>null</i>'}</span><small>${al.key[u][1]}</small></div>`).join('')}</div>` : '';
      body.innerHTML = replay + (d.keyHTML ? `<h3>${esc(d.keyTitle || 'The key')}</h3>${d.keyHTML}<p class="sum"><a href="../${esc(slug)}.html#key" target="_top">The key on the write-up</a></p>`
        : al ? '' : `<p class="sum">The write-up has no key table. <a href="../${esc(slug)}.html" target="_top">Open the write-up</a></p>`);
      body.onpointerover = e => { const c = e.target.closest('[data-u]'); if (c) { body.querySelectorAll('.keygrid .on').forEach(x => x.classList.remove('on')); c.classList.add('on'); lightSheet([c.dataset.u]); } };
      return;
    }
    body.onpointerover = null;
    if (!d.docs.length) { body.innerHTML = `<p class="sum">The write-up has no full texts to read along. <a href="../${esc(slug)}.html#reading" target="_top">Its reading</a></p>`; return; }
    body.innerHTML = `<select aria-label="Document">${d.docs.map((x, i) => `<option value="${i}">${esc(x.title)}</option>`).join('')}</select><div class="doc"></div>`;
    const sel = body.querySelector('select'), out = body.querySelector('.doc');
    const draw = () => {
      const x = d.docs[+sel.value];
      // two of the document's texts side by side, chosen by the reader: by default the transcription and the
      // translation (or the decryption); they scroll together, and lines pair one to one where the counts agree
      const opt = (sel2, pick) => x.parts.map((p, i) => `<option value="${i}"${i === pick ? ' selected' : ''}>${esc(p.kind)}</option>`).join('');
      const left = Math.max(0, x.parts.findIndex(p => /transcri/i.test(p.kind)));
      let right = x.parts.findIndex((p, i) => i !== left && /transl/i.test(p.kind));
      if (right < 0) right = x.parts.findIndex((p, i) => i !== left && /decr|decip|reading|plain/i.test(p.kind));
      if (right < 0) right = x.parts.findIndex((p, i) => i !== left);
      out.innerHTML = `<p class="sum">${esc(x.summary)}</p>` + (right < 0
        ? `<div class="cols one" style="grid-template-columns:1fr"><div class="col">${lines(x.parts[left], 0)}</div></div>`
        : `<div class="cols"><div><select data-side="0" aria-label="Left text">${opt(0, left)}</select></div><div><select data-side="1" aria-label="Right text">${opt(1, right)}</select></div>
           <div class="col" data-col="0">${lines(x.parts[left], 0)}</div><div class="col" data-col="1">${lines(x.parts[right], 1)}</div></div>`);
      out.querySelectorAll('select[data-side]').forEach(s2 => s2.onchange = () => {
        out.querySelector(`.col[data-col="${s2.dataset.side}"]`).innerHTML = lines(x.parts[+s2.value], +s2.dataset.side); pairUp();
      });
      const cols = [...out.querySelectorAll('.col[data-col]')];
      let syncing = false;                               // scroll together, in proportion
      cols.forEach((c, i) => c.onscroll = () => {
        if (syncing) return; syncing = true;
        const o = cols[1 - i], f = c.scrollTop / Math.max(1, c.scrollHeight - c.clientHeight);
        o.scrollTop = f * (o.scrollHeight - o.clientHeight);
        requestAnimationFrame(() => { syncing = false; });
      });
      function pairUp() {
        const n = cols.map(c => c.querySelectorAll('.ln').length);
        out.dataset.paired = String(n.length === 2 && Math.abs(n[0] - n[1]) <= Math.max(1, n[0] * .1));
      }
      pairUp();
    };
    const lines = (p, side) => { const fmt = /decr|decip|reading|plain/i.test(p.kind) && !/transcri|transl/i.test(p.kind) ? em : esc;   // a translation's [ ] are the translator's
      return p.lines.map((l, i) => `<div class="ln" data-i="${i}" data-s="${side}">${fmt(l) || ' '}</div>`).join(''); };
    sel.onchange = draw; draw();
    // point at or tap a line: it and its partner in the other column light up
    out.onpointerover = out.onclick = e => {
      const ln = e.target.closest('.ln'); if (!ln) return;
      out.querySelectorAll('.ln.on').forEach(x => x.classList.remove('on'));
      ln.classList.add('on');
      if (out.dataset.paired === 'true') out.querySelectorAll(`.ln[data-i="${ln.dataset.i}"]`).forEach(x => x.classList.add('on'));
    };
  }

  // ---- Decipher: the replay's alignment, word by word ----------------------------------------------------
  function renderDecipher(body, al) {
    const label = l => l.replace(/[_-]+/g, ' ');
    const credit = al.readers?.length ? `<p class="credit">Reading and transcription by ${esc(al.readers.join(', '))}.</p>` : '';
    body.innerHTML = credit + `<p class="muted">Each word of the transcription with the key's value under each sign, and the word${al.basis.startsWith('run') ? '' : 's'} of the published reading it gives.
      Point at a sign (or tap it) to light every occurrence and its cell on the key sheet. ${al.basis.startsWith('run') ? 'The cipher runs on without word breaks, so its signs are grouped by the words of the reading.' : ''}</p>
      <div class="bar2">${al.docs.length > 1 ? `<select aria-label="Document">${al.docs.map((x, i) => `<option value="${i}">${esc(label(x.label))}</option>`).join('')}</select>` : `<strong>${esc(label(al.docs[0].label))}</strong>`}
        <button type="button" data-prev aria-label="Previous word">‹</button><button type="button" data-play>Play</button><button type="button" data-next aria-label="Next word">›</button>
        <span class="seg" role="group" aria-label="View"><button type="button" data-view="signs" aria-pressed="true" title="Each word with its signs and the key's values">Signs</button><button type="button" data-view="text" aria-pressed="false" title="The reading as text, each word tinted by where it comes from">Text</button></span></div>
      <p class="info" aria-live="polite"></p><div class="stats"></div><div class="flow"></div><div class="prose" hidden></div>
      <p class="muted">${al.auto
        ? `Aligned automatically from the target's own files: the key (<code>${esc(al.sources.key)}</code>) applied to the transcription (<code>${esc(al.sources.transcription)}</code>) and set against the reading (<code>${esc(al.sources.reading)}</code>). The alignment is mechanical; where it and the reading part, the write-up's reading is the one to trust.`
        : `From the key replay (<code>docs/_replay.py</code>): the target's own key applied to its own transcription and compared with its own reading.`} A letter <mark class="em">underlined</mark> in a reading word is an emendation the reading marks: the key gives other letters there, or none. Click a colour in the legend to pick out those words.</p>`;
    const sel = body.querySelector('select'), flow = body.querySelector('.flow'), info = body.querySelector('.info'), stats = body.querySelector('.stats');
    const prose = body.querySelector('.prose');
    let doc = al.docs[0], at = -1, focus = null;
    const setFocus = c => {             // one kind of word picked out, the others dimmed; again to clear
      focus = focus === c ? null : c;
      stats.querySelectorAll('.chip').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.c === focus)));
      for (const box of [flow, prose]) {
        box.classList.toggle('focus', !!focus);
        box.querySelectorAll('[data-c]').forEach(x => x.classList.toggle('hit', x.dataset.c === focus));
      }
    };
    const setView = v => {
      body.querySelectorAll('[data-view]').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.view === v)));
      flow.hidden = v !== 'signs'; prose.hidden = v !== 'text';
      body.querySelectorAll('[data-prev],[data-next],[data-play]').forEach(b => { b.hidden = v !== 'signs'; });
      if (v !== 'signs') stopPlay();
    };
    body.querySelectorAll('[data-view]').forEach(b => b.onclick = () => setView(b.dataset.view));
    const draw = () => {
      doc = al.docs[sel ? +sel.value : 0]; at = -1;
      const c = {}; for (const w of doc.words) c[w.c] = (c[w.c] || 0) + 1;
      const legend = [['exact', 'the key gives the reading', 'rgba(150,180,120,.8)'], ['marked', 'differs, marked by the reading', 'rgba(217,166,90,.9)'],
        ['other', 'differs', 'rgba(205,120,110,.9)'], ['unread', 'unread', '#8f8574'], ['no-value', 'open code', '#8f8574']];
      focus = null;
      stats.innerHTML = `<span>${doc.words.filter(w => w.c !== 'clear').length} words</span>` + legend.filter(([k]) => c[k]).map(([k, t, col]) =>
        `<button type="button" class="chip" data-c="${k}" aria-pressed="false" title="Pick out these words"><i style="background:${col}"></i>${c[k]} ${t}</button>`).join('');
      flow.classList.remove('focus'); prose.classList.remove('focus');
      flow.innerHTML = doc.words.map((w, i) => {
        if (w.c === 'clear') return `<div class="w clear" data-w="${i}"><span class="rw">${esc(w.u.map(x => x[1]).join(''))}</span></div>`;
        const units = w.u.filter(x => x[0] != null);
        return `<div class="w ${w.c}" data-w="${i}" data-c="${w.c}"><span class="us">${units.map(([u]) => `<span class="u" data-u="${esc(u)}">${esc(u)}</span>`).join('')}</span>
          <span class="vs">${units.map(([, v, ok]) => `<span class="v${v == null ? ' open' : ok === 0 ? ' bad' : ''}">${v == null ? '?' : esc(v) || '·'}</span>`).join('')}</span>
          <span class="rw">${w.r.map(j => em(doc.reading[j])).join(' ') || '&nbsp;'}</span></div>`;
      }).join('');
      // the reading as text: each of its words tinted by the transcription word that gives it
      const of = new Map(); doc.words.forEach((w, i) => w.r.forEach(j => { if (!of.has(j)) of.set(j, i); }));
      prose.innerHTML = doc.reading.map((t, j) => {
        const i = of.get(j), w = i == null ? null : doc.words[i];
        const shown = t === '#' ? '…' : null;
        return w ? `<span class="t ${w.c}" data-c="${w.c}" data-w="${i}">${shown ?? em(t)}</span>` : `<span class="t">${shown ?? em(t)}</span>`;
      }).join(' ');
    };
    stats.onclick = e => { const b = e.target.closest('.chip'); if (b) setFocus(b.dataset.c); };
    prose.onclick = e => { const t = e.target.closest('.t[data-w]'); if (t) { setView('signs'); goWord(+t.dataset.w); } };
    if (sel) sel.onchange = () => { stopPlay(); draw(); lightSheet([]); };
    draw();
    const count = u => doc.words.reduce((n, w) => n + w.u.filter(x => x[0] === u).length, 0);
    const lightUnit = u => {
      flow.querySelectorAll('.u.on').forEach(x => x.classList.remove('on'));
      if (!u) { info.textContent = ''; lightSheet([]); return; }
      flow.querySelectorAll(`.u[data-u="${CSS.escape(u)}"]`).forEach(x => x.classList.add('on'));
      const v = al.key[u]?.[0];
      info.textContent = `Sign ${u} = ${v == null ? 'no value in the key (an open code)' : v === '' ? 'a null (no letter)' : `“${v}”`} · ${count(u)} time${count(u) === 1 ? '' : 's'} in this text`;
      lightSheet([u]);
    };
    flow.onpointerover = e => { const u = e.target.closest('.u'); if (u && !playTimer) lightUnit(u.dataset.u); };
    flow.onclick = e => { const u = e.target.closest('.u'); if (u) { stopPlay(); lightUnit(u.dataset.u); } };
    const goWord = i => {
      const ws = flow.querySelectorAll('.w'); if (!ws.length) return;
      at = Math.max(0, Math.min(ws.length - 1, i));
      ws.forEach(x => x.classList.remove('now'));
      const el = ws[at]; el.classList.add('now'); el.scrollIntoView({ block: 'nearest', behavior: 'smooth' });
      const w = doc.words[at], units = w.u.filter(x => x[0] != null).map(x => x[0]);
      flow.querySelectorAll('.u.on').forEach(x => x.classList.remove('on'));
      el.querySelectorAll('.u').forEach(x => x.classList.add('on'));
      info.textContent = units.length ? `${units.map(u => `${u} = ${al.key[u]?.[0] ?? '?'}`).join(' · ')}  →  ${w.r.map(j => doc.reading[j]).join(' ') || '(nothing in the reading)'}` : `Clear text: ${w.u.map(x => x[1]).join('')}`;
      lightSheet(units);
      return at < ws.length - 1;
    };
    body.querySelector('[data-next]').onclick = () => { stopPlay(); goWord(at + 1); };
    body.querySelector('[data-prev]').onclick = () => { stopPlay(); goWord(at - 1); };
    body.querySelector('[data-play]').onclick = e => {
      if (playTimer) return stopPlay();
      e.target.textContent = 'Pause';
      if (!goWord(at + 1)) return stopPlay();
      playTimer = setInterval(() => { if (!goWord(at + 1)) stopPlay(); }, 1100);
    };
  }

  button.onclick = () => panel && !panel.hidden ? panel.querySelector('[data-close]').click() : show();
  return { show, sheet: () => sheet };
}
