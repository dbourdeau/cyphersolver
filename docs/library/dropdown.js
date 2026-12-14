// Dropdowns for the Library. A native <select> opens a list drawn by the operating system (on Windows a bright
// white box with a blue bar), which sits badly on the dark room. With a mouse, every <select> on the page, including
// ones added later (catalogue, Decipher, the shelf list), opens this list instead. The <select> stays where it
// is and keeps its value and its change events, so no other script needs to know about this one.
// On a touch screen the phone's own picker is better than anything drawn here, so the native list is kept there;
// in both cases the closed box gets the same look (the CSS below).
const css = `
  select { -webkit-appearance:none; appearance:none; color-scheme:dark; cursor:pointer;
    padding-right:26px !important; text-overflow:ellipsis;
    background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='10' height='6' viewBox='0 0 10 6'%3E%3Cpath d='M1 1l4 4 4-4' fill='none' stroke='%23d9a65a' stroke-width='1.5' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E") !important;
    background-repeat:no-repeat !important; background-position:right 10px center !important; background-size:10px 6px !important;
    background-color:rgba(239,230,212,.07); transition:background-color .15s, border-color .15s; }
  select:hover { background-color:rgba(239,230,212,.13); border-color:rgba(239,230,212,.26); }
  select.dd-open { border-color:rgba(217,166,90,.7); background-color:rgba(239,230,212,.13); }
  select option, select optgroup { background:#1d1813; color:#efe6d4; }
  .dd-pop { position:fixed; z-index:10000; min-width:160px; display:flex; flex-direction:column;
    background:rgba(26,21,16,.98); color:#efe6d4; border:1px solid rgba(239,230,212,.18); border-radius:10px;
    box-shadow:0 16px 44px rgba(0,0,0,.55), 0 0 0 1px rgba(0,0,0,.3); overflow:hidden;
    font:13px/1.35 "Iowan Old Style","Palatino Linotype",Palatino,Georgia,serif;
    -webkit-backdrop-filter:blur(14px); backdrop-filter:blur(14px); animation:dd-in .12s ease-out; }
  .dd-pop.dd-up { animation-name:dd-in-up; }
  @keyframes dd-in { from { opacity:0; transform:translateY(-4px); } }
  @keyframes dd-in-up { from { opacity:0; transform:translateY(4px); } }
  .dd-pop input { flex:none !important; width:auto !important; height:auto !important; min-width:0 !important;
    margin:6px 6px 2px !important; padding:5px 9px !important; font:inherit !important; color:inherit !important;
    background:rgba(239,230,212,.07) !important; border:1px solid rgba(239,230,212,.16) !important; border-radius:7px !important; outline:none; }
  .dd-pop input::-webkit-search-cancel-button { -webkit-appearance:none; }
  .dd-pop input:focus { border-color:rgba(217,166,90,.7) !important; }
  .dd-list { overflow-y:auto; overscroll-behavior:contain; padding:4px; scrollbar-width:thin; scrollbar-color:rgba(239,230,212,.25) transparent; }
  .dd-group { padding:8px 9px 3px; font-size:10.5px; letter-spacing:.09em; text-transform:uppercase; color:#a99f8c; }
  .dd-opt { display:flex; align-items:baseline; gap:7px; padding:5px 9px 5px 8px; border-radius:6px; cursor:pointer; white-space:nowrap; }
  .dd-opt::before { content:''; flex:none; width:10px; color:#d9a65a; }
  .dd-opt[aria-selected="true"]::before { content:'\\2713'; }
  .dd-opt[aria-selected="true"] { color:#e9bd77; }
  .dd-opt.dd-active { background:rgba(217,166,90,.18); color:#fff3dd; }
  .dd-opt[aria-disabled="true"] { opacity:.4; cursor:default; }
  .dd-empty { padding:8px 12px; color:#a99f8c; font-style:italic; }
`;
document.head.append(Object.assign(document.createElement('style'), { textContent: css }));

const touch = matchMedia('(pointer: coarse)');
let open = null;   // { select, pop, items, active, close }

function close(refocus = true) {
  if (!open) return;
  const { select, pop } = open;
  open = null;
  pop.remove(); select.classList.remove('dd-open'); select.setAttribute('aria-expanded', 'false');
  if (refocus) select.focus({ preventScroll: true });
}

function choose(select, index) {
  if (select.selectedIndex !== index) {
    select.selectedIndex = index;
    select.dispatchEvent(new Event('input', { bubbles: true }));
    select.dispatchEvent(new Event('change', { bubbles: true }));
  }
  close();
}

