// Reading and analysis tools around the 3D book (book.js stays the main view).
// Reader (flat, zoomable spread), page grid, text panel, search, compare, a leaf held in the hand,
// bookmarks, go to folio, keyboard help, and the state in the URL hash.
// book.js publishes window.bookViewer and fires 'book-opening' whenever the opening changes.
import * as THREE from 'three';
import { OrbitControls } from 'three/addons/OrbitControls.js';

const B = window.bookViewer || await new Promise(r => addEventListener('book-ready', () => r(window.bookViewer), { once: true }));
const $ = (sel, root = document) => root.querySelector(sel);
const h = (tag, attrs = {}, ...kids) => {
  const e = document.createElement(tag);
  for (const [k, v] of Object.entries(attrs)) {
    if (v == null || v === false) continue;
    if (k.startsWith('on')) e.addEventListener(k.slice(2), v);
    else if (k === 'text') e.textContent = v;
    else if (k === 'html') e.innerHTML = v;
    else e.setAttribute(k, v === true ? '' : v);
  }
  for (const k of kids.flat()) if (k != null && k !== false) e.append(k.nodeType ? k : document.createTextNode(k));
  return e;
};
const isLJS = B.book === 'ljs51';
const N = B.N, P = B.pages;
const img = (id, size = 'detail') => `${B.BASE}${size}/${id}.jpg`;
const lbl = p => p ? p.label.replace(/^fol\. /, 'f. ') : '';

// ---- openings and pages -------------------------------------------------------------------------------
// Opening c shows the back of leaf c-1 and the front of leaf c. LJS 51 reads right to left, so the
// page read first (back of c-1) is on the right.
function spread(c) {
  const prev = c > 0 ? P[c - 1].back : null;
  const next = c < N ? P[c].front : null;
  return { first: prev, second: next, left: B.rtl ? next : prev, right: B.rtl ? prev : next };
}
const openingOf = new Map();
P.forEach((p, i) => { openingOf.set(p.front.id, i); openingOf.set(p.back.id, i + 1); });
const pageById = new Map();
P.forEach(p => { pageById.set(p.front.id, p.front); pageById.set(p.back.id, p.back); });
function openingLabel(c) {
  const s = spread(c);
  if (c === 0) return 'Closed · front cover';
  if (c === N) return 'Closed · back cover';
  return [s.first, s.second].filter(Boolean).map(lbl).join(' · ');
}
// "12r", "f. 12v", "fol. 3r", "o40" / "opening 40", a chain id "6r.11", or a bare folio number
function resolve(q) {
  q = q.trim().toLowerCase().replace(/^(fol\.?|f\.?|folio)\s*/, '');
  let m;
  if ((m = q.match(/^(?:o|opening)\s*(\d+)$/))) return Math.min(N, +m[1]);
  if ((m = q.match(/^(\d+)\s*([rv])(?:\.(\d+))?$/))) {
    const want = `fol. ${+m[1]}${m[2]}`;
    for (const [id, p] of pageById) if (p.label.toLowerCase() === want) return openingOf.get(id);
  }
  if ((m = q.match(/^(\d+)$/))) {
    for (const [id, p] of pageById) if (p.label.toLowerCase() === `fol. ${+m[1]}r`) return openingOf.get(id);
    return Math.min(N, +m[1]);
  }
  for (const [id, p] of pageById) if (p.label.toLowerCase().includes(q)) return openingOf.get(id);
  return null;
}

// ---- data (LJS 51 only; each file is fetched the first time a tool needs it) ---------------------------
const cache = {};
// the data files are fetched with tools.js's own version (?v=, set by the site build from their content), so a
// browser never mixes a new page with old data
const VER = new URL(import.meta.url).search;
const url = name => new URL(name, import.meta.url).href + VER;
const data = name => cache[name] ??= fetch(url(name)).then(r => r.ok ? r.json() : {}).catch(() => ({}));
const hue = id => { let x = 0; for (const ch of id) x = (x * 31 + ch.charCodeAt(0)) % 360; return x; };
const pageOfNumber = n => '0084_' + String(n).padStart(4, '0');
// Data the synchronous painters need, loaded once (LJS 51 only).
const D = {};
const ready = () => D.ok ??= Promise.all(['chains.json', 'signs.json', 'translations.json', 'decipher.json', 'families.json', '../ljs51-signs/catalogue.json', '../ljs51-signs/shape_of.json'].map(data))
  .then(([chains, signs, trans, dec, fam, cat, sho]) => Object.assign(D, { chains, signs, trans, dec, fam, cat, shapeOf: sho.shapes || {} }));
// a sign's shape across the book (../ljs51-signs/shapes.html), from shape_of.json: [shape id, ciphers]
const shapeLink = (chain, lab) => { const sh = D.shapeOf?.[chain + '/' + lab];
  return sh ? h('a', { href: `../ljs51-signs/shapes.html#shape-${sh[0]}`, target: '_blank', title: `the same shape in ${sh[1]} ciphers`, style: 'color:var(--accent)', text: `${sh[0]} · ${sh[1]}` })
    : Object.keys(D.shapeOf || {}).some(k => k.startsWith(chain + '/')) ? h('span', { class: 'muted', text: 'own' })
    : h('span', { class: 'muted', text: 'not grouped', title: 'this cipher was added after the shape grouping' }); };
// a sign's place in its page's glyph sprite: signs counted line by line in signs.json order
function tileOf(id, r, k) { const rows = D.signs?.[id] || []; let i = 0; for (let j = 0; j < r; j++) i += rows[j][3].length; return i + k; }
function glyphStyle(id, i, px = 44) {
  const s = px / 32;
  return `background:#fff url(${B.BASE}glyphs/${id}.jpg${VER}) ${-(i % 16) * 32 * s}px ${-Math.floor(i / 16) * 32 * s}px / ${16 * 32 * s}px auto;width:${px}px;height:${px}px`;
}
// Boxes of each chain on a page. A chain with lines named by its transcription (decipher.json) is boxed on exactly
// those lines; otherwise on the segmenter's cipher lines in its recorded range. A recorded range with no boxed and no
// cipher line is where the chain's plaintext (or the compiler's answer) runs on, boxed as plaintext.
function chainBoxes(id) {
  const rows = (D.signs?.[id] || []).filter(r => r[1] !== 'void'), named = D.dec?.pages?.[id]?.chainLines || {}, out = [];
  const runsOf = lines => { const runs = []; for (const r of lines) { const run = runs[runs.length - 1]; if (run && r[0] - run[run.length - 1][0] === 1) run.push(r); else runs.push([r]); } return runs; };
  const push = (ch, run, plain, range) => out.push({ chain: ch.id, plain, first: !out.some(o => o.chain === ch.id && o.plain === plain), range, plaintext: !!ch.plaintext,
    box: [Math.min(...run.map(r => r[2][0])), Math.min(...run.map(r => r[2][1])), Math.max(...run.map(r => r[2][2])), Math.max(...run.map(r => r[2][3]))] });
  for (const ch of D.chains?.[id] || []) {
    const mine = named[ch.id] ? rows.filter(r => named[ch.id].includes(r[0])) : null;
    if (mine) for (const run of runsOf(mine)) push(ch, run, false, [run[0][0], run[run.length - 1][0]]);
    for (const [a, z] of ch.ranges) {
      if (a == null) continue;
      const taken = new Set(Object.entries(named).filter(([c]) => c !== ch.id).flatMap(([, ls]) => ls));
      const inRange = rows.filter(r => r[0] >= a && r[0] <= z && !taken.has(r[0]));   // not lines another chain names
      const cipher = inRange.filter(r => r[1] === 'cipher');
      if (mine && inRange.some(r => named[ch.id].includes(r[0]))) continue;
      if (!cipher.length) { for (const run of runsOf(inRange)) push(ch, run, true, [a, z]); }
      else if (!mine) for (const run of runsOf(cipher)) push(ch, run, false, [a, z]);
    }
  }
  return out;
}

// ---- state in the hash: #o=40&v=reader&b=12&t=1&s=1 ---------------------------------------------------
const state = { view: null, b: null, text: false, signs: false, letters: false, marks: false, flash: null, step: null };   // step: null = every letter; n = the first n signs of the open spread
function writeHash() {
  const q = new URLSearchParams();
  q.set('o', B.current);
  if (state.view) q.set('v', state.view);
  if (state.view === 'compare' && state.b != null) q.set('b', state.b);
  if (state.text) q.set('t', 1);
  if (state.signs) q.set('s', 1);
  if (state.letters) q.set('d', 1);
  if (state.marks) q.set('m', 1);
  history.replaceState(null, '', '#' + q);
}

