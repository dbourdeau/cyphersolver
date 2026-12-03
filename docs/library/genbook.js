// Books made in the browser: any write-up in books/writeups.json (the closed stacks) is bound here as a small
// facsimile in the same form as the books made by targets/_bookshelf/build.py: front board, marbled endpaper, a
// title leaf (title, date, place, shelfmark, outcome), one page per figure of the write-up with its own caption and
// credit line as published, back board, spine. The figures are read from the write-up page itself when the book is
// opened, so a new write-up is on the shelf as soon as it is published and nothing extra is stored.
// Pages are drawn on demand, when the viewer asks for them (nearest the opening first).
const PW = 720, PH = 1040, DW = 1500, DH = 2160;
const SERIF = '"Palatino Linotype", Palatino, "Book Antiqua", "URW Palladio L", Georgia, serif';
const COVERS = ['#5e1b1b', '#4f3b26', '#2c4630', '#4a2c1a', '#2f3f52', '#3b2a45', '#6b2d1f', '#24504f', '#5a3524',
  '#3f3a22', '#702a2a', '#2d3b2c', '#4b3324', '#33304a'];

export function hash(s) { let h = 2166136261; for (const c of String(s)) h = Math.imul(h ^ c.charCodeAt(0), 16777619); return h >>> 0; }
const rnd = seed => () => ((seed = Math.imul(seed ^ (seed >>> 15), 2246822507) ^ Math.imul(seed ^ (seed >>> 13), 3266489909)) >>> 0) / 4294967296;
const shade = (hex, f) => {                          // lighten (f > 0) or darken (f < 0) a #rrggbb colour
  const n = parseInt(hex.slice(1), 16), c = [n >> 16, (n >> 8) & 255, n & 255]
    .map(v => Math.round(Math.max(0, Math.min(255, f > 0 ? v + (255 - v) * f : v * (1 + f)))));
  return `rgb(${c.join(',')})`;
};
export function coverColor(e) { return e.spine?.color || COVERS[hash(e.slug || e.id) % COVERS.length]; }

let stacks = null;
export function loadStacks() {
  return stacks ??= fetch(new URL('books/writeups.json', import.meta.url)).then(r => r.ok ? r.json() : []).catch(() => []);
}

// ---- drawing ------------------------------------------------------------------------------------------
function canvas(w, h) { const c = document.createElement('canvas'); c.width = w; c.height = h; return [c, c.getContext('2d')]; }
function paper(g, w, h, seed) {
  g.fillStyle = '#efe4cc'; g.fillRect(0, 0, w, h);
  const r = rnd(seed);
  for (let i = 0; i < 1400; i++) {                    // fibres and foxing, faint
    g.fillStyle = `rgba(${120 + r() * 60 | 0},${95 + r() * 40 | 0},${60 + r() * 30 | 0},${.025 + r() * .04})`;
    const x = r() * w, y = r() * h, s = 1 + r() * (w / 260);
    g.fillRect(x, y, s, s * (.3 + r()));
  }
  const v = g.createRadialGradient(w / 2, h / 2, Math.min(w, h) * .35, w / 2, h / 2, Math.max(w, h) * .75);
  v.addColorStop(0, 'rgba(0,0,0,0)'); v.addColorStop(1, 'rgba(110,80,40,.22)');
  g.fillStyle = v; g.fillRect(0, 0, w, h);
}
function leather(g, w, h, color, seed) {
  g.fillStyle = color; g.fillRect(0, 0, w, h);
  const r = rnd(seed);
  for (let i = 0; i < 2600; i++) {                    // grain
    g.fillStyle = r() < .5 ? `rgba(0,0,0,${.05 + r() * .08})` : `rgba(255,240,210,${.02 + r() * .04})`;
    g.fillRect(r() * w, r() * h, 1 + r() * (w / 180), 1 + r() * (w / 180));
  }
  const v = g.createRadialGradient(w / 2, h / 2, Math.min(w, h) * .2, w / 2, h / 2, Math.max(w, h) * .7);
  v.addColorStop(0, 'rgba(255,230,190,.08)'); v.addColorStop(1, 'rgba(0,0,0,.35)');
  g.fillStyle = v; g.fillRect(0, 0, w, h);
}
function gilt(g, x0, y0, x1, y1) {
  const gr = g.createLinearGradient(x0, y0, x1, y1);
  gr.addColorStop(0, '#b98b3a'); gr.addColorStop(.45, '#f0cf86'); gr.addColorStop(.55, '#d9ac52'); gr.addColorStop(1, '#a87b30');
  return gr;
}
function wrap(g, text, maxw) {
  const words = String(text).split(/\s+/), lines = []; let cur = '';
  for (const w of words) { const t = cur ? cur + ' ' + w : w; if (g.measureText(t).width <= maxw || !cur) cur = t; else { lines.push(cur); cur = w; } }
  if (cur) lines.push(cur);
  return lines;
}
function fit(g, text, font, size, maxw, maxlines, min) {
  for (; size >= min; size--) { g.font = font.replace('$', size); const l = wrap(g, text, maxw); if (l.length <= maxlines) return [size, l]; }
  g.font = font.replace('$', min); const l = wrap(g, text, maxw).slice(0, maxlines);
  if (l.length) l[l.length - 1] = l[l.length - 1].replace(/\s*\S*$/, '') + '…';
  return [min, l];
}

