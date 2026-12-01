// The signs of Penn LJS 51 grouped by shape across ciphers (shapes.json, from targets/ljs51corpus/shapes/page.py).
// Tiles come from the 3D viewer's glyph sprites (../ljs51-book/glyphs/<image>.jpg, 32-px tiles, 16 a row).
(async () => {
  const $ = id => document.getElementById(id);
  let data;
  try { data = await fetch('shapes.json').then(r => { if (!r.ok) throw 0; return r.json(); }); }
  catch (e) { $('summary').textContent = 'The shape data could not be loaded.'; return; }
  const G = data.groups, PX = 48, S = PX / 32, SHOW = 36;
  const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const fol = k => k >= 999 ? '' : `${Math.floor(k / 2)}${k % 2 ? 'v' : 'r'}`;
  const tile = ([c, l, let_, n, img, t], cap = c) =>
    `<a class="g" href="index.html#${encodeURIComponent(c)}/${encodeURIComponent(l)}" title="Cipher ${esc(c)}, sign ${esc(l)}${let_ ? ' = ' + let_ : ''}, ${n}× in the cipher. Open its row in the sign list.">` +
    `<i style="width:${PX}px;height:${PX}px;background-image:url(../ljs51-book/glyphs/${img}.jpg);background-position:${-(t % 16) * PX}px ${-Math.floor(t / 16) * PX}px;background-size:${16 * PX}px auto"></i>` +
    `<b lang="ar">${let_ || '&nbsp;'}</b><small>${esc(cap)}</small></a>`;
  const letters = g => g.letters.map(([l, n]) => `<bdi class="lt"><span lang="ar">${l}</span>&thinsp;${n}</bdi>`).join(" · ");
  const big = G.filter(g => g.ciphers >= 3);
  const signsIn = big.reduce((s, g) => s + g.signs.length, 0);
  $('summary').innerHTML = `${big.length} shapes are each drawn in three or more ciphers, and they hold ${signsIn.toLocaleString('en')} of the book’s ${data.total_signs.toLocaleString('en')} signs (see below for how they are counted). ` +
    `${big.filter(g => g.ciphers >= 10).length} shapes recur in ten ciphers or more, ${big.filter(g => g.ciphers >= 30).length} in thirty or more. The commonest is drawn in ${G[0].ciphers} ciphers and stands for ${G[0].letters.length} different letters.`;

  // highlight cards: the most reused shape, the one that keeps its letter best, the one confined to the fewest leaves
  const loyal = big.filter(g => g.ciphers >= 8).sort((a, b) => b.loyal - a.loyal || b.ciphers - a.ciphers)[0];
  const narrow = big.filter(g => g.ciphers >= 5).sort((a, b) => (a.last - a.first) - (b.last - b.first))[0];
  const spread = big.slice().sort((a, b) => b.letters.length - a.letters.length)[0];
  const card = (g, title, text) => `<div class="hl-card"><h3>${title}</h3><div class="strip">${g.signs.slice(0, 6).map(s => tile(s)).join('')}</div><p>${text} <a href="#shape-${g.id}">Shape ${g.id} →</a></p></div>`;
  $('highlights').innerHTML = card(G[0], 'Drawn most often', `In ${G[0].ciphers} ciphers, from f. ${fol(G[0].first)} to f. ${fol(G[0].last)}, as ${G[0].letters.length} different letters.`) +
    card(spread, 'Serves the most letters', `${spread.letters.length} different letters in ${spread.ciphers} ciphers.`) +
    (loyal ? card(loyal, 'Keeps its letter best', `<span lang="ar">${loyal.letters[0][0]}</span> in ${loyal.letters[0][1]} of its ${loyal.ciphers} ciphers.`) : '') +
    (narrow ? card(narrow, 'Confined to one stretch of the book', `${narrow.ciphers} ciphers, all between f. ${fol(narrow.first)} and f. ${fol(narrow.last)}.`) : '');

  const famOrder = Object.keys(data.families);
  let fam = '';
  $('fams').innerHTML = `<button type="button" aria-pressed="true" data-f="">all</button>` + famOrder.map(f => `<button type="button" aria-pressed="false" data-f="${f}">${esc(data.families[f])}</button>`).join('');
  $('fams').addEventListener('click', e => {
    const b = e.target.closest('button'); if (!b) return;
    fam = b.dataset.f; for (const x of $('fams').children) x.setAttribute('aria-pressed', x === b); render();
  });
  const sorts = {
    ciphers: (a, b) => b.ciphers - a.ciphers || b.occ - a.occ,
    family: (a, b) => famOrder.indexOf(a.family) - famOrder.indexOf(b.family) || b.ciphers - a.ciphers,
    first: (a, b) => a.first - b.first || b.ciphers - a.ciphers,
    loyal: (a, b) => b.loyal - a.loyal || b.ciphers - a.ciphers,
    spread: (a, b) => b.letters.length - a.letters.length || b.ciphers - a.ciphers,
  };
  function row(g) {
    const more = g.signs.length > SHOW;
    return `<article class="shape" id="shape-${g.id}"><h3>Shape ${g.id} <span class="meta">· ${g.ciphers} ciphers · ${g.occ} occurrences · ff. ${fol(g.first)}–${fol(g.last)} · ${esc(data.families[g.family])}</span></h3>` +
      `<p class="lets" dir="ltr">Letters (one per cipher): ${letters(g)}</p>` +
      `<div class="strip">${g.signs.slice(0, SHOW).map(s => tile(s)).join('')}${more ? `<button type="button" class="more" data-id="${g.id}">all ${g.signs.length} →</button>` : ''}</div></article>`;
  }
  function render() {
    const q = $('letter').value.trim();
    const list = G.filter(g => (g.ciphers >= 3 || $('pairs').checked) && (!fam || g.family === fam) && (!q || g.letters.some(([l]) => l === q)))
      .sort(sorts[$('sort').value]);
    $('count').textContent = `${list.length} shapes`;
    $('groups').innerHTML = list.map(row).join('');
    if (location.hash.startsWith('#shape-')) { const el = document.getElementById(location.hash.slice(1)); if (el) el.scrollIntoView(); }
  }
  $('groups').addEventListener('click', e => {
    const b = e.target.closest('button.more'); if (!b) return;
    const g = G.find(x => x.id === +b.dataset.id);
    b.parentElement.innerHTML = g.signs.map(s => tile(s)).join('');
  });
  for (const id of ['sort', 'pairs']) $(id).addEventListener('change', render);
  $('letter').addEventListener('input', render);
  window.addEventListener('hashchange', () => { const el = document.getElementById(location.hash.slice(1)); if (el) el.scrollIntoView(); });
  // a link to a shape found in only two ciphers (from a key table) shows those shapes, which are hidden by default
  const linked = () => { const m = /^#shape-(\d+)$/.exec(location.hash); const g = m && G.find(x => x.id === +m[1]);
    if (g && g.ciphers < 3 && !$('pairs').checked) { $('pairs').checked = true; render(); } };
  linked(); window.addEventListener('hashchange', linked);
  render();
})();