// ---- styles -----------------------------------------------------------------------------------------------
document.head.append(h('style', { text: `
  #toolrow { margin-top:8px; flex-wrap:wrap; gap:6px; }
  #toolrow button { font-size:12.5px; padding:4px 9px; }
  #toolrow button[aria-pressed=true] { color:#1d160d; background:var(--accent); border-color:var(--accent); }
  body.embed #toolrow { display:none; }
  .ov { position:fixed; inset:0; z-index:50; background:#0e0c0a; color:var(--ink); display:flex; flex-direction:column; }
  .ov[hidden], .drawer[hidden] { display:none; }
  @media (min-width:900px) { body.text-open .ov { right:min(440px,94vw); } }
  .ov-head { display:flex; align-items:center; gap:10px; padding:10px 14px; border-bottom:1px solid var(--line); flex-wrap:wrap; }
  .ov-head h2 { margin:0; font-size:15px; font-weight:600; margin-right:auto; }
  .ov-head .sub { margin:0; }
  .ov-body { flex:1; min-height:0; position:relative; overflow:hidden; }
  .stage { position:absolute; inset:0; overflow:hidden; cursor:grab; touch-action:none; }
  .stage.dragging { cursor:grabbing; }
  .zoomer { position:absolute; left:0; top:0; transform-origin:0 0; display:flex; gap:6px; }
  .pg { position:relative; background:#2a241d; box-shadow:0 4px 24px rgba(0,0,0,.5); }
  .pg img { display:block; width:100%; height:100%; user-select:none; -webkit-user-drag:none; }
  .pg .cap { position:absolute; bottom:-22px; left:0; right:0; text-align:center; font-size:12px; color:var(--dim); }
  .pg.blank { background:transparent; box-shadow:none; }
  .hl { position:absolute; border:2px solid hsla(var(--h),80%,62%,.9); background:hsla(var(--h),80%,55%,.10); border-radius:3px; cursor:pointer; }
  .hl:hover, .hl.on { background:hsla(var(--h),80%,55%,.26); }
  .hl.plain { border-style:dashed; background:transparent; }
  .hl.plain .tag { background:hsla(var(--h),40%,35%,.9); }
  .hl .tag { position:absolute; top:-17px; right:0; font:11px/1.3 system-ui,sans-serif; padding:0 4px; border-radius:3px;
    background:hsla(var(--h),70%,40%,.95); color:#fff; white-space:nowrap; }
  .sg { position:absolute; border:1px solid rgba(255,214,120,.6); cursor:pointer; }
  .sg.on { border-color:hsla(var(--h),85%,55%,.85); }
  .sg:hover { background:rgba(255,230,140,.25); }
  .sg.doubt { border-style:dashed; } .sg.doubt .lt { opacity:.55; }
  .sg.cur { background:rgba(255,196,60,.42); outline:2px solid #e08a00; outline-offset:1px; z-index:2; }
  #stepbar { margin-top:8px; gap:6px; align-items:center; flex-wrap:wrap; }
  #stepbar[hidden] { display:none; }
  #stepbar button { font-size:12.5px; padding:4px 9px; }
  #stepbar .stepinfo { font-size:12px; color:var(--dim); }
  #stepbar .steptext { font:19px/1.2 "Amiri","Noto Naskh Arabic","Traditional Arabic",serif; color:var(--ink); max-width:100%; overflow:hidden; white-space:nowrap; }
  body.embed #stepbar { display:none; }
  .sg.same { background:hsla(var(--h),90%,60%,.33); border-width:2px; }
  .sg.flash { outline:3px solid #ffe14d; outline-offset:2px; animation:flash 1s ease-in-out 4; }
  @keyframes flash { 50% { outline-color:transparent; } }
  .lt { position:absolute; left:50%; bottom:100%; transform:translateX(-50%); margin-bottom:1px; pointer-events:none;
    font:600 22px/1.05 "Amiri","Noto Naskh Arabic","Traditional Arabic",serif; color:hsl(var(--h),75%,22%);
    background:rgba(255,250,236,.9); border:1px solid hsla(var(--h),70%,45%,.6); border-radius:4px; padding:0 3px; white-space:nowrap; }
  .gl { display:inline-block; vertical-align:middle; border-radius:3px; border:1px solid var(--line); }
  .nb { display:grid; grid-template-columns:repeat(auto-fill,minmax(96px,1fr)); gap:8px; margin-top:8px; }
  .nb button { display:flex; flex-direction:column; align-items:center; gap:3px; padding:6px 4px; white-space:normal; font-size:11.5px; }
  .nb .ar, .modal .ar { font-family:"Amiri","Noto Naskh Arabic",serif; font-size:17px; }
  .modal a { color:var(--accent); }
  .sim { display:flex; flex-wrap:wrap; gap:5px; margin-top:4px; }
  .sim button { font-size:12px; padding:2px 7px; }
  .tr { position:absolute; border:1px dashed rgba(170,210,255,.8); pointer-events:none; }
  .compare { display:grid; grid-template-columns:1fr 1fr; height:100%; }
  .compare > div { position:relative; display:flex; flex-direction:column; min-width:0; border-left:1px solid var(--line); }
  .compare .ov-head { padding:6px 10px; }
  .grid { position:absolute; inset:0; overflow:auto; padding:14px; display:grid; gap:14px 10px;
    grid-template-columns:repeat(auto-fill,minmax(150px,1fr)); align-content:start; }
  .op { display:flex; gap:2px; flex-direction:${B.rtl ? 'row-reverse' : 'row'}; padding:5px; border-radius:6px; border:1px solid transparent;
    cursor:pointer; position:relative; justify-content:center; background:rgba(239,230,212,.03); }
  .op:hover { border-color:var(--line); } .op.cur { border-color:var(--accent); }
  .op img { width:calc(50% - 1px); aspect-ratio:${B.aspect.toFixed(3)}; object-fit:cover; background:#2a241d; }
  .op .n { position:absolute; left:6px; right:6px; bottom:-15px; font-size:11px; color:var(--dim); text-align:center; white-space:nowrap; overflow:hidden; text-overflow:ellipsis; }
  .op .badges { position:absolute; top:7px; left:7px; display:flex; gap:3px; }
  .badge { font:10.5px/1.4 system-ui,sans-serif; padding:0 4px; border-radius:3px; background:rgba(20,17,14,.85); color:var(--ink); }
  .badge.star { color:var(--accent); }
  .drawer { position:fixed; top:0; right:0; bottom:0; width:min(440px,94vw); z-index:55; background:rgba(20,17,14,.97);
    border-left:1px solid var(--line); display:flex; flex-direction:column; }
  .drawer .ov-body { overflow:auto; padding:12px 16px 40px; }
  .drawer h3 { font-size:14px; margin:18px 0 6px; color:var(--accent); font-weight:600; }
  .chain { border:1px solid var(--line); border-left:4px solid hsl(var(--h),70%,55%); border-radius:6px; padding:8px 10px; margin:8px 0; }
  .chain.on { background:rgba(239,230,212,.06); }
  .chain .hd { display:flex; justify-content:space-between; gap:8px; font-size:13px; }
  .chain .ar { font:19px/1.7 "Amiri","Scheherazade New","Noto Naskh Arabic","Traditional Arabic",serif; direction:rtl; text-align:right; margin:6px 0; }
  .chain .en { font-size:13.5px; white-space:pre-line; margin:6px 0; }
  .chain .meta { font-size:12px; color:var(--dim); }
  .chain table { border-collapse:collapse; font-size:12.5px; margin-top:4px; }
  .chain td, .chain th { border-bottom:1px solid var(--line); padding:2px 8px 2px 0; text-align:left; }
  .chain td.l { font-family:"Amiri","Noto Naskh Arabic",serif; font-size:16px; }
  .bar-s { display:inline-block; height:8px; background:var(--accent); opacity:.7; vertical-align:middle; border-radius:2px; }
  .modal { position:fixed; z-index:60; left:50%; top:12vh; transform:translateX(-50%); width:min(620px,94vw); max-height:76vh;
    display:flex; flex-direction:column; background:rgba(20,17,14,.98); border:1px solid var(--line); border-radius:10px; box-shadow:0 20px 60px rgba(0,0,0,.6); }
  .modal[hidden] { display:none; }
  .modal input { font:inherit; font-size:15px; color:var(--ink); background:rgba(239,230,212,.06); border:1px solid var(--line);
    border-radius:7px; padding:8px 10px; width:100%; }
  .modal .ov-body { overflow:auto; padding:6px 14px 14px; }
  .res { display:block; width:100%; text-align:left; white-space:normal; margin:5px 0; padding:7px 9px; }
  .res b { color:var(--accent); font-weight:600; } .res mark { background:rgba(217,166,90,.35); color:inherit; }
  .res .ar { direction:rtl; font-family:"Amiri","Noto Naskh Arabic",serif; font-size:16px; }
  kbd { font:12px system-ui,sans-serif; border:1px solid var(--line); border-bottom-width:2px; border-radius:4px; padding:0 5px; }
  .keys { display:grid; grid-template-columns:auto 1fr; gap:6px 14px; font-size:13.5px; padding:6px 2px; }
  #leafCanvas { position:absolute; inset:0; width:100%; height:100%; display:block; }
  .muted { color:var(--dim); font-size:12.5px; }
` }));

// ---- toolbar ------------------------------------------------------------------------------------------------
const toolrow = h('div', { class: 'row', id: 'toolrow', role: 'toolbar', 'aria-label': 'Reading tools' });
const tools = {};
function tool(id, label, key, title, fn, available = true) {
  if (!available) return;
  const b = h('button', { type: 'button', id: 'tool-' + id, title: `${title} (${key})`, 'aria-keyshortcuts': key, onclick: fn }, label);
  toolrow.append(b); tools[id] = b;
}
$('#bar').append(toolrow);
queueMicrotask(() => toolrow.after(stepbar));

// ---- overlay helpers ------------------------------------------------------------------------------------------
const stack = [];   // open overlays, the top one closes on Esc
function open(el, onClose) { el.hidden = false; stack.push({ el, onClose }); }
function close(el) {
  const k = stack.findIndex(s => s.el === el);
  if (k < 0) return;
  const [s] = stack.splice(k, 1); el.hidden = true; s.onClose?.();
}
function overlay(title) {
  const el = h('section', { class: 'ov', hidden: true, role: 'dialog', 'aria-label': title });
  const head = h('div', { class: 'ov-head' }, h('h2', { text: title }));
  const body = h('div', { class: 'ov-body' });
  head.append(h('button', { type: 'button', title: 'Close (Esc)', onclick: () => close(el) }, 'Close'));
  el.append(head, body); document.body.append(el);
  return { el, head, body };
}
function press(id, on) { tools[id]?.setAttribute('aria-pressed', String(!!on)); }