function cover(e, back, k) {
  const [c, g] = canvas(PW * k, PH * k), col = coverColor(e);
  leather(g, c.width, c.height, col, hash(e.slug) + (back ? 7 : 0));
  g.strokeStyle = gilt(g, 0, 0, c.width, c.height); g.lineWidth = 3 * k;
  g.strokeRect(26 * k, 26 * k, c.width - 52 * k, c.height - 52 * k);
  g.lineWidth = 1.2 * k; g.strokeRect(36 * k, 36 * k, c.width - 72 * k, c.height - 72 * k);
  if (back) return c;
  const bx = 80 * k, bw = c.width - 160 * k, by = 220 * k;
  g.textAlign = 'center';
  const [size, lines] = fit(g, e.title.toUpperCase(), `600 $px ${SERIF}`, 40 * k, bw - 40 * k, 5, 18 * k);
  const bh = lines.length * size * 1.18 + 120 * k;
  g.lineWidth = 1.5 * k; g.strokeStyle = gilt(g, bx, by, bx + bw, by + bh); g.strokeRect(bx, by, bw, bh);
  g.fillStyle = gilt(g, bx, by, bx + bw, by + bh);
  lines.forEach((l, i) => g.fillText(l, c.width / 2, by + 50 * k + i * size * 1.18 + size * .8));
  const ry = by + 50 * k + lines.length * size * 1.18 + 16 * k;
  g.fillRect(c.width / 2 - 40 * k, ry, 80 * k, 1.5 * k);
  g.font = `italic ${24 * k}px ${SERIF}`; g.fillText(e.date || '', c.width / 2, ry + 40 * k);
  return c;
}
function marbled(e, k) {
  const [c, g] = canvas(PW * k, PH * k), r = rnd(hash(e.slug) ^ 0x5bd1e995);
  const base = coverColor(e), pal = [shade(base, .45), shade(base, -.1), '#d9c9a6', shade(base, .25), shade(base, -.35)];
  g.fillStyle = shade(base, .3); g.fillRect(0, 0, c.width, c.height);
  for (let band = 0; band < 70; band++) {             // combed bands, waved twice: a plain Turkish-style marble
    g.strokeStyle = pal[band % pal.length]; g.lineWidth = (6 + r() * 16) * k; g.globalAlpha = .35 + r() * .3;
    const y0 = band / 70 * c.height, a1 = 8 + r() * 18, f1 = .01 + r() * .02, a2 = 3 + r() * 6;
    g.beginPath();
    for (let x = 0; x <= c.width; x += 6 * k) {
      const y = y0 + Math.sin(x * f1 / k + band) * a1 * k + Math.sin(x * .09 / k) * a2 * k;
      x ? g.lineTo(x, y) : g.moveTo(x, y);
    }
    g.stroke();
  }
  g.globalAlpha = 1;
  return c;
}
function blank(e, k, seed = 9) { const [c, g] = canvas(PW * k, PH * k); paper(g, c.width, c.height, hash(e.slug) + seed); return c; }
function titleLeaf(e, k) {
  const [c, g] = canvas(PW * k, PH * k); paper(g, c.width, c.height, hash(e.slug) + 3);
  const m = 70 * k, w = c.width - 2 * m; g.textAlign = 'center'; g.fillStyle = '#2b2116';
  const [size, lines] = fit(g, e.title, `700 $px ${SERIF}`, 34 * k, w, 5, 18 * k);
  let y = 150 * k;
  for (const l of lines) { g.fillText(l, c.width / 2, y); y += size * 1.22; }
  y += 18 * k; g.font = `italic ${24 * k}px ${SERIF}`; g.fillText(e.date || '', c.width / 2, y);
  y += 36 * k; g.font = `${20 * k}px ${SERIF}`; g.fillStyle = '#4a3b2a'; g.fillText(e.place || '', c.width / 2, y);
  y += 40 * k; g.fillRect(c.width / 2 - 70 * k, y, 140 * k, 1.2 * k);
  if (e.shelf) { y += 50 * k; g.font = `${18 * k}px ${SERIF}`; for (const l of wrap(g, e.shelf, w).slice(0, 4)) { g.fillText(l, c.width / 2, y); y += 26 * k; } }
  if (e.outcome || e.kind === 'unsolved') {
    y += 40 * k; g.font = `italic ${20 * k}px ${SERIF}`; g.fillStyle = '#7a2e1c';
    for (const l of wrap(g, e.kind === 'unsolved' && !e.outcome ? 'Not solved' : e.outcome, w)) { g.fillText(l, c.width / 2, y); y += 28 * k; }
  }
  g.fillStyle = '#6a5a46'; g.font = `${13 * k}px ${SERIF}`;
  let cy = c.height - 190 * k;
  if (e.credit) for (const l of wrap(g, 'Images: ' + e.credit, w).slice(0, 5)) { g.fillText(l, c.width / 2, cy); cy += 19 * k; }
  g.font = `italic ${13 * k}px ${SERIF}`; g.fillText('Bound in the reading room from the Cyphersolver write-up', c.width / 2, c.height - 70 * k);
  g.font = `${13 * k}px ${SERIF}`; g.fillText(`Write-up: ${e.slug}.html`, c.width / 2, c.height - 48 * k);
  return c;
}
function noteLeaf(e, k) {
  const [c, g] = canvas(PW * k, PH * k); paper(g, c.width, c.height, hash(e.slug) + 5);
  g.textAlign = 'center'; g.fillStyle = '#3a2d20';
  g.font = `italic ${22 * k}px ${SERIF}`;
  let y = 380 * k;
  for (const l of wrap(g, 'The write-up has no photograph of the cipher to bind here.', c.width - 160 * k)) { g.fillText(l, c.width / 2, y); y += 32 * k; }
  y += 24 * k; g.font = `${19 * k}px ${SERIF}`;
  for (const l of wrap(g, 'Its texts and its key are at the table: open Decipher to read the cipher word by word.', c.width - 160 * k)) { g.fillText(l, c.width / 2, y); y += 28 * k; }
  return c;
}
async function figurePage(e, fig, k) {
  const [c, g] = canvas(PW * k, PH * k); paper(g, c.width, c.height, hash(fig.src));
  const img = await new Promise((res, rej) => { const i = new Image(); i.onload = () => res(i); i.onerror = rej; i.src = fig.url; });
  const mx = 34 * k, mt = 40 * k, w = c.width - 2 * mx;
  g.font = `${15 * k}px ${SERIF}`;
  const cap = fig.caption ? wrap(g, fig.caption, w - 20 * k) : [];
  const capLines = cap.slice(0, 14); if (cap.length > 14) capLines[13] = capLines[13].replace(/\s*\S*$/, '') + '…';
  const capH = capLines.length ? capLines.length * 15 * k * 1.32 + 30 * k : 0;
  const foot = 90 * k, bh = c.height - mt - foot - capH;
  const r = Math.min(w / img.width, bh / img.height), nw = img.width * r, nh = img.height * r;
  const x = (c.width - nw) / 2, y = mt + (capLines.length ? 0 : (bh - nh) / 2);
  g.fillStyle = 'rgba(60,45,30,.28)'; g.filter = `blur(${5 * k}px)`; g.fillRect(x + 4 * k, y + 6 * k, nw, nh); g.filter = 'none';
  g.drawImage(img, x, y, nw, nh);
  let yy = y + nh + 30 * k;
  g.fillStyle = '#30241a'; g.textAlign = 'left'; g.font = `${15 * k}px ${SERIF}`;
  for (const l of capLines) { g.fillText(l, mx + 10 * k, yy); yy += 15 * k * 1.32; }
  g.textAlign = 'center';
  const cy = Math.max(yy + 14 * k, c.height - foot + 20 * k);
  const [ls, ll] = fit(g, fig.label, `700 $px ${SERIF}`, 16 * k, w, 1, 10 * k); g.fillStyle = '#342619'; g.fillText(ll[0] || '', c.width / 2, cy);
  const [cs, cl] = fit(g, fig.credit, `italic $px ${SERIF}`, 12.5 * k, w, 2, 9 * k); g.fillStyle = '#5c4c3a';
  cl.forEach((l, i) => g.fillText(l, c.width / 2, cy + 22 * k + i * cs * 1.3));
  return c;
}
function spine(e, k = 1) {
  const [c, g] = canvas(260 * k, 1040 * k), col = coverColor(e);
  leather(g, c.width, c.height, col, hash(e.slug) + 11);
  g.fillStyle = gilt(g, 0, 0, c.width, c.height);
  for (const y of [70, 90, 950, 970]) g.fillRect(30 * k, y * k, c.width - 60 * k, 3 * k);
  g.save(); g.translate(c.width / 2, c.height / 2); g.rotate(Math.PI / 2); g.textAlign = 'center';
  const [size, lines] = fit(g, (e.shortTitle || e.title).toUpperCase(), `700 $px ${SERIF}`, 54 * k, 780 * k, 2, 26 * k);
  lines.forEach((l, i) => g.fillText(l, 0, (i - (lines.length - 1) / 2) * size * 1.1 + size * .35));
  g.restore();
  g.font = `italic ${30 * k}px ${SERIF}`; g.textAlign = 'center'; g.fillText((e.date || '').slice(0, 12), c.width / 2, 900 * k);
  return c;
}
function stack(k = 1) {                                // the page edges seen from the side: thin cream lines
  const [c, g] = canvas(784, 1280), r = rnd(4242);
  g.fillStyle = '#e8dcc0'; g.fillRect(0, 0, c.width, c.height);
  for (let x = 0; x < c.width; x += 2) { g.fillStyle = `rgba(110,85,50,${.05 + r() * .12})`; g.fillRect(x, 0, 1, c.height); }
  return c;
}
const toURL = c => new Promise(res => c.toBlob(b => res(URL.createObjectURL(b)), 'image/jpeg', .86));