function show(select) {
  close(false);
  const pop = document.createElement('div');
  pop.className = 'dd-pop'; pop.setAttribute('role', 'listbox');
  pop.setAttribute('aria-label', select.getAttribute('aria-label') || 'Choose');
  const many = select.options.length > 14;
  const filter = many ? Object.assign(document.createElement('input'), { type: 'search', placeholder: 'Type to narrow the list' }) : null;
  if (filter) { filter.setAttribute('aria-label', 'Narrow the list'); pop.append(filter); }
  const list = document.createElement('div'); list.className = 'dd-list'; pop.append(list);

  const items = [];   // { el, index, text }
  const build = () => {
    const q = (filter?.value || '').trim().toLowerCase();
    list.replaceChildren(); items.length = 0;
    let group = null;
    for (const [index, o] of [...select.options].entries()) {
      if (o.hidden) continue;
      if (q && !o.textContent.toLowerCase().includes(q)) continue;
      const g = o.parentElement.tagName === 'OPTGROUP' ? o.parentElement : null;
      if (g && g !== group) { list.append(Object.assign(document.createElement('div'), { className: 'dd-group', textContent: g.label })); }
      group = g;
      const el = document.createElement('div');
      el.className = 'dd-opt'; el.setAttribute('role', 'option'); el.id = 'dd-opt-' + index;
      el.setAttribute('aria-selected', String(index === select.selectedIndex));
      if (o.disabled) el.setAttribute('aria-disabled', 'true');
      el.append(o.textContent);
      el.addEventListener('mousemove', () => setActive(items.findIndex(it => it.index === index), false));
      el.addEventListener('click', () => { if (!o.disabled) choose(select, index); });
      list.append(el); items.push({ el, index, text: o.textContent.toLowerCase(), disabled: o.disabled });
    }
    if (!items.length) list.append(Object.assign(document.createElement('div'), { className: 'dd-empty', textContent: 'Nothing matches' }));
    setActive(Math.max(0, items.findIndex(it => it.index === select.selectedIndex)), true);
  };
  const setActive = (i, scroll) => {
    if (!open) return;
    open.items[open.active]?.el.classList.remove('dd-active');
    open.active = Math.max(0, Math.min(items.length - 1, i));
    const it = items[open.active]; if (!it) return;
    it.el.classList.add('dd-active'); pop.setAttribute('aria-activedescendant', it.el.id);
    if (scroll) it.el.scrollIntoView({ block: 'nearest' });
  };
  open = { select, pop, items, active: 0, setActive };
  // a modal <dialog> (the catalogue) sits in the top layer, above anything in <body>: the list goes inside it
  (select.closest('dialog[open]') || document.body).append(pop);

  // under the box, or above it when there is more room there; never off the screen
  const r = select.getBoundingClientRect(), vw = innerWidth, vh = innerHeight, gap = 4, edge = 8;
  const below = vh - r.bottom - gap - edge, above = r.top - gap - edge;
  const up = below < 220 && above > below;
  const maxH = Math.min(380, up ? above : below);
  pop.style.maxHeight = maxH + 'px';
  pop.style.minWidth = Math.max(160, r.width) + 'px';
  pop.style.maxWidth = Math.min(460, vw - 2 * edge) + 'px';
  build();
  const w = pop.offsetWidth;
  pop.style.left = Math.max(edge, Math.min(r.left, vw - w - edge)) + 'px';
  if (up) { pop.classList.add('dd-up'); pop.style.bottom = (vh - r.top + gap) + 'px'; } else pop.style.top = (r.bottom + gap) + 'px';
  select.classList.add('dd-open'); select.setAttribute('aria-expanded', 'true');

  let typed = '', typedAt = 0;
  const key = e => {
    const n = items.length;
    if (e.key === 'ArrowDown') { e.preventDefault(); setActive(open.active + 1, true); }
    else if (e.key === 'ArrowUp') { e.preventDefault(); setActive(open.active - 1, true); }
    else if (e.key === 'PageDown') { e.preventDefault(); setActive(open.active + 8, true); }
    else if (e.key === 'PageUp') { e.preventDefault(); setActive(open.active - 8, true); }
    else if (e.key === 'Home' && !filter) { e.preventDefault(); setActive(0, true); }
    else if (e.key === 'End' && !filter) { e.preventDefault(); setActive(n - 1, true); }
    else if (e.key === 'Enter' || (e.key === ' ' && !filter)) { e.preventDefault(); const it = items[open.active]; if (it && !it.disabled) choose(select, it.index); }
    else if (e.key === 'Escape') { e.preventDefault(); e.stopPropagation(); close(); }
    else if (e.key === 'Tab') close(false);
    else if (!filter && e.key.length === 1 && !e.ctrlKey && !e.metaKey && !e.altKey) {   // type the first letters to jump
      const now = performance.now(); typed = (now - typedAt > 700 ? '' : typed) + e.key.toLowerCase(); typedAt = now;
      const j = items.findIndex(it => it.text.startsWith(typed)); if (j >= 0) setActive(j, true);
    }
  };
  if (filter) {
    filter.addEventListener('input', build);
    filter.addEventListener('keydown', key);
    filter.focus({ preventScroll: true });
  } else {
    pop.tabIndex = -1; pop.addEventListener('keydown', key); pop.focus({ preventScroll: true });
  }
}

// with a mouse: the press on the box opens our list instead of the system's
document.addEventListener('mousedown', e => {
  const select = e.target.closest?.('select');
  if (open && !open.pop.contains(e.target) && open.select !== select) close(false);
  if (!select || touch.matches || select.multiple || select.size > 1 || select.disabled || e.button !== 0) return;
  e.preventDefault();
  if (open?.select === select) { close(); return; }
  select.focus({ preventScroll: true });
  show(select);
}, true);
// from the keyboard: Enter, Space, Alt+Down or F4 on the box open it (plain arrows still step through the values)
document.addEventListener('keydown', e => {
  const select = e.target;
  if (touch.matches || select?.tagName !== 'SELECT' || select.multiple || open) return;
  if (e.key === 'Enter' || e.key === ' ' || e.key === 'F4' || (e.altKey && e.key === 'ArrowDown')) { e.preventDefault(); show(select); }
}, true);
// the list belongs where the box is: scrolling the page or resizing closes it, as the system's list does
addEventListener('resize', () => close(false));
document.addEventListener('scroll', e => { if (open && !open.pop.contains(e.target)) close(false); }, true);
addEventListener('blur', () => close(false));