// ---- the flat spread (reader and compare) ------------------------------------------------------------------
// A stage holds one spread, zoomed with the wheel, + − 0 or pinch, and panned by dragging.
class Spread {
  constructor(host, { onChain } = {}) {
    this.host = host; this.onChain = onChain;
    this.stage = h('div', { class: 'stage' });
    this.zoomer = h('div', { class: 'zoomer' });
    this.stage.append(this.zoomer); host.append(this.stage);
    this.z = 1; this.x = 0; this.y = 0; this.c = -1;
    this.stage.addEventListener('wheel', e => { e.preventDefault(); this.zoomAt(e.deltaY < 0 ? 1.15 : 1 / 1.15, e); }, { passive: false });
    const pts = new Map(); let last = null, pinch = null;
    this.stage.addEventListener('pointerdown', e => {
      if (e.target.closest('.hl, .sg')) return;
      this.stage.setPointerCapture(e.pointerId); pts.set(e.pointerId, e); last = e; this.stage.classList.add('dragging');
    });
    this.stage.addEventListener('pointermove', e => {
      if (!pts.has(e.pointerId)) return;
      pts.set(e.pointerId, e);
      if (pts.size === 2) {
        const [a, b] = [...pts.values()], d = Math.hypot(a.clientX - b.clientX, a.clientY - b.clientY);
        if (pinch) this.zoomAt(d / pinch, { clientX: (a.clientX + b.clientX) / 2, clientY: (a.clientY + b.clientY) / 2 });
        pinch = d; return;
      }
      this.x += e.clientX - last.clientX; this.y += e.clientY - last.clientY; last = e; this.apply();
    });
    const up = e => { pts.delete(e.pointerId); pinch = null; last = [...pts.values()][0] || null; if (!pts.size) this.stage.classList.remove('dragging'); };
    this.stage.addEventListener('pointerup', up); this.stage.addEventListener('pointercancel', up);
    new ResizeObserver(() => this.fit()).observe(this.stage);
  }
  apply() { this.zoomer.style.transform = `translate(${this.x}px,${this.y}px) scale(${this.z})`; }
  zoomAt(f, e) {
    const r = this.stage.getBoundingClientRect();
    const px = (e ? e.clientX - r.left : r.width / 2), py = (e ? e.clientY - r.top : r.height / 2);
    const z = Math.max(this.base * .5, Math.min(this.base * 12, this.z * f));
    this.x = px - (px - this.x) * z / this.z; this.y = py - (py - this.y) * z / this.z; this.z = z; this.apply();
  }
  fit() {
    const r = this.stage.getBoundingClientRect(); if (!r.width) return;
    const W = this.zoomer.offsetWidth, H = this.zoomer.offsetHeight + 28;
    this.base = Math.min(r.width / W, r.height / H) * .96;
    this.z = this.base; this.x = (r.width - W * this.z) / 2; this.y = (r.height - H * this.z) / 2 + 4; this.apply();
  }
  async show(c, { keepZoom = false } = {}) {
    this.c = c;
    const s = spread(c), aspect = B.aspect, PH = 1300, PW = Math.round(PH * aspect);
    this.zoomer.replaceChildren(...[s.left, s.right].map(p => {
      if (!p) return h('div', { class: 'pg blank', style: `width:${PW}px;height:${PH}px` });
      const pg = h('div', { class: 'pg', style: `width:${PW}px;height:${PH}px`, 'data-id': p.id });
      const im = h('img', { alt: p.label, src: img(p.id), draggable: 'false' });
      im.onerror = () => { if (!im.dataset.fb) { im.dataset.fb = 1; im.src = img(p.id, 'pages'); } };
      pg.append(im, h('div', { class: 'cap', text: lbl(p) }));
      return pg;
    }));
    if (!keepZoom) this.fit();
    if (isLJS) this.mark();
  }
  async mark() {
    await ready();
    for (const pg of this.zoomer.querySelectorAll('.pg[data-id]')) {
      const id = pg.dataset.id, rows = D.signs[id] || [], dp = D.dec.pages?.[id] || {};
      pg.querySelectorAll('.hl,.sg,.tr').forEach(e => e.remove());
      const pos = b => `left:${b[0] * 100}%;top:${b[1] * 100}%;width:${(b[2] - b[0]) * 100}%;height:${(b[3] - b[1]) * 100}%;`;
      for (const cb of chainBoxes(id)) {
        const el = h('div', { class: 'hl' + (cb.plain ? ' plain' : ''), style: pos(cb.box) + `--h:${hue(cb.chain)}`, 'data-chain': cb.chain,
          title: cb.plain ? `${cb.chain}: its plaintext or the compiler's answer, lines ${cb.range[0]}–${cb.range[1]}`
            : `${cb.chain}, lines ${cb.range[0]}–${cb.range[1]}${cb.plaintext ? '' : ' · no plaintext'}` });
        if (cb.first) el.append(h('span', { class: 'tag', text: cb.plain ? `${cb.chain} · plaintext` : cb.chain }));
        el.onclick = e => { e.stopPropagation(); this.onChain?.(cb.chain); };
        pg.append(el);
      }
      if (state.signs || state.letters) {
        let tile = 0;
        rows.forEach((row, r) => {
          const cells = dp.lines?.[row[0]];
          row[3].forEach((b, k) => {
            const i = tile++, cell = cells?.[k];
            if (!cell && !(state.signs && row[1] === 'cipher')) return;
            const el = h('div', { class: 'sg' + (cell ? ' on' : '') + (cell?.[3] === 'doubtful' ? ' doubt' : ''), style: pos(b) + (cell ? `--h:${hue(cell[0])}` : ''),
              'data-key': cell ? cell[0] + '|' + cell[1] : '',
              title: cell ? `${cell[0]} · ${cell[1]}${cell[2] ? ' → ' + cell[2] : ''}${cell[3] === 'aligned' ? ' (placed by alignment)' : cell[3] === 'clear' ? ' (the letter written in plain script in place of a sign)' : cell[3] === 'off-key' ? ' (off-key: the plaintext needs this letter here, though the shape is this sign: a slip of the encipherer or a variant)' : cell[3] === 'doubtful' ? ' (doubtful: on this line the glyphs fit their labels poorly; check by eye)' : ''} · click for every snippet of this sign`
                : 'segmented sign · click for look-alikes by shape' });
            if (state.letters && cell?.[2] && stepShown(id, r, k)) el.append(h('span', { class: 'lt', lang: 'ar', text: cell[2] }));
            if (state.letters && stepNow(id, r, k)) el.classList.add('cur');
            el.onmouseenter = () => this.same(cell ? el.dataset.key : null);
            el.onmouseleave = () => this.same(null);
            el.onclick = ev => { ev.stopPropagation(); openGlyph(id, r, k, i); };
            const f = state.flash;
            if (f && f.id === id && f.r === r && f.k === k) el.classList.add('flash');
            pg.append(el);
          });
        });
      }
      if (state.signs) for (const t of D.trans[id] || []) for (const rg of t.regions || []) pg.append(h('div', { class: 'tr', style: pos(rg.box) }));
    }
    this.highlight(highlighted);
  }
  same(key) { this.zoomer.querySelectorAll('.sg.on').forEach(e => e.classList.toggle('same', !!key && e.dataset.key === key)); }
  highlight(id) { this.zoomer.querySelectorAll('.hl').forEach(e => e.classList.toggle('on', e.dataset.chain === id)); }
}
let highlighted = null;

// ---- reader ----------------------------------------------------------------------------------------------------
const reader = overlay('Reader');
const readerTitle = h('span', { class: 'sub' });
const zoomBtns = [['−', 1 / 1.25, 'Zoom out (−)'], ['+', 1.25, 'Zoom in (+)']].map(([t, f, ti]) =>
  h('button', { type: 'button', title: ti, onclick: () => readerSpread.zoomAt(f) }, t));
const prevBtn = h('button', { type: 'button', onclick: () => B.backward() }, B.rtl ? 'Back →' : '← Back');
const nextBtn = h('button', { type: 'button', onclick: () => B.forward() }, B.rtl ? '← Forward' : 'Forward →');
const signsBtn = isLJS ? h('button', { type: 'button', title: 'Show the segmented signs and translated regions (S)', 'aria-pressed': 'false',
  onclick: () => toggleSigns() }, 'Signs') : null;
reader.head.firstChild.after(readerTitle);
const lettersBtn = isLJS ? h('button', { type: 'button', title: 'Write the key letter over every sign of a transcribed chain (D)', 'aria-pressed': 'false',
  onclick: () => toggleLetters() }, 'Decipher') : null;
reader.head.lastChild.before(...(B.rtl ? [nextBtn, prevBtn] : [prevBtn, nextBtn]), ...zoomBtns,
  h('button', { type: 'button', title: 'Fit (0)', onclick: () => readerSpread.fit() }, 'Fit'), signsBtn || '', lettersBtn || '');
