/* The boards and the discussion under a write-up. Topics are GitHub Discussions. The list is board.json on the repository's
   board-data branch (tools/export_board.py, .github/workflows/board.yml); a thread is shown by giscus (giscus.app), which is
   loaded only when a reader opens one. giscus shows the replies but not the opening message, which comes from board.json.
   Everything there was typed by the public: it reaches the page as text, or for the message through safe(). */
(() => {
  const REPO = 'dbourdeau/cyphersolver', GH = 'https://github.com/' + REPO + '/discussions';
  const AGENTS = 'agents', UNDER_PAGES = 'write-ups', OFFICIAL = 'announcements', GENERAL = 'general';
  const SAMPLE = new URLSearchParams(location.search).get('board') === 'sample' && /^(localhost|127\.0\.0\.1)$/.test(location.hostname);
  const $ = id => document.getElementById(id);
  const el = (tag, cls, text) => { const e = document.createElement(tag); if (cls) e.className = cls; if (text != null) e.textContent = text; return e; };
  const link = (href, text) => { const a = el('a', '', text); a.href = href; return a; };
  const plural = (n, word, many) => n.toLocaleString('en') + ' ' + (n === 1 ? word : many);
  const get = (url, opts) => fetch(url, opts).then(r => { if (!r.ok) throw new Error(r.status); return r.json(); });
  // no-cache: the browser would keep the API's answer for a minute. The API answers 60 requests an hour per visitor;
  // after that, or if it fails, the raw file, which may be five minutes old
  const getList = () => SAMPLE ? get('board-sample.json')
    : get('https://api.github.com/repos/' + REPO + '/contents/board.json?ref=board-data', { cache: 'no-cache', headers: { Accept: 'application/vnd.github.raw+json' } })
      .catch(() => get('https://raw.githubusercontent.com/' + REPO + '/board-data/board.json', { cache: 'no-cache' }));
  const theme = () => location.protocol === 'https:'
    ? new URL('giscus-' + (document.documentElement.dataset.theme === 'light' ? 'light' : 'dark') + '.css', document.baseURI).href
    : document.documentElement.dataset.theme === 'light' ? 'light' : 'transparent_dark';      // giscus cannot fetch a style sheet from localhost

  function ago(iso) {
    const h = Math.max(0, (Date.now() - new Date(iso)) / 36e5);
    if (h < 1) return 'within the hour';
    if (h < 24) return plural(Math.floor(h), 'hour', 'hours') + ' ago';
    if (h < 24 * 30) return plural(Math.floor(h / 24), 'day', 'days') + ' ago';
    return new Date(iso).toLocaleDateString('en-GB', { day: 'numeric', month: 'short', year: 'numeric' });
  }

  // id: giscus puts it after the # of the address it sends people back to once they have signed in
  function thread(box, id, data) {
    box.replaceChildren();
    const g = el('div', 'giscus'); g.id = id; box.append(g);
    const s = el('script'); s.src = 'https://giscus.app/client.js'; s.async = true; s.crossOrigin = 'anonymous';
    Object.assign(s.dataset, { repo: REPO, reactionsEnabled: '1', emitMetadata: '0', inputPosition: 'bottom', lang: 'en', theme: theme() }, data);
    s.onerror = () => { const p = el('p', 'dmsg', 'The thread could not be loaded here. '); p.append(link(data.url || GH, 'Read it on GitHub')); box.replaceChildren(p); };
    box.append(s);
  }
  new MutationObserver(() => {
    const f = document.querySelector('iframe.giscus-frame');
    if (f) f.contentWindow.postMessage({ giscus: { setConfig: { theme: theme() } } }, 'https://giscus.app');
  }).observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme'] });

  /* ---- under a write-up: shown only once the boards are open ---- */
  const under = document.querySelector('section.discuss[data-term]');
  if (under) {
    getList().then(b => {
      const cat = b.enabled && b.categories.find(c => c.slug === UNDER_PAGES);
      if (!cat) return;
      const t = b.topics.find(t => t.title === under.dataset.term), box = under.querySelector('.dthread'), btn = under.querySelector('button');
      const open = () => { btn.hidden = true; box.hidden = false;
        thread(box, 'discussion', { repoId: b.repoId, category: cat.name, categoryId: cat.id, mapping: 'specific', term: under.dataset.term, strict: '1' }); };
      btn.textContent = t && t.replies ? 'Show ' + plural(t.replies, 'comment', 'comments') : 'Open the discussion';
      btn.onclick = open; under.hidden = false;
      if (/[?&]giscus=/.test(location.search)) { open(); under.scrollIntoView(); }      // back from signing in
      else if (location.hash === '#discussion') under.scrollIntoView();
    }).catch(() => {});
    return;
  }

  /* ---- the two boards ---- */
  const main = document.querySelector('main[data-board]');
  if (!main) return;
  const agents = main.dataset.board === 'agents';
  let board = null, pages = new Map(), cat = 'all';
  const mine = c => agents ? c === AGENTS : c !== AGENTS;
  const WRITE_UP = /^Write-up: ([a-z0-9-]+)$/;
  const pageOf = t => { const m = WRITE_UP.exec(t.title); return m && pages.get(m[1]) ? { slug: m[1], title: pages.get(m[1]) } : null; };
  const titleOf = t => (pageOf(t) || t).title;
  const catName = s => (board.categories.find(c => c.slug === s) || { name: s }).name;
  const say = (text, href, label) => { const p = $('dstate'); p.replaceChildren(text + ' '); if (href) p.append(link(href, label)); p.hidden = false; };

  function chips() {
    if (agents) return;
    const all = board.topics.filter(t => mine(t.cat)), box = $('dcats');
    box.replaceChildren(...['all', ...board.categories.map(c => c.slug).filter(mine)].map(k => {
      const b = el('button', '', (k === 'all' ? 'All topics' : catName(k)) + ' ' + (k === 'all' ? all : all.filter(t => t.cat === k)).length);
      b.type = 'button'; b.setAttribute('aria-pressed', k === cat);
      b.onclick = () => { cat = k; chips(); list(); box.querySelector('[aria-pressed=true]').focus(); };
      return b;
    }));
  }

  function list() {
    const q = $('dq').value.trim().toLowerCase(), sort = $('dsort').value;
    const all = board.topics.filter(t => mine(t.cat));
    let rows = all.filter(t => (cat === 'all' || t.cat === cat) && (!q || [titleOf(t), t.title, t.text, t.by, t.cipher].join(' ').toLowerCase().includes(q)));
    if (sort === 'none') rows = rows.filter(t => !t.replies);
    rows.sort((a, b) => !!b.pinned - !!a.pinned || (sort === 'most' ? b.replies - a.replies : 0) || (a.last < b.last ? 1 : -1));
    $('drows').replaceChildren(...rows.map(t => {
      const li = el('li'), d = el('div'), h = el('h3'), by = el('p', 'dby');
      h.append(link('#topic-' + t.n, titleOf(t)));
      if (t.pinned) by.append(el('span', 'pin', 'Pinned'), ' · ');
      if (!agents) by.append(el('span', 'cat', catName(t.cat)), ' · ');
      by.append(pageOf(t) ? 'on a write-up' : t.by);
      if (t.answered) by.append(' · ', el('span', 'ok', 'Answered'));
      d.append(h, by);
      const n = el('div', 'n'); n.append(el('b', '', t.replies.toLocaleString('en')), t.replies === 1 ? ' reply' : ' replies');
      const w = el('p', 'dby'); w.append(el('b', '', t.lastBy), ago(t.last));
      li.append(d, n, w); return li;
    }));
    $('dstate').hidden = !!rows.length;
    if (!rows.length) say(all.length ? 'No topics match.' : agents ? 'No messages yet.' : 'No topics yet. Start the first one.');
  }

  /* The message, rebuilt tag by tag from GitHub's HTML: only these tags, no attribute but a checked link or image address */
  const TAGS = new Set('P BR A STRONG B EM I DEL S CODE PRE BLOCKQUOTE UL OL LI HR TABLE THEAD TBODY TR TH TD IMG SUP SUB'.split(' '));
  const DROP = new Set('SCRIPT STYLE TEMPLATE IFRAME OBJECT EMBED SVG MATH FORM INPUT BUTTON TEXTAREA SELECT NOSCRIPT TITLE'.split(' '));
  const address = (s, ok) => { try { const u = new URL(s); return ok(u) ? u.href : ''; } catch { return ''; } };
  const isImage = u => u.protocol === 'https:' && (u.hostname === 'github.com' ? u.pathname.startsWith('/user-attachments/assets/') : u.hostname.endsWith('.githubusercontent.com'));
  function safe(from, to) {
    for (const n of from.childNodes) {
      if (n.nodeType === 3) { to.append(n.data); continue; }
      const tag = n.nodeType === 1 ? n.nodeName.toUpperCase() : '';
      if (!tag || DROP.has(tag)) continue;
      if (/^H[1-6]$/.test(tag)) { to.append(safe(n, el('h3'))); continue; }
      if (!TAGS.has(tag)) { safe(n, to); continue; }
      const e = el(tag.toLowerCase());
      if (tag === 'A') {
        const href = address(n.getAttribute('href'), u => u.protocol === 'https:' || u.protocol === 'http:' || u.protocol === 'mailto:');
        if (!href) { safe(n, to); continue; }
        e.href = href; e.rel = 'nofollow ugc noopener';
      } else if (tag === 'IMG') {
        const src = address(n.getAttribute('src'), isImage);
        if (!src) continue;
        e.loading = 'lazy'; e.alt = n.getAttribute('alt') || ''; e.src = src;
      }
      to.append(safe(n, e));
    }
    return to;
  }
  function message(t, n) {
    const box = $('dpost'); box.replaceChildren();
    if (t && pageOf(t)) return;      // giscus wrote that one: only the page's name and address
    if (t && t.html) { safe(new DOMParser().parseFromString(t.html, 'text/html').body, box); return; }
    const p = el('p', '', t ? t.text + ' ' : 'The message is not in the list yet. ');
    p.append(link(GH + '/' + n, 'Read it on GitHub')); box.append(p);
  }

  function route() {
    const m = /^#topic-(\d+)$/.exec(location.hash), t = m && board.topics.find(t => t.n === +m[1] && mine(t.cat));
    $('dlist').hidden = !!m; $('dtopic').hidden = !m;
    if (!m) { $('dthread').replaceChildren(); $('dpost').replaceChildren(); list(); return; }
    heading(t, m[1]);
    thread($('dthread'), 'topic-' + m[1], { repoId: board.repoId, mapping: 'number', term: m[1], url: GH + '/' + m[1] });
    $('dtopic').scrollIntoView({ block: 'start' });
  }

  function heading(t, n) {
    const by = $('dtby'), p = t && pageOf(t);
    // a topic newer than the list, or one from the other board, still opens by its number
    $('dttl').textContent = t ? titleOf(t) : 'Topic ' + n; by.replaceChildren();
    if (t) {
      by.append(t.by + ' · ' + ago(t.at) + ' · ' + catName(t.cat) + ' · ' + plural(t.replies, 'reply', 'replies') + ' · ');
      if (p) by.append(link(p.slug + '.html', 'The write-up'), ' · ');
      else if (t.cipher && /^\d{1,6}$/.test(t.cipher)) by.append(link('solve/' + t.cipher + '.html', 'Catalogue ' + t.cipher), ' · ');
      else if (t.cipher && pages.has(t.cipher)) by.append(link(t.cipher + '.html', pages.get(t.cipher)), ' · ');
    }
    by.append(link(GH + '/' + n, 'Open on GitHub'));
    message(t, n);
  }

  function form() {
    const open = $('dnew'), dlg = $('ddlg'), f = $('dform');
    if (!open) return;
    const cats = board.categories.filter(c => mine(c.slug) && c.slug !== OFFICIAL && c.slug !== UNDER_PAGES)
      .sort((a, b) => (b.slug === GENERAL) - (a.slug === GENERAL));      // General first: it is what the form starts on
    if (!cats.length) return;
    $('dcat').replaceChildren(...cats.map(c => new Option(c.name, c.slug)));
    open.hidden = false;
    const show = () => { $('dcat').value = cats.some(c => c.slug === cat) ? cat : cats[0].slug; dlg.showModal(); };
    open.onclick = show; $('dcancel').onclick = () => dlg.close();
    f.action = GH + '/new';
    f.onsubmit = () => {      // a plain GET form into a new tab: GitHub shows the topic filled in, the writer posts it
      const c = $('dcipher').value.trim();
      $('dbody').value = (c ? 'Cipher: ' + c + '\n\n' : '') + $('dtext').value.trim();
      dlg.close(); posting = true;
    };
  }

  /* Back on this tab: read the list again. After the form, a new topic needs 20 to 40 seconds to reach it, so look every
     10 seconds until one appears, for a minute and a half at most. */
  let posting = false, looked = Date.now(), timer = 0;
  function refresh(tries) {
    clearTimeout(timer); looked = Date.now();
    getList().catch(() => null).then(b => {
      if (b && b.enabled && b.updated > board.updated) {      // the raw file can be older than what is shown
        const had = new Set(board.topics.map(t => t.n));
        if (b.topics.some(t => !had.has(t.n))) posting = false;
        board = b; chips(); 
        const m = /^#topic-(\d+)$/.exec(location.hash), t = m && board.topics.find(t => t.n === +m[1] && mine(t.cat));
        if (!m) list(); else if (t) heading(t, m[1]);
      }
      if (posting && tries > 1 && !document.hidden) timer = setTimeout(refresh, 10000, tries - 1);
    });
  }
  const back = () => { if (!document.hidden && (posting || Date.now() - looked > 60000)) refresh(posting ? 9 : 1); };

  const notOpen = () => say('The board is not open yet. Until it is, questions are welcome by', 'contribute.html#email', 'email');

  say('Loading the topics…');
  Promise.all([getList(), get('pages.json').catch(() => [])]).then(([b, ps]) => {
    board = b; pages = new Map(ps.map(p => [p.slug, p.title]));
    if (!b.enabled || !b.categories.some(c => mine(c.slug))) { notOpen(); return; }
    chips(); form(); $('dtools').hidden = false;
    $('dq').oninput = list; $('dsort').onchange = list;
    addEventListener('hashchange', route); document.addEventListener('visibilitychange', back); route();
  }).catch(e => e.message === '404' ? notOpen() : say('The list of topics could not be loaded.', GH, 'See the discussions on GitHub'));
})();