// ---- the faces a shelf needs, without opening the book ----------------------------------------------------
export function shelfFaces(e) {
  return { spine: toURL(spine(e, .5)), front: toURL(cover(e, false, .5)), back: toURL(cover(e, true, .5)) };
}

// ---- a whole book --------------------------------------------------------------------------------------
async function figuresOf(slug) {
  const page = await fetch(new URL(`../${slug}.html`, import.meta.url)).then(r => r.ok ? r.text() : '');
  const doc = new DOMParser().parseFromString(page, 'text/html');
  const out = [], seen = new Set();
  for (const f of doc.querySelectorAll('figure')) {
    if (f.closest('.party') || f.classList.contains('party')) continue;
    const img = f.querySelector('img'), src = img?.getAttribute('src') || '';
    if (!src || src.includes('/') || src.startsWith('portrait_') || !/\.(jpe?g|png)$/i.test(src) || seen.has(src)) continue;
    const credit = (f.querySelector('.credit')?.textContent || '').replace(/^(Images?|Photo|Source)s?:\s*/i, '').trim();
    if (!credit) continue;
    const capEl = f.querySelector('figcaption')?.cloneNode(true);
    capEl?.querySelectorAll('.credit').forEach(x => x.remove());
    const caption = (capEl?.textContent || '').replace(/\s+/g, ' ').trim().replace(credit, '').replace(/[\s.;]+$/, '');
    seen.add(src);
    // the caption's first sentence, not cut at an abbreviation (f. 57, S. Tomokiyo)
    const first = (caption.split(/(?<=[a-z)\]]{2}[.:;])\s+(?=[A-Z(\[])/)[0] || '').replace(/[:;.]$/, '');
    out.push({ src, url: new URL(`../${src}`, import.meta.url).href, caption: caption.slice(0, 600), credit,
      label: first ? (first.length > 72 ? first.slice(0, 70) + '…' : first) : `Figure ${out.length + 1}` });
  }
  const shelf = [...doc.querySelectorAll('.glance, .gl')].map(x => x.textContent).join(' ').match(/(?:Shelfmark|Shelf mark|Source)[:\s]+([^\n·]{4,120})/i)?.[1]?.trim();
  return { figures: out.slice(0, 16), shelf };
}