const readerSpread = new Spread(reader.body, { onChain: id => { showText(true, id); } });
function toggleReader(on = reader.el.hidden) {
  if (on) { closeViews(); open(reader.el, () => { state.view = null; press('reader', false); writeHash(); }); state.view = 'reader'; press('reader', true); readerSpread.show(B.current); }
  else close(reader.el);
  writeHash();
}
function remark() { if (!reader.el.hidden) readerSpread.mark(); if (!compare.el.hidden) { cmpA.mark(); cmpB.mark(); } }
function toggleSigns(on = !state.signs) {
  state.signs = on; signsBtn?.setAttribute('aria-pressed', String(on));
  remark(); writeHash();
}
// Decipher: the key letter over each sign, in the reader and on the 3D pages.
async function toggleLetters(on = !state.letters) {
  state.letters = on; lettersBtn?.setAttribute('aria-pressed', String(on)); press('decipher', on);
  if (!on) { stopStep(); state.step = null; }
  await ready(); syncStep();
  remark(); await paint3d(); writeHash();
}
// Decipher step by step: the signs of the open spread in reading order (first page, then the second; line by line),
// each lit on the page as its key letter is written over it. Nothing is added: the boxes are signs.json's, the letters
// decipher.json's, the same ones Decipher shows all at once.
let stepList = [], stepAt = new Map(), stepTimer = null, stepHold = 0;
function buildStep(c = B.current) {
  stepList = []; stepAt = new Map();
  const sp = spread(c);
  for (const pg of [sp.first, sp.second]) {
    if (!pg) continue;
    const lines = D.dec?.pages?.[pg.id]?.lines; if (!lines) continue;
    (D.signs?.[pg.id] || []).forEach((row, r) => {
      const line = lines[row[0]]; if (!line) return;
      row[3].forEach((b, k) => { const cell = line[k]; if (!cell?.[2]) return; stepAt.set(`${pg.id}|${r}|${k}`, stepList.length); stepList.push({ id: pg.id, cell }); });
    });
  }
}
const stepShown = (id, r, k) => state.step == null || (stepAt.get(`${id}|${r}|${k}`) ?? -1) < state.step;
const stepNow = (id, r, k) => state.step != null && state.step > 0 && stepAt.get(`${id}|${r}|${k}`) === state.step - 1;
const stepbar = h('div', { class: 'row', id: 'stepbar', hidden: true, role: 'group', 'aria-label': 'Decipher step by step' });
const stepPlay = h('button', { type: 'button', title: 'Write the letters one sign at a time (P)', 'aria-keyshortcuts': 'P', onclick: () => stepTimer ? stopStep() : playStep() }, 'Play');
const stepSpeed = h('select', { 'aria-label': 'Speed', title: 'Speed' }, h('option', { value: '340', text: 'slow' }), h('option', { value: '170', text: 'steady', selected: true }), h('option', { value: '70', text: 'fast' }));
const stepInfo = h('span', { class: 'stepinfo' });
const stepText = h('span', { class: 'steptext', lang: 'ar', dir: 'rtl' });
stepbar.append(h('button', { type: 'button', title: 'Start of the spread', 'aria-label': 'Start of the spread', onclick: () => { stopStep(); setStep(0); } }, '⏮'),
  h('button', { type: 'button', title: 'One sign back (,)', 'aria-label': 'One sign back', onclick: () => { stopStep(); setStep((state.step ?? stepList.length) - 1); } }, '‹'),
  stepPlay,
  h('button', { type: 'button', title: 'One sign on (.)', 'aria-label': 'One sign on', onclick: () => { stopStep(); setStep((state.step ?? stepList.length) + 1); } }, '›'),
  h('button', { type: 'button', title: 'Show every letter', onclick: () => { stopStep(); setStep(null); } }, 'All'),
  stepSpeed, stepInfo, stepText);
stepSpeed.onchange = () => { if (stepTimer) { stopStep(); playStep(); } };
function syncStep() {
  buildStep();
  stepbar.hidden = !(state.letters && isLJS);
  if (state.step != null) state.step = Math.max(0, Math.min(stepList.length, state.step));
  const n = state.step, N2 = stepList.length;
  if (!N2) { stepInfo.textContent = 'no deciphered signs on these pages'; stepText.textContent = ''; stepPlay.disabled = true; return; }
  stepPlay.disabled = false;
  const cur = n ? stepList[n - 1] : null;
  stepInfo.textContent = n == null ? `${N2} signs on these pages` : cur ? `${cur.cell[0]} · sign ${n} of ${N2} · ${cur.cell[1]} → ${cur.cell[2]}` : `sign 0 of ${N2}`;
  // the plaintext of the chain in hand, as far as it has been written
  let text = '';
  if (cur) for (let i = n - 1; i >= 0 && stepList[i].cell[0] === cur.cell[0] && text.length < 60; i--) text = stepList[i].cell[2] + text;
  stepText.textContent = text;
}
function setStep(n) {
  state.step = n == null ? null : Math.max(0, Math.min(stepList.length, n));
  syncStep(); remark(); B.repaint();
}
function stopStep() { clearInterval(stepTimer); stepTimer = null; stepPlay.textContent = 'Play'; stepPlay.setAttribute('aria-pressed', 'false'); }
function playStep() {
  if (!stepList.length) return;
  if (state.step == null || state.step >= stepList.length) setStep(0);
  stepPlay.textContent = 'Pause'; stepPlay.setAttribute('aria-pressed', 'true');
  stepTimer = setInterval(() => {
    if (performance.now() < stepHold) return;                       // a leaf is turning
    if (state.step < stepList.length) { setStep(state.step + 1); return; }
    // the spread is written out: turn to the next one if it has deciphered signs, else stop
    const c = B.current + 1;
    const has = c2 => { const sp = spread(c2); return [sp.first, sp.second].some(pg => pg && D.dec?.pages?.[pg.id]?.lines); };
    if (c <= N && has(c)) { stepHold = performance.now() + 1500; B.jump(c); } else stopStep();
  }, +stepSpeed.value);
}
// Marks on the 3D book: chain boxes (and the letters when Decipher is on); a click on a box opens its text.
async function toggleMarks(on = !state.marks) {
  state.marks = on; press('marks', on);
  await paint3d(); writeHash();
}
async function paint3d() {
  if (!isLJS) return;
  await ready();
  B.annotate(state.marks || state.letters ? paintPage : null);
}
function paintPage(id) {
  const boxes = state.marks ? chainBoxes(id) : [], cells = state.letters ? D.dec.pages?.[id]?.lines : null;
  if (!boxes.length && !cells) return null;
  const W = 900, H = 1300, cv = document.createElement('canvas'); cv.width = W; cv.height = H;
  const ctx = cv.getContext('2d');
  for (const cb of boxes) {
    const [x0, y0, x1, y1] = cb.box, c = hue(cb.chain);
    if (!cb.plain) { ctx.fillStyle = `hsla(${c},80%,55%,.10)`; ctx.fillRect(x0 * W, y0 * H, (x1 - x0) * W, (y1 - y0) * H); }
    ctx.setLineDash(cb.plain ? [10, 7] : []);
    ctx.strokeStyle = `hsla(${c},80%,42%,.9)`; ctx.lineWidth = 3; ctx.strokeRect(x0 * W, y0 * H, (x1 - x0) * W, (y1 - y0) * H);
    ctx.setLineDash([]);
    if (cb.first) {
      ctx.font = '600 19px system-ui, sans-serif'; const tw = ctx.measureText(cb.chain).width + 10;
      ctx.fillStyle = `hsla(${c},70%,36%,.95)`; ctx.fillRect(x1 * W - tw, y0 * H - 24, tw, 22);
      ctx.fillStyle = '#fff'; ctx.fillText(cb.chain, x1 * W - tw + 5, y0 * H - 7);
    }
  }
  if (cells) {
    (D.signs[id] || []).forEach((row, r) => {
      const line = cells[row[0]]; if (!line) return;
      row[3].forEach((b, k) => {
        const cell = line[k]; if (!cell?.[2] || !stepShown(id, r, k)) return;
        if (stepNow(id, r, k)) {
          ctx.fillStyle = 'rgba(255,196,60,.38)'; ctx.fillRect(b[0] * W - 3, b[1] * H - 3, (b[2] - b[0]) * W + 6, (b[3] - b[1]) * H + 6);
          ctx.strokeStyle = 'rgba(190,110,0,.95)'; ctx.lineWidth = 3; ctx.strokeRect(b[0] * W - 3, b[1] * H - 3, (b[2] - b[0]) * W + 6, (b[3] - b[1]) * H + 6);
        }
        const c = hue(cell[0]), cx = (b[0] + b[2]) / 2 * W, top = b[1] * H, size = Math.max(14, Math.min(30, (b[3] - b[1]) * H * .55));
        ctx.font = `600 ${size}px Amiri, "Noto Naskh Arabic", "Traditional Arabic", serif`;
        const tw = ctx.measureText(cell[2]).width + 6;
        ctx.fillStyle = 'rgba(255,250,236,.92)'; ctx.fillRect(cx - tw / 2, top - size - 2, tw, size + 2);
        ctx.fillStyle = cell[3] === 'doubtful' ? `hsla(${c},50%,30%,.55)` : `hsl(${c},75%,22%)`; ctx.textAlign = 'center'; ctx.textBaseline = 'bottom';
        ctx.fillText(cell[2], cx, top - 1); ctx.textAlign = 'start'; ctx.textBaseline = 'alphabetic';
      });
    });
  }
  return cv;
}
B.onPick = at => {
  if (!isLJS || !(state.marks || state.letters) || !D.chains) return false;
  const hit = chainBoxes(at.id).find(b => at.u >= b.box[0] && at.u <= b.box[2] && at.v >= b.box[1] && at.v <= b.box[3]);
  if (!hit) return false;
  showText(true, hit.chain);
  return true;
};

// ---- compare ---------------------------------------------------------------------------------------------------
const compare = overlay('Compare two openings');
const grid2 = h('div', { class: 'compare' });
compare.body.append(grid2);
function pane(name, getC, setC) {
  const box = h('div');
  const title = h('span', { class: 'sub' });
  const input = h('input', { type: 'text', size: 8, placeholder: 'f. 12r', 'aria-label': `Go to, ${name}`,
    style: 'font:inherit;font-size:12.5px;width:80px;padding:3px 6px;color:var(--ink);background:rgba(239,230,212,.06);border:1px solid var(--line);border-radius:6px' });
  input.onkeydown = e => { if (e.key === 'Enter') { const c = resolve(input.value); if (c != null) setC(c); input.value = ''; } };
  const back = h('button', { type: 'button', onclick: () => setC(Math.max(0, getC() - 1)) }, B.rtl ? '→' : '←');
  const fwd = h('button', { type: 'button', onclick: () => setC(Math.min(N, getC() + 1)) }, B.rtl ? '←' : '→');
  const head = h('div', { class: 'ov-head' }, h('h2', { text: name }), title, ...(B.rtl ? [fwd, back] : [back, fwd]), input);
  const body = h('div', { class: 'ov-body' });
  box.append(head, body); grid2.append(box);
  const sp = new Spread(body, { onChain: id => showText(true, id) });
  sp.title = title;
  return sp;
}
const cmpA = pane('A · the book', () => B.current, c => B.goTo(c));
const cmpB = pane('B', () => state.b ?? 0, c => { state.b = c; cmpB.show(c); cmpB.title.textContent = openingLabel(c); writeHash(); });
compare.head.lastChild.before(h('button', { type: 'button', title: 'Swap A and B', onclick: () => {
  const a = B.current; B.jump(state.b ?? 0); state.b = a; cmpB.show(a); cmpB.title.textContent = openingLabel(a); writeHash();
} }, 'Swap'));
function toggleCompare(on = compare.el.hidden) {
  if (on) {
    closeViews(); state.view = 'compare'; press('compare', true);
    open(compare.el, () => { state.view = null; press('compare', false); writeHash(); });
    if (state.b == null) state.b = Math.min(N, B.current + 1);
    cmpA.show(B.current); cmpA.title.textContent = openingLabel(B.current);
    cmpB.show(state.b); cmpB.title.textContent = openingLabel(state.b);
  } else close(compare.el);
  writeHash();
}

