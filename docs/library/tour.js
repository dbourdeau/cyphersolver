// Guided tours (tours.json): a short sequence of books on one theme. Each stop opens its book at its first figure,
// with a caption card: the tour's introduction at the first stop, then the book's own title, date, place and
// outcome, as the catalogue gives them. Text only, in every room; Previous, Next, and Play (a stop every 25 s,
// paused while the reader turns pages). The tour travels in the address (?tour=<id>&stop=<n>), so it survives the
// book changing, and a book on this room's shelf is fetched from the shelf.
const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));

export async function addTours({ button, list, params, go, current }) {
  const tours = await fetch(new URL('tours.json', import.meta.url)).then(r => r.ok ? r.json() : []).catch(() => []);
  if (!tours.length || !button) return;
  const byId = id => list.find(b => b.id === id || b.id === 'w-' + id);
  for (const t of tours) t.stops = t.stops.map(byId).filter(Boolean);
  const css = document.createElement('style');
  css.textContent = `
    #tourList, #tourCard { font: 14px/1.45 "Iowan Old Style","Palatino Linotype",Palatino,Georgia,serif; color: #efe6d4; }
    #tourList { width: min(32rem, 94vw); padding: 0; border: 1px solid rgba(239,230,212,.22); border-radius: 10px; background: #1a1612; }
    #tourList::backdrop { background: rgba(10,8,6,.55); }
    #tourList h2 { font-size: 18px; margin: 14px 16px 6px; } #tourList ul { list-style: none; margin: 0; padding: 0 8px 12px; }
    #tourList li { padding: 8px; border-top: 1px solid rgba(239,230,212,.08); display: grid; grid-template-columns: 1fr auto; gap: 2px 10px; align-items: center; }
    #tourList li p { margin: 0; color: #a99f8c; font-size: 13px; grid-column: 1; } #tourList li button { grid-row: 1 / span 2; grid-column: 2; }
    #tourList form { display: flex; justify-content: flex-end; margin: 0; padding: 8px 12px 0; }
    #tourCard { position: fixed; left: calc(var(--dockw, 74px) + 28px); bottom: calc(126px + env(safe-area-inset-bottom)); width: min(26rem, calc(100vw - 32px)); z-index: 22;
      background: rgba(26,22,18,.9); -webkit-backdrop-filter: blur(12px); backdrop-filter: blur(12px);
      border: 1px solid rgba(217,166,90,.35); border-radius: 14px; padding: 10px 12px; box-shadow: 0 14px 40px rgba(0,0,0,.42); }
    #tourCard .k { color: #d9a65a; font-size: 12px; letter-spacing: .04em; } #tourCard h3 { margin: 2px 0 2px; font-size: 15px; }
    #tourCard .m { color: #a99f8c; font-size: 12.5px; } #tourCard .o { color: #b8c7a6; font-size: 12.5px; } #tourCard .o.open { color: #c9a0a0; }
    #tourCard .intro { margin: 6px 0 4px; color: #cfc4ad; font-size: 13px; }
    #tourCard .acts { display: flex; gap: 6px; margin-top: 8px; flex-wrap: wrap; }
    #tourList { border-radius: 14px; box-shadow: 0 18px 50px rgba(0,0,0,.5); }
    @media (max-width: 760px), (pointer: coarse) and (max-width: 1024px) {
      #tourCard { left: 8px; right: 8px; width: auto; bottom: calc(160px + env(safe-area-inset-bottom)); padding: 8px 10px; } #tourCard .intro { display: none; }
      #tourList { width: 100vw; max-width: 100vw; margin: auto 0 0; border-radius: 16px 16px 0 0; }
    }`;
  document.head.append(css);

  const dlg = document.createElement('dialog');
  dlg.id = 'tourList'; dlg.setAttribute('aria-label', 'Guided tours');
  dlg.innerHTML = `<form method="dialog"><button aria-label="Close">×</button></form><h2>Guided tours</h2><ul>${tours.map(t =>
    `<li><strong>${esc(t.title)}</strong><p>${esc(t.intro)} ${t.stops.length} books.</p><button type="button" data-tour="${esc(t.id)}">Start</button></li>`).join('')}</ul>`;
  document.body.append(dlg);
  dlg.addEventListener('click', e => { const id = e.target.closest('[data-tour]')?.dataset.tour; if (id) { dlg.close(); start(id, 0); } });
  button.hidden = false;
  button.onclick = () => dlg.showModal();

  function start(id, n) { const t = tours.find(x => x.id === id); if (t?.stops[n]) go(t.stops[n].id, id, n); }

  // ---- the card at a stop -------------------------------------------------------------------------------
  const t = tours.find(x => x.id === params.get('tour'));
  const n = +params.get('stop') || 0;
  if (!t || !t.stops[n]) return;
  const b = t.stops[n];
  const card = document.createElement('section');
  card.id = 'tourCard'; card.setAttribute('aria-label', `Tour: ${t.title}`);
  const outcome = b.kind === 'unsolved' ? `Not solved${b.catalogueId ? ` · open in the catalogue (no. ${b.catalogueId})` : ''}` : (b.outcome || '');
  card.innerHTML = `<div class="k">${esc(t.title)} · stop ${n + 1} of ${t.stops.length}</div>
    <h3>${esc(b.title)}</h3><div class="m">${esc([b.date, b.place].filter(Boolean).join(' · '))}</div>
    <div class="o${b.kind === 'unsolved' ? ' open' : ''}">${esc(outcome)}</div>
    ${n === 0 ? `<p class="intro">${esc(t.intro)}</p>` : ''}
    <div class="acts"><button type="button" data-a="prev"${n ? '' : ' disabled'}>← Previous</button>
      <button type="button" data-a="next">${n + 1 < t.stops.length ? 'Next →' : 'Finish'}</button>
      <button type="button" data-a="play" aria-pressed="${params.get('play') === '1'}">${params.get('play') === '1' ? 'Pause' : 'Play'}</button>
      <button type="button" data-a="end">End tour</button></div>`;
  document.body.append(card);
  let timer = null;
  const playing = () => params.get('play') === '1';
  const next = () => n + 1 < t.stops.length ? go(t.stops[n + 1].id, t.id, n + 1) : end();
  const end = () => { card.remove(); const u = new URL(location.href); for (const k of ['tour', 'stop', 'play']) u.searchParams.delete(k); history.replaceState(history.state, '', u); clearTimeout(timer); };
  const arm = () => { clearTimeout(timer); if (playing()) timer = setTimeout(next, 25000); };
  card.addEventListener('click', e => {
    const a = e.target.closest('[data-a]')?.dataset.a;
    if (a === 'prev') go(t.stops[n - 1].id, t.id, n - 1);
    if (a === 'next') next();
    if (a === 'end') end();
    if (a === 'play') {
      params.set('play', playing() ? '0' : '1');
      e.target.textContent = playing() ? 'Pause' : 'Play'; e.target.setAttribute('aria-pressed', String(playing()));
      arm();
    }
  });
  // reading pauses the clock: a page turned restarts it
  addEventListener('keydown', arm); document.addEventListener('pointerdown', e => { if (!card.contains(e.target)) arm(); });
  arm();
}
