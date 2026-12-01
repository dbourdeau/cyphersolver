// Deciphering at the table. For any book with a write-up, the write-up page is read when asked for, and its
// work is laid beside the book:
//  - Read along: each document of the write-up's "Full texts" section, its transcription and its decryption
//    side by side, line against line (point at or tap a line to see its partner), under the document's summary;
//  - Key: the tables of the write-up's key section;
//  - a loose sheet on the table with the key drawn on it, as a reader would keep the key beside the letter.
// Everything shown is the write-up's own text, as published; nothing is decided here.
const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));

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

// ---- the key, drawn on a loose sheet --------------------------------------------------------------------
function keySheet(THREE, tables, title) {
  const W = 1200, H = 1640, c = document.createElement('canvas'); c.width = W; c.height = H;
  const g = c.getContext('2d');
  g.fillStyle = '#efe5cf'; g.fillRect(0, 0, W, H);
  for (let i = 0; i < 900; i++) { g.fillStyle = `rgba(120,90,50,${Math.random() * .05})`; g.fillRect(Math.random() * W, Math.random() * H, 2, 2); }
  g.fillStyle = '#2a2016'; g.textAlign = 'center';
  g.font = 'italic 600 40px "Palatino Linotype", Palatino, Georgia, serif'; g.fillText(title || 'The key', W / 2, 78);
  let y = 120; const m = 60;
  // a wide table (one row of letters over one row of figures, 24 columns) is set in blocks of 8 columns
  const blocks = [];
  for (const rows of tables) {
    const cols = Math.max(...rows.map(r => r.length));
    if (cols <= 10) { blocks.push(rows); continue; }
    for (let j = 0; j < cols; j += 8) blocks.push(rows.map(r => r.slice(j, j + 8)));
  }
  for (const rows of blocks) {
    if (y > H - 120) break;
    const cols = Math.max(...rows.map(r => r.length));
    let size = 30;
    g.font = `${size}px "Palatino Linotype", Palatino, Georgia, serif`;
    const widths = Array.from({ length: cols }, (_, j) => Math.max(...rows.map(r => g.measureText(r[j] || '').width)) + 18);
    const total = widths.reduce((a, b) => a + b, 0), k = Math.min(1.9, (W - 2 * m) / total);   // fill the sheet's width
    size = Math.max(16, Math.min(46, Math.floor(30 * k))); g.font = `${size}px "Palatino Linotype", Palatino, Georgia, serif`;
    const ws = widths.map(w => w * k), rowH = size * 1.45;
    let x0 = (W - ws.reduce((a, b) => a + b, 0)) / 2;
    for (const [i, r] of rows.entries()) {
      if (y + rowH > H - 60) { g.font = 'italic 24px Georgia, serif'; g.fillText('… continued in the Key panel', W / 2, H - 40); return c; }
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
    y += 26;
  }
  return c;
}

export function addReading({ slug, button, THREE, scene, camera, element, S = 1, redraw, mx = 1, embedded = false }) {
  if (!slug || !button) return;
  button.hidden = false;
  let data = null, panel = null, sheet = null;
  const load = () => data ??= readWriteup(slug);
  // the loose key sheet lies on the table to the right of the book once the write-up has a key table
  load().then(d => {
    if (embedded || !d.keyTables.length || !scene) return;
    const tex = new THREE.CanvasTexture(keySheet(THREE, d.keyTables, d.keyTitle));
    tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 8;
    sheet = new THREE.Mesh(new THREE.PlaneGeometry(.95, .95 * 1640 / 1200),
      new THREE.MeshStandardMaterial({ map: tex, roughness: .92 }));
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

  const css = document.createElement('style');
  css.textContent = `
    #readingPanel { position: fixed; right: 12px; top: 12px; bottom: 12px; width: min(36rem, 44vw); z-index: 25; display: flex; flex-direction: column;
      background: rgba(26,22,18,.96); color: #efe6d4; border: 1px solid rgba(239,230,212,.2); border-radius: 10px;
      font: 14px/1.45 "Iowan Old Style","Palatino Linotype",Palatino,Georgia,serif; }
    #readingPanel .phead { display: flex; gap: 6px; align-items: center; padding: 10px 12px; border-bottom: 1px solid rgba(239,230,212,.12); flex-wrap: wrap; }
    #readingPanel .phead h2 { font-size: 16px; margin: 0 auto 0 0; }
    #readingPanel .tabs button[aria-selected="true"] { background: rgba(217,166,90,.25); }
    #readingPanel .body { overflow: auto; padding: 10px 14px 16px; }
    #readingPanel .sum { color: #cfc4ad; margin: 0 0 10px; }
    #readingPanel .cols { display: grid; grid-template-columns: 1fr 1fr; gap: 0 12px; font: 12.5px/1.5 ui-monospace, "Cascadia Mono", Consolas, monospace; }
    #readingPanel .cols .h { font: 600 12px/1.4 system-ui, sans-serif; color: #d9a65a; position: sticky; top: -10px; background: #1a1612; padding: 4px 0; }
    #readingPanel .col { max-height: calc(100vh - 230px); overflow: auto; }
    @media (max-width: 760px) { #readingPanel .col { max-height: calc(62vh - 170px); } }
    #readingPanel .ln { padding: 1px 4px; border-radius: 3px; white-space: pre-wrap; word-break: break-word; cursor: default; }
    #readingPanel .ln.on { background: rgba(217,166,90,.22); }
    #readingPanel .one .ln { font-family: inherit; }
    #readingPanel table { border-collapse: collapse; margin: 8px 0 14px; font-size: 13px; }
    #readingPanel td, #readingPanel th { border: 1px solid rgba(239,230,212,.18); padding: 2px 6px; text-align: center; }
    #readingPanel select { font: inherit; font-size: 13px; color: #efe6d4; background: rgba(239,230,212,.07); border: 1px solid rgba(239,230,212,.2); border-radius: 6px; max-width: 100%; }
    @media (max-width: 760px) { #readingPanel { left: 0; right: 0; top: auto; bottom: 0; width: auto; height: 62vh; border-radius: 12px 12px 0 0; } }`;
  document.head.append(css);

  function show(tab = 'read') {
    if (!panel) {
      panel = document.createElement('section');
      panel.id = 'readingPanel'; panel.setAttribute('aria-label', 'Reading and key from the write-up');
      panel.innerHTML = `<div class="phead"><h2>From the write-up</h2><span class="tabs" role="tablist">
        <button type="button" role="tab" data-tab="read">Read along</button><button type="button" role="tab" data-tab="key">Key</button></span>
        <button type="button" data-close aria-label="Close">×</button></div><div class="body" tabindex="0"></div>`;
      document.body.append(panel);
      panel.querySelector('[data-close]').onclick = () => { panel.hidden = true; };
      panel.querySelectorAll('[data-tab]').forEach(b => b.onclick = () => render(b.dataset.tab));
    }
    panel.hidden = false;
    render(tab);
  }
  async function render(tab) {
    panel.querySelectorAll('[data-tab]').forEach(b => b.setAttribute('aria-selected', String(b.dataset.tab === tab)));
    const body = panel.querySelector('.body');
    body.innerHTML = '<p class="sum">Reading the write-up…</p>';
    const d = await load();
    if (tab === 'key') {
      body.innerHTML = d.keyHTML ? `<h3>${esc(d.keyTitle || 'The key')}</h3>${d.keyHTML}<p class="sum"><a href="../${esc(slug)}.html#key" target="_top">The key on the write-up</a></p>`
        : `<p class="sum">The write-up has no key table. <a href="../${esc(slug)}.html" target="_top">Open the write-up</a></p>`;
      return;
    }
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
    const lines = (p, side) => p.lines.map((l, i) => `<div class="ln" data-i="${i}" data-s="${side}">${esc(l) || ' '}</div>`).join('');
    sel.onchange = draw; draw();
    // point at or tap a line: it and its partner in the other column light up
    out.onpointerover = out.onclick = e => {
      const ln = e.target.closest('.ln'); if (!ln) return;
      out.querySelectorAll('.ln.on').forEach(x => x.classList.remove('on'));
      ln.classList.add('on');
      if (out.dataset.paired === 'true') out.querySelectorAll(`.ln[data-i="${ln.dataset.i}"]`).forEach(x => x.classList.add('on'));
    };
  }
  button.onclick = () => panel && !panel.hidden ? (panel.hidden = true) : show('read');
  return { show, sheet: () => sheet };
}