// ---- page grid -------------------------------------------------------------------------------------------------
const pagesOv = overlay('Every opening');
const filt = h('select', { 'aria-label': 'Show', style: 'font:inherit;font-size:12.5px;color:var(--ink);background:#1d1914;border:1px solid var(--line);border-radius:6px;padding:3px 6px' },
  h('option', { value: 'all', text: 'All openings' }),
  isLJS ? h('option', { value: 'cipher', text: 'Openings with cipher' }) : null,
  isLJS ? h('option', { value: 'read', text: 'With a plaintext' }) : null,
  h('option', { value: 'star', text: 'Bookmarked' }));
pagesOv.head.lastChild.before(filt);
const gridEl = h('div', { class: 'grid' });
pagesOv.body.append(gridEl);
filt.onchange = () => buildGrid();
async function buildGrid() {
  const chains = isLJS ? await data('chains.json') : {};
  const marks = bookmarks();
  gridEl.replaceChildren();
  for (let c = 0; c <= N; c++) {
    const s = spread(c), ids = [s.first, s.second].filter(Boolean).map(p => p.id);
    const ch = ids.flatMap(id => chains[id] || []);
    const f = filt.value;
    if (f === 'cipher' && !ch.length) continue;
    if (f === 'read' && !ch.some(x => x.plaintext)) continue;
    if (f === 'star' && !marks[c]) continue;
    const thumb = p => {
      if (!p) return h('img', { alt: '', style: 'visibility:hidden' });
      const im = h('img', { alt: p.label, loading: 'lazy', src: isLJS ? img(p.id, 'thumbs') : img(p.id, 'pages') });
      return im;
    };
    const el = h('div', { class: 'op' + (c === B.current ? ' cur' : ''), tabindex: 0, role: 'button', title: openingLabel(c),
      onclick: () => { close(pagesOv.el); B.jump(c); },
      onkeydown: e => { if (e.key === 'Enter') { close(pagesOv.el); B.jump(c); } } },
      thumb(s.first), thumb(s.second),
      h('div', { class: 'n', text: `${c} · ${openingLabel(c)}` }),
      h('div', { class: 'badges' }, marks[c] ? h('span', { class: 'badge star', text: '★' }) : null,
        ch.length ? h('span', { class: 'badge', title: `${ch.length} cipher passage(s)`, text: `${ch.length} cipher` }) : null));
    gridEl.append(el);
  }
  if (!gridEl.children.length) gridEl.append(h('p', { class: 'muted', text: 'Nothing to show for this filter.' }));
  gridEl.querySelector('.cur')?.scrollIntoView({ block: 'center' });
}
function togglePages(on = pagesOv.el.hidden) {
  if (on) { open(pagesOv.el, () => { press('pages', false); if (state.view === 'pages') state.view = null; writeHash(); }); press('pages', true); if (!state.view) state.view = 'pages'; buildGrid(); writeHash(); }
  else close(pagesOv.el);
}

// ---- text panel ------------------------------------------------------------------------------------------------
const drawer = h('aside', { class: 'drawer', hidden: true, 'aria-label': 'Text of the open pages' });
const drawerBody = h('div', { class: 'ov-body' });
drawer.append(h('div', { class: 'ov-head' }, h('h2', { text: 'Text of this opening' }),
  h('button', { type: 'button', title: 'Close (T)', onclick: () => showText(false) }, 'Close')), drawerBody);
document.body.append(drawer);
function goToChain(id) {
  for (const [pid, list] of Object.entries(D.chains)) if (list.some(c => c.id === id)) { B.jump(openingOf.get(pid)); showText(true, id); return; }
}
function similarAlphabets(id) {
  const f = D.fam?.chains?.[id];
  if (!f) return null;
  const fam = (D.fam.families[f.family] || []).filter(c => c !== id);
  return h('details', { class: 'meta' }, h('summary', { text: `Alphabets with similar sign shapes${fam.length ? ` · shape family of ${fam.length + 1}` : ''}` }),
    h('div', { class: 'sim' }, ...f.similar.map(([c, sc]) => h('button', { type: 'button', title: fam.includes(c) ? 'same shape family' : '', onclick: () => goToChain(c) },
      `${fam.includes(c) ? '● ' : ''}${c} · ${Math.round(sc * 100)}%`))),
    h('p', { text: 'Cosine similarity of the chains’ glyph-cluster histograms: shapes alike, not a shown shared key.' }));
}
// The key of a chain from the reviewed sign catalogue (the master list, ../ljs51-signs/): every sign with its
// letter, how often it is placed on the pages, three of its occurrences (click one for similar signs) and a link to all
// of them. For the tree script: the trees by their red gloss, the branch rule and the branches counted.
const labOrder = l => { const m = l.match(/^(\D*)(\d*)(.*)$/); return [m[1], +m[2] || 0, m[3]]; };
const cmpLab = (a, b) => { const x = labOrder(a), y = labOrder(b); return x[0] < y[0] ? -1 : x[0] > y[0] ? 1 : x[1] - y[1] || (x[2] < y[2] ? -1 : x[2] > y[2] ? 1 : 0); };
function rowOf(id, line) { const rows = D.signs?.[id] || []; return rows.findIndex(r => r[0] === line); }
function keyTable(ch) {
  const labs = D.cat?.chains?.[ch.id];
  if (!labs) return null;
  const trees = ch.id === '63v.trees', rule = D.cat.rule || {}, tr = D.cat.trees || [];
  const entries = Object.entries(labs).sort((a, b) => cmpLab(a[0], b[0]));
  const total = entries.reduce((s, [, v]) => s + v.length, 0);
  const max = Math.max(1, ...entries.map(([, v]) => v.length));
  const head = ['sign', '', 'letter', ...(trees ? ['rule', 'counted'] : []), 'times', ...(trees ? [] : ['shape'])];
  const rows = entries.map(([lab, inst]) => {
    const letters = {}; for (const x of inst) if (x[3]) letters[x[3]] = (letters[x[3]] || 0) + 1;
    const letter = Object.keys(letters).sort((a, b) => letters[b] - letters[a]).join(' / ') || '—';
    const ex = [...inst].sort((a, b) => (a[4] !== 'exact') - (b[4] !== 'exact')).slice(0, 3);
    const crops = ex.map(([id, line, k]) => {
      const r = rowOf(id, line); if (r < 0) return '';
      const t = tileOf(id, r, k);
      return h('span', { class: 'gl', title: `${pageById.get(id)?.label || id}, line ${line} · click for every snippet of this sign`,
        style: glyphStyle(id, t, 30) + ';cursor:pointer;margin-right:2px', onclick: () => openGlyph(id, r, k, t) });
    });
    const extra = [];
    if (trees) {
      const g = lab.replace(/^tree /, ''), mine = tr.map((t, n) => [n + 1, ...t]).filter(t => t[1] === g);
      const off = mine.filter(t => t[4] !== t[1]);
      extra.push(h('td', { text: rule[g] || '' }),
        h('td', { title: off.length ? 'trees whose branches do not give this letter under the rule' : '',
          text: `${mine.length - off.length} fit` + (off.length ? '; ' + off.map(t => `#${t[0]} ${t[2]}/${t[3]}`).join(', ') : '') }));
    }
    const href = `../ljs51-signs/index.html#${encodeURIComponent(ch.id)}/${encodeURIComponent(lab)}`;
    return h('tr', {}, h('td', { text: lab }), h('td', { style: 'white-space:nowrap' }, ...crops), h('td', { class: 'l', lang: 'ar', text: letter }), ...extra,
      h('td', {}, h('span', { class: 'bar-s', style: `width:${Math.round(50 * inst.length / max)}px` }), ' ', h('a', { href, target: '_blank', style: 'color:var(--accent)', text: String(inst.length) })),
      ...(trees ? [] : [h('td', { style: 'white-space:nowrap' }, shapeLink(ch.id, lab))]));
  });
  const doubtful = entries.some(([, v]) => v.some(x => x[4] === 'doubtful'));
  return h('details', {}, h('summary', { class: 'meta', text: trees ? `Key: ${total} trees by their red gloss` : `Key: ${entries.length} signs, ${total} placed on the pages` }),
    h('table', {}, h('tr', {}, ...head.map(t => h('th', { text: t }))), ...rows),
    h('p', { class: 'meta', text: (trees ? 'Branches counted by eye, left and right of the trunk, against the rule (left = position in the abjad group, right = group). '
      : 'From the reviewed sign catalogue: signs moved to the sign they are, boxes that are no sign of this cipher left out, duplicate labels merged. ')
      + (doubtful ? 'Faded entries are doubtful. ' : '') }),
    h('a', { class: 'meta', href: `../ljs51-signs/index.html#${encodeURIComponent(ch.id)}`, target: '_blank' }, 'All signs of this cipher in the master list →'));
}
async function fillText() {
  if (drawer.hidden) return;
  await ready();
  const { chains, trans } = D;
  const s = spread(B.current);
  drawerBody.replaceChildren();
  for (const p of [s.first, s.second]) {
    if (!p) continue;
    drawerBody.append(h('h3', { text: p.label }));
    const list = chains[p.id] || [], tr = (trans[p.id] || []).slice();
    if (!list.length && !tr.length) drawerBody.append(h('p', { class: 'muted', text: 'No cipher recorded on this page.' }));
    for (const ch of list) {
      const t = tr.findIndex(x => x.href === ch.href);
      const en = t >= 0 ? tr.splice(t, 1)[0] : null;
      const max = Math.max(1, ...ch.key.map(k => +((k[1].match(/\((\d+)\)/) || [])[1] || 0)));
      const card = h('div', { class: 'chain' + (ch.id === highlighted ? ' on' : ''), style: `--h:${hue(ch.id)}`, 'data-chain': ch.id },
        h('div', { class: 'hd' }, h('b', { text: ch.id }), h('span', { class: 'meta', text: `lines ${ch.ranges.map(r => r[0] === r[1] ? r[0] : r.join('–')).join(', ')}${ch.signs ? ` · ≈${ch.signs} signs` : ''}` })),
        ch.plaintext ? h('div', { class: 'ar', lang: 'ar', text: ch.plaintext }) : h('p', { class: 'muted', text: 'No plaintext recorded.' }),
        en ? h('div', { class: 'en', lang: 'en', text: en.text }) : null,
        en?.status ? h('div', { class: 'meta', text: en.status + ' · AI translation, draft' }) : en ? h('div', { class: 'meta', text: 'AI translation, draft' }) : null,
        h('div', { class: 'meta', text: [ch.certainty && `certainty ${ch.certainty}`, ch.answered && `compiler's answer: ${ch.answered}`].filter(Boolean).join(' · ') }),
        ch.style ? h('details', { class: 'meta' }, h('summary', { text: 'Script' }), h('p', { text: ch.style })) : null,
        keyTable(ch) || (ch.key.length ? h('details', {}, h('summary', { class: 'meta', text: `Key, by eye (${ch.key.length} signs)` }),
          h('table', {}, h('tr', {}, h('th', { text: 'sign' }), h('th', { text: '' }), h('th', { text: 'letter' }), h('th', { text: 'count' })),
            ...ch.key.map(([sg, let_, st]) => {
              const n = +((let_.match(/\((\d+)\)/) || [])[1] || 0), l = let_.replace(/\s*\(\d+\)/, '');
              const g = D.dec.glyph?.[ch.id]?.[sg];
              const crop = g ? h('span', { class: 'gl', title: 'first occurrence; click for similar signs', style: glyphStyle(g[0], tileOf(...g), 30) + ';cursor:pointer',
                onclick: () => openGlyph(g[0], g[1], g[2], tileOf(...g)) }) : '';
              return h('tr', { title: st }, h('td', { text: sg }), h('td', {}, crop), h('td', { class: 'l', lang: 'ar', text: l }),
                h('td', {}, h('span', { class: 'bar-s', style: `width:${Math.round(60 * n / max)}px` }), ` ${n || ''}`));
            }))) : null),
        similarAlphabets(ch.id),
        ch.href ? h('a', { href: ch.href, class: 'meta' }, 'Write-up →') : null);
      card.onmouseenter = () => { highlighted = ch.id; readerSpread.highlight(ch.id); };
      drawerBody.append(card);
    }
    for (const en of tr) drawerBody.append(h('div', { class: 'chain', style: '--h:210' },
      h('div', { class: 'hd' }, h('b', { text: en.lines })), h('div', { class: 'en', text: en.text }),
      en.href ? h('a', { href: en.href, class: 'meta' }, 'Write-up →') : null));
  }
  drawerBody.querySelector('.chain.on')?.scrollIntoView({ block: 'nearest' });
}
function showText(on = drawer.hidden, chain = null) {
  if (chain) { highlighted = chain; readerSpread.highlight(chain); cmpA.highlight(chain); cmpB.highlight(chain); }
  state.text = on; drawer.hidden = !on; press('text', on); document.body.classList.toggle('text-open', on);
  if (on) fillText();
  writeHash();
}