export async function makeGenBook(id) {
  const list = await loadStacks();
  const e = { ...(list.find(b => b.id === id) || { id, slug: id.replace(/^w-/, ''), title: id.replace(/^w-/, '') }) };
  const { figures, shelf } = await figuresOf(e.slug);
  e.shelf = e.shelf || shelf || null;
  e.credit = [...new Set(figures.map(f => f.credit.replace(/[.\s]+$/, '')))].join('; ').slice(0, 300);
  // the page list, in the form build.py writes: boards, title leaf, the figures, a blank if odd, boards, spine
  const faces = [], draw = new Map();
  let n = 0;
  const add = (label, fn, extra = {}) => { const id = 'p' + String(n++).padStart(3, '0'); draw.set(id, fn); return { id, label, ...extra }; };
  const leaves = [];
  leaves.push({ folio: 'cover', front: add('Front cover (outside)', k => cover(e, false, k)), back: add('Front cover (inside)', k => marbled(e, k)), board: true });
  leaves.push({ folio: 'title', front: add('Title leaf', k => titleLeaf(e, k)), back: add('Title leaf verso (blank)', k => blank(e, k, 8)) });
  for (const f of figures) faces.push(add(f.label, k => figurePage(e, f, k), { credit: f.credit }));
  // a write-up with no figure: one leaf with a note, so the book has the two paper leaves the model needs
  if (!faces.length) faces.push(add('Note', k => noteLeaf(e, k)), add('Blank', k => blank(e, k)));
  if (faces.length % 2) faces.push(add('Blank', k => blank(e, k)));
  for (let i = 0; i < faces.length; i += 2) leaves.push({ folio: i / 2 + 1, front: faces[i], back: faces[i + 1] });
  leaves.push({ folio: 'back cover', front: add('Back cover (inside)', k => marbled(e, k)), back: add('Back cover (outside)', k => cover(e, true, k)), board: true });
  const sp = add('Spine', () => spine(e));
  const pages = [...leaves, { spine: { id: sp.id, label: 'Spine' } }];
  // a plain rectangular leaf (build.py rect_mesh) for every paper leaf
  const V = [], I = [], NX = 30, NY = 44;
  for (let j = 0; j <= NY; j++) for (let i = 0; i <= NX; i++) { const x = +(450 * i / NX).toFixed(2), y = +(650 * j / NY).toFixed(2); V.push([x, y, x, y]); }
  const at = (i, j) => j * (NX + 1) + i;
  for (let j = 0; j < NY; j++) for (let i = 0; i < NX; i++) I.push(at(i, j), at(i, j + 1), at(i + 1, j), at(i + 1, j), at(i, j + 1), at(i + 1, j + 1));
  const loop = [];
  for (let j = 0; j <= NY; j++) loop.push(at(0, j));
  for (let i = 1; i <= NX; i++) loop.push(at(i, NY));
  for (let j = NY - 1; j >= 0; j--) loop.push(at(NX, j));
  for (let i = NX - 1; i > 0; i--) loop.push(at(i, 0));
  const mesh = { vertices: V, indices: I, borders: [loop] };
  const cutMeshes = Object.fromEntries(leaves.filter(l => !l.board).map(l => [l.front.id, mesh]));
  const nleaves = leaves.length;
  const config = {
    title: e.title, shortTitle: e.shortTitle, direction: 'ltr', gen: true,
    dims: { leafAspect: .692, coverToLeafHeight: 1.04, coverToLeafWidth: 1.05, pagesThickness: Math.max(.03, +(.004 * nleaves).toFixed(3)),
      boardThickness: .02, heightMm: 260 + hash(e.slug) % 70 },
    credit: e.credit || 'see the write-up', slug: e.slug, kind: e.kind, date: e.date, place: e.place, shelfmark: e.shelf,
    outcome: e.outcome, leafCount: nleaves, imagePages: figures.length,
  };
  // the viewer asks for 'gen:pages/<id>.jpg', 'gen:detail/<id>.jpg' or 'gen:stack-left.jpg': drawn now, as a blob URL
  const cache = new Map();
  async function render(path) {
    if (cache.has(path)) return cache.get(path);
    const m = path.match(/^gen:(pages|detail)\/(p\d+)\.jpg$/);
    const p = (async () => {
      if (!m) return toURL(stack());
      const fn = draw.get(m[2]); if (!fn) throw new Error('no page ' + m[2]);
      return toURL(await fn(m[1] === 'detail' ? DW / PW : 1));
    })();
    cache.set(path, p);
    return p;
  }
  return { entry: e, config, pages, cutMeshes, render };
}