// ---- search ----------------------------------------------------------------------------------------------------
const searchBox = h('section', { class: 'modal', hidden: true, role: 'dialog', 'aria-label': 'Search the book' });
const q = h('input', { type: 'search', placeholder: isLJS ? 'Search folios, chains, Arabic plaintext, English…' : 'Search folios…', 'aria-label': 'Search' });
const results = h('div', { class: 'ov-body', role: 'list' });
searchBox.append(h('div', { class: 'ov-head' }, q), results);
document.body.append(searchBox);
const norm = s => (s || '').toLowerCase().normalize('NFKD').replace(/[̀-ًͯ-ٰٟـ]/g, '')
  .replace(/[أإآٱ]/g, 'ا').replace(/ى/g, 'ي').replace(/ة/g, 'ه').replace(/[ʿʾ'’]/g, '');
let index = null;
async function buildIndex() {
  const items = [];
  for (const [id, p] of pageById) items.push({ c: openingOf.get(id), title: p.label, text: '', kind: 'page' });
  if (isLJS) {
    const [chains, trans] = await Promise.all([data('chains.json'), data('translations.json')]);
    const seen = new Set();
    for (const [id, list] of Object.entries(chains)) for (const ch of list) {
      if (seen.has(ch.id)) continue; seen.add(ch.id);
      items.push({ c: openingOf.get(id), chain: ch.id, title: `${ch.id} · ${pageById.get(id)?.label || ''}`, text: ch.plaintext || '', ar: true, extra: ch.style || '', kind: 'chain' });
    }
    for (const [id, list] of Object.entries(trans)) for (const t of list)
      items.push({ c: openingOf.get(id), title: `${t.lines}`, text: t.text, kind: 'english', chain: (Object.values(chains).flat().find(ch => ch.href === t.href) || {}).id });
  }
  for (const it of items) it.n = norm([it.title, it.text, it.extra].join(' '));
  return items;
}
function snippet(text, terms) {
  const n = norm(text); let at = -1;
  for (const t of terms) { at = n.indexOf(t); if (at >= 0) break; }
  if (at < 0) return text.slice(0, 140);
  const a = Math.max(0, at - 60);
  return (a ? '…' : '') + text.slice(a, at + 100) + (at + 100 < text.length ? '…' : '');
}
async function runSearch() {
  index ??= await buildIndex();
  const terms = norm(q.value).split(/\s+/).filter(Boolean);
  results.replaceChildren();
  if (!terms.length) { results.append(h('p', { class: 'muted', text: 'Try “12v”, “6r.11”, a word of the Arabic plaintext, or an English word.' })); return; }
  const hits = index.filter(it => terms.every(t => it.n.includes(t))).slice(0, 80);
  if (!hits.length) results.append(h('p', { class: 'muted', text: 'No match.' }));
  for (const it of hits) {
    const snip = it.text ? snippet(it.text, terms) : '';
    results.append(h('button', { type: 'button', class: 'res', role: 'listitem', onclick: () => {
      closeSearch(); if (it.c != null) B.jump(it.c); if (it.chain && isLJS) showText(true, it.chain);
    } }, h('b', { text: it.title }), h('span', { class: 'muted', text: ` · ${it.kind}` }),
      snip ? h('div', { class: it.ar ? 'ar' : '', lang: it.ar ? 'ar' : 'en', text: snip }) : null));
  }
}
q.oninput = runSearch;
q.onkeydown = e => { if (e.key === 'Enter') results.querySelector('.res')?.click(); };
function openSearch() { open(searchBox, () => press('search', false)); press('search', true); q.focus(); q.select(); runSearch(); }
function closeSearch() { close(searchBox); }

// ---- go to ------------------------------------------------------------------------------------------------------
const gotoBox = h('section', { class: 'modal', hidden: true, role: 'dialog', 'aria-label': 'Go to a folio' });
const gq = h('input', { type: 'text', placeholder: isLJS ? 'Folio (12r, 12v), opening (o40) or chain (6r.11)' : 'Folio (12r, 12v) or opening (o40)', 'aria-label': 'Go to' });
const gmsg = h('p', { class: 'muted', style: 'margin:6px 14px 12px' });
gotoBox.append(h('div', { class: 'ov-head' }, gq), gmsg);
document.body.append(gotoBox);
gq.onkeydown = async e => {
  if (e.key !== 'Enter') return;
  let c = resolve(gq.value);
  if (c == null && isLJS) {   // a chain id
    const chains = await data('chains.json'), want = gq.value.trim().toLowerCase();
    for (const [id, list] of Object.entries(chains)) if (list.some(ch => ch.id.toLowerCase() === want)) { c = openingOf.get(id); showText(true, list.find(ch => ch.id.toLowerCase() === want).id); break; }
  }
  if (c == null) { gmsg.textContent = `No folio or chain “${gq.value}”.`; return; }
  close(gotoBox); B.goTo(c);
};
function openGoto() { gmsg.textContent = ''; open(gotoBox); gq.value = ''; gq.focus(); }

// ---- bookmarks ----------------------------------------------------------------------------------------------------
const BKEY = `book3d-bookmarks:${B.book}`;
const bookmarks = () => { try { return JSON.parse(localStorage.getItem(BKEY)) || {}; } catch { return {}; } };
function toggleBookmark() {
  const m = bookmarks(), c = B.current;
  if (m[c]) delete m[c]; else m[c] = { label: openingLabel(c), at: Date.now() };
  try { localStorage.setItem(BKEY, JSON.stringify(m)); } catch {}
  syncStar();
}
function syncStar() {
  const on = !!bookmarks()[B.current];
  if (tools.star) { tools.star.textContent = on ? '★' : '☆'; tools.star.setAttribute('aria-pressed', String(on)); tools.star.title = (on ? 'Remove the bookmark' : 'Bookmark this opening') + ' (B)'; }
}

// ---- the leaf in the hand ----------------------------------------------------------------------------------------
// One leaf, lifted out of the book: drag to turn it over and look at both sides.
const leafOv = overlay('Hold a leaf');
const leafWhich = h('select', { 'aria-label': 'Which leaf', style: 'font:inherit;font-size:12.5px;color:var(--ink);background:#1d1914;border:1px solid var(--line);border-radius:6px;padding:3px 6px' });
const leafInfo = h('span', { class: 'sub' });
leafOv.head.firstChild.after(leafInfo);
leafOv.head.lastChild.before(leafWhich, h('button', { type: 'button', title: 'Turn the leaf over (F)', onclick: () => flipLeaf() }, 'Turn over'));
let leaf3 = null;
function leafScene() {
  if (leaf3) return leaf3;
  const canvas = h('canvas', { id: 'leafCanvas' });
  leafOv.body.append(canvas);
  const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true });
  renderer.setPixelRatio(Math.min(2, devicePixelRatio));
  const scene = new THREE.Scene();
  const camera = new THREE.PerspectiveCamera(32, 1, .01, 50);
  camera.position.set(0, 0, 2.3);
  scene.add(new THREE.AmbientLight(0xffffff, 1.6));
  const sun = new THREE.DirectionalLight(0xfff2dd, 1.6); sun.position.set(1, 1.5, 2); scene.add(sun);
  const back = new THREE.DirectionalLight(0xfff2dd, 1.2); back.position.set(-1, -.5, -2); scene.add(back);
  const W = B.aspect;
  const group = new THREE.Group(); scene.add(group);
  // a little sag, so it reads as paper rather than a card; the back sheet is turned half round and
  // bent to lie just behind the front one
  const sag = x => .03 * Math.sin(Math.PI * (x / W + .5)) - .01 * (x / W + .5);
  const sheet = z => {
    const g = new THREE.PlaneGeometry(W, 1, 24, 32), pos = g.attributes.position;
    for (let i = 0; i < pos.count; i++) pos.setZ(i, z(pos.getX(i)));
    g.computeVertexNormals(); return g;
  };
  const front = new THREE.Mesh(sheet(x => sag(x)), new THREE.MeshStandardMaterial({ roughness: .9 }));
  const backM = new THREE.Mesh(sheet(x => -(sag(-x) - .0015)), new THREE.MeshStandardMaterial({ roughness: .9 }));
  backM.rotation.y = Math.PI;
  group.add(front, backM);
  const controls = new OrbitControls(camera, canvas);
  controls.enablePan = false; controls.minDistance = .6; controls.maxDistance = 4; controls.enableDamping = true;
  const loader = new THREE.TextureLoader();
  const tex = (id, cb) => loader.load(img(id), t => { t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; cb(t); },
    undefined, () => loader.load(img(id, 'pages'), t => { t.colorSpace = THREE.SRGBColorSpace; cb(t); }));
  let flip = null;
  function frame() {
    if (leafOv.el.hidden) return;
    requestAnimationFrame(frame);
    const r = canvas.getBoundingClientRect();
    if (canvas.width !== Math.round(r.width * renderer.getPixelRatio())) { renderer.setSize(r.width, r.height, false); camera.aspect = r.width / r.height; camera.updateProjectionMatrix(); }
    if (flip) { const k = Math.min(1, (performance.now() - flip.t0) / 700); group.rotation.y = flip.from + (flip.to - flip.from) * (1 - Math.pow(1 - k, 3)); if (k === 1) flip = null; }
    controls.update(); renderer.render(scene, camera);
  }
  leaf3 = {
    set(i) {
      const L = P[i];
      for (const [mesh, page] of [[front, L.front], [backM, L.back]]) {
        mesh.material.map?.dispose(); mesh.material.map = null; mesh.material.color.set(0x8a7d68); mesh.material.needsUpdate = true;
        tex(page.id, t => { mesh.material.map = t; mesh.material.color.set(0xffffff); mesh.material.needsUpdate = true; });
      }
      group.rotation.set(0, 0, 0);
      leafInfo.textContent = `${lbl(L.front)} / ${lbl(L.back)} · drag to turn it, scroll to zoom`;
    },
    flip() { flip = { t0: performance.now(), from: group.rotation.y, to: Math.round(group.rotation.y / Math.PI + 1) * Math.PI }; },
    start() { controls.reset(); frame(); },
  };
  return leaf3;
}
function flipLeaf() { leaf3?.flip(); }
leafWhich.onchange = () => leafScene().set(+leafWhich.value);
function toggleLeaf(on = leafOv.el.hidden) {
  if (!on) return close(leafOv.el);
  closeViews(); state.view = 'leaf'; press('leaf', true);
  open(leafOv.el, () => { state.view = null; press('leaf', false); writeHash(); });
  const c = B.current, opts = [];
  if (c < N && !P[c].board) opts.push([c, `${B.rtl ? 'Left' : 'Right'}-hand leaf, ${lbl(P[c].front)} / ${lbl(P[c].back)}`]);
  if (c > 0 && !P[c - 1].board) opts.push([c - 1, `${B.rtl ? 'Right' : 'Left'}-hand leaf, ${lbl(P[c - 1].front)} / ${lbl(P[c - 1].back)}`]);
  if (!opts.length) opts.push([1, `${lbl(P[1].front)} / ${lbl(P[1].back)}`]);
  leafWhich.replaceChildren(...opts.map(([v, t]) => h('option', { value: v, text: t })));
  const s = leafScene(); s.set(opts[0][0]); s.start();
  writeHash();
}

// ---- a sign and its look-alikes ---------------------------------------------------------------------------------
const glyphBox = h('section', { class: 'modal', hidden: true, role: 'dialog', 'aria-label': 'Similar signs' });
const glyphBody = h('div', { class: 'ov-body' });
glyphBox.append(h('div', { class: 'ov-head' }, h('h2', { text: 'This sign and every snippet classified as the same sign' }),
  h('button', { type: 'button', onclick: () => close(glyphBox) }, 'Close')), glyphBody);
document.body.append(glyphBox);
const nbCache = {};
// where each snippet sits in the reviewed sign catalogue (the master list): "page|line|k" -> [chain, sign]
let catIndex = null;
function catOf(id, line, k) {
  if (!catIndex) {
    catIndex = new Map();
    for (const [chain, labs] of Object.entries(D.cat?.chains || {}))
      for (const [lab, inst] of Object.entries(labs)) for (const x of inst) catIndex.set(`${x[0]}|${x[1]}|${x[2]}`, [chain, lab]);
  }
  return catIndex.get(`${id}|${line}|${k}`) || null;
}
function goSign(pid, rr, kk) {
  close(glyphBox); state.flash = { id: pid, r: rr, k: kk };
  if (!state.signs && !state.letters) { state.signs = true; signsBtn?.setAttribute('aria-pressed', 'true'); }
  const c = openingOf.get(pid);
  B.jump(c); if (reader.el.hidden) toggleReader(true); else readerSpread.show(c);
  writeHash();
}
async function openGlyph(id, r, k, i) {
  await ready();
  const nb = await (nbCache[id] ??= fetch(url(`glyphs/${id}.json`)).then(x => x.ok ? x.json() : { n: [] }).catch(() => ({ n: [] })));
  const cellAt = (pid, rr, kk) => D.dec.pages?.[pid]?.lines?.[D.signs[pid]?.[rr]?.[0]]?.[kk] || null;
  const cell = cellAt(id, r, k), page = pageById.get(id);
  const same = catOf(id, D.signs[id][r][0], k), sameInst = same ? D.cat.chains[same[0]][same[1]] : [];
  const sameCount = same ? sameInst.length : cell ? Object.values(D.dec.pages).reduce((n, p) => n + Object.values(p.lines).flat().filter(c => c && c[0] === cell[0] && c[1] === cell[1]).length, 0) : 0;
  glyphBody.replaceChildren(
    h('div', { style: 'display:flex;gap:14px;align-items:center;margin:8px 0' },
      h('span', { class: 'gl', style: glyphStyle(id, i, 88) }),
      h('div', {}, h('b', { text: `${lbl(page)}, line ${D.signs[id][r][0]}, sign ${k + 1} from the right` }),
        cell ? h('div', {}, `${same ? same[0] : cell[0]} · ${same ? same[1] : cell[1]} → `, cell[2] ? h('bdi', { class: 'ar', lang: 'ar', style: 'font-size:22px;margin:0 4px', text: cell[2] }) : '(no letter)',
          same && D.shapeOf?.[same[0] + '/' + same[1]] ? h('div', { class: 'muted' }, 'Shape across the book: ', shapeLink(same[0], same[1]), ' ciphers') : '',
          h('div', { class: 'muted', text: `${same ? same[1] : cell[1]} occurs ${sameCount} time${sameCount === 1 ? '' : 's'} in ${same ? same[0] : cell[0]}${cell[3] === 'aligned' ? ' · this sign was placed by alignment: check it by eye' : cell[3] === 'clear' ? ' · the letter is written in plain script here, in place of a sign' : cell[3] === 'off-key' ? ' · off-key: the plaintext needs this letter here, though the shape is this sign (an encipherer’s slip or a variant)' : cell[3] === 'doubtful' ? ' · doubtful line: the glyphs fit their labels poorly' : ''}` }))
          : h('div', { class: 'muted', text: 'Not in a transcribed chain line.' }))),
    same ? h('div', {},
      h('p', { class: 'muted' }, `All ${sameInst.length} snippets of sign ${same[1]} in cipher ${same[0]}, as classified in the reviewed `,
        h('a', { href: `../ljs51-signs/index.html#${encodeURIComponent(same[0])}/${encodeURIComponent(same[1])}`, target: '_blank', text: 'master list of signs' }),
        ' (this one outlined). Click one to go there.'),
      h('div', { class: 'nb' }, ...sameInst.map(([pid, line, kk, letter, how]) => {
        const rr = rowOf(pid, line); if (rr < 0) return '';
        const me = pid === id && rr === r && kk === k;
        return h('button', { type: 'button', title: 'Go to this sign', style: me ? 'outline:2px solid var(--accent,#c9a45c)' : '', onclick: () => goSign(pid, rr, kk) },
          h('span', { class: 'gl', style: glyphStyle(pid, tileOf(pid, rr, kk), 52) }),
          h('span', { text: `${lbl(pageById.get(pid))}, l. ${line}` }),
          h('span', {}, letter ? h('bdi', { class: 'ar', lang: 'ar', text: letter }) : '', how && how !== 'exact' ? h('span', { class: 'muted', text: ` ${how}` }) : ''));
      })))
      : h('p', { class: 'muted', text: 'This snippet is not in the reviewed sign catalogue (not a lettered sign of a transcribed chain), so there is no classification to show; the look-alikes by shape are below.' }),
    h('details', same ? {} : { open: true }, h('summary', { class: 'muted', text: 'Nearest by shape anywhere in LJS 51 (statistical look-alikes)' }),
    h('p', { class: 'muted', text: 'Outline features of the segmented crops; a similar shape, not proof of the same sign or letter. Click one to go there.' }),
    h('div', { class: 'nb' }, ...(nb.n[i] || []).map(([n, rr, kk, sim]) => {
      const pid = pageOfNumber(n), c2 = cellAt(pid, rr, kk);
      return h('button', { type: 'button', title: 'Go to this sign', onclick: () => goSign(pid, rr, kk) },
        h('span', { class: 'gl', style: glyphStyle(pid, tileOf(pid, rr, kk), 52) }),
        h('span', { text: `${lbl(pageById.get(pid))} · ${sim}%` }),
        c2 ? h('span', {}, `${c2[0]} ${c2[1]} `, c2[2] ? h('bdi', { class: 'ar', lang: 'ar', text: c2[2] }) : '') : h('span', { class: 'muted', text: '—' }));
    }))));
  if (glyphBox.hidden) open(glyphBox);
}

// ---- help --------------------------------------------------------------------------------------------------------
const helpBox = h('section', { class: 'modal', hidden: true, role: 'dialog', 'aria-label': 'Keyboard shortcuts' });
const keys = [
  [B.rtl ? '← / →' : '→ / ←', 'turn forward / back (in the book, the reader and compare A)'],
  ['Home / End', 'close the book on its front / back cover'],
  ['R', 'reader: the open spread flat, zoomable (+ − 0, wheel, pinch, drag)'],
  ['O', 'every opening as thumbnails'],
  isLJS && ['T', 'text of the open pages: plaintext, translation, key'],
  isLJS && ['S', 'show the segmented signs in the reader; click any sign for every snippet classified as the same sign'],
  isLJS && ['D', 'decipher: the key letter over every sign of a transcribed chain (reader and 3D pages)'],
  isLJS && ['P', 'with Decipher on: play the decipherment, one sign at a time (, and . step back and on)'],
  isLJS && ['M', 'mark the cipher passages on the 3D pages; click a box to read it'],
  ['/', 'search' + (isLJS ? ' folios, chains, Arabic and English' : ' folios')],
  ['G', 'go to a folio' + (isLJS ? ', opening or chain' : ' or opening')],
  ['C', 'compare two openings side by side'],
  ['L', 'hold a leaf and turn it over (F flips it)'],
  ['B', 'bookmark this opening (bookmarks: O, then the filter)'],
  ['?', 'this list'], ['Esc', 'close the top panel'],
].filter(Boolean);
helpBox.append(h('div', { class: 'ov-head' }, h('h2', { text: 'Keys' }), h('button', { type: 'button', onclick: () => close(helpBox) }, 'Close')),
  h('div', { class: 'ov-body' }, h('div', { class: 'keys' }, ...keys.flatMap(([k, t]) => [h('div', {}, ...k.split(' / ').flatMap((x, i) => [i ? ' / ' : '', h('kbd', { text: x })])), h('div', { text: t })])),
    h('p', { class: 'muted', text: 'The state is kept in the address (#o=opening&v=view…), so a link opens the same view. Bookmarks stay in this browser.' }),
    isLJS ? h('p', { class: 'muted', text: 'The coloured boxes in the reader are the line ranges recorded for each cipher chain, drawn on the lines an automatic segmenter found there; it sometimes takes a line of the compiler’s naskh for cipher. Plaintexts and keys are the corpus records (keys by eye); English translations are AI drafts.' }) : null));
document.body.append(helpBox);
function toggleHelp() { if (helpBox.hidden) open(helpBox); else close(helpBox); }

// ---- buttons, keys, sync -------------------------------------------------------------------------------------------
function closeViews() { for (const el of [reader.el, compare.el, leafOv.el]) if (!el.hidden) close(el); }
tool('reader', 'Reader', 'R', 'Read the open spread flat and zoom in', () => toggleReader());
tool('pages', 'Pages', 'O', 'Every opening as thumbnails', () => togglePages());
tool('text', 'Text', 'T', 'Plaintext, translation and key of the open pages', () => showText(), isLJS);
tool('search', 'Search', '/', 'Search the book', () => openSearch());
tool('goto', 'Go to', 'G', 'Go to a folio', () => openGoto());
tool('compare', 'Compare', 'C', 'Two openings side by side', () => toggleCompare());
tool('leaf', 'Hold leaf', 'L', 'Lift a leaf out and turn it over', () => toggleLeaf());
tool('decipher', 'Decipher', 'D', 'Write the key letter over each cipher sign, in the reader and on the 3D pages', () => toggleLetters(), isLJS);
tool('marks', 'Mark pages', 'M', 'Box each cipher passage on the 3D pages; click a box to read it', () => toggleMarks(), isLJS);
tool('star', '☆', 'B', 'Bookmark this opening', () => toggleBookmark());
tool('help', '?', '?', 'Keyboard shortcuts', () => toggleHelp());
syncStar();

addEventListener('keydown', e => {
  if (e.ctrlKey || e.metaKey || e.altKey) return;
  const typing = e.target.closest?.('input, textarea, select, [contenteditable]');
  if (e.key === 'Escape' && stack.length) { close(stack[stack.length - 1].el); e.preventDefault(); return; }
  if (typing) return;
  if (document.getElementById('fly')?.getAttribute('aria-pressed') === 'true' && !stack.length && /^[wasdqec ]$/i.test(e.key)) return;   // fly mode's movement keys (C and S are also Compare and Signs)
  const top = stack[stack.length - 1]?.el;
  const modalOpen = top && (top === searchBox || top === gotoBox || top === helpBox || top === pagesOv.el || top === glyphBox);
  if (modalOpen && e.key.startsWith('Arrow')) { e.preventDefault(); return; }   // don't turn pages behind a list
  const k = e.key;
  const act = {
    r: () => toggleReader(), R: () => toggleReader(), o: () => togglePages(), O: () => togglePages(),
    '/': () => openSearch(), g: () => openGoto(), G: () => openGoto(), c: () => toggleCompare(), C: () => toggleCompare(),
    l: () => toggleLeaf(), L: () => toggleLeaf(), f: () => flipLeaf(), F: () => flipLeaf(),
    b: () => toggleBookmark(), B: () => toggleBookmark(), '?': () => toggleHelp(),
    ...(isLJS && state.letters ? { p: () => stepTimer ? stopStep() : playStep(), P: () => stepTimer ? stopStep() : playStep(),
      '.': () => { stopStep(); setStep((state.step ?? stepList.length) + 1); }, ',': () => { stopStep(); setStep((state.step ?? stepList.length) - 1); } } : {}),
    ...(isLJS ? { t: () => showText(), T: () => showText(), s: () => toggleSigns(), S: () => toggleSigns(), d: () => toggleLetters(), D: () => toggleLetters(), m: () => toggleMarks(), M: () => toggleMarks() } : {}),
  }[k];
  if (act) { act(); e.preventDefault(); return; }
  if (!reader.el.hidden && ['+', '=', '-', '0'].includes(k)) {
    if (k === '0') readerSpread.fit(); else readerSpread.zoomAt(k === '-' ? 1 / 1.25 : 1.25);
    e.preventDefault();
  }
}, true);

addEventListener('book-opening', e => {
  const c = e.detail;
  if (!reader.el.hidden && readerSpread.c !== c) { readerSpread.show(c, { keepZoom: false }); }
  readerTitle.textContent = openingLabel(c);
  if (!compare.el.hidden && cmpA.c !== c) { cmpA.show(c); cmpA.title.textContent = openingLabel(c); }
  fillText(); syncStar(); writeHash();
  if (state.letters) { const playing = !!stepTimer; if (state.step != null) state.step = playing ? 0 : null; syncStep(); B.repaint(); }
});
readerTitle.textContent = openingLabel(B.current);

// ---- restore from the hash ---------------------------------------------------------------------------------------
{
  const hq = new URLSearchParams(location.hash.slice(1));
  const o = hq.get('o');
  if (o != null && /^\d+$/.test(o) && +o !== B.current) B.jump(+o);
  if (hq.get('b') != null) state.b = Math.max(0, Math.min(N, +hq.get('b') || 0));
  if (hq.get('s') === '1' && isLJS) toggleSigns(true);
  if (hq.get('d') === '1' && isLJS) toggleLetters(true);
  if (hq.get('m') === '1' && isLJS) toggleMarks(true);
  const v = hq.get('v');
  if (v === 'reader') toggleReader(true);
  else if (v === 'compare') toggleCompare(true);
  else if (v === 'leaf') toggleLeaf(true);
  else if (v === 'pages') togglePages(true);
  if (hq.get('t') === '1' && isLJS) showText(true);
  addEventListener('hashchange', () => {
    const o2 = new URLSearchParams(location.hash.slice(1)).get('o');
    if (o2 != null && +o2 !== B.current) B.jump(+o2);
  });
}
