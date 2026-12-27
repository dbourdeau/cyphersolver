/* people/<id>.html: the filters over a contributor's list (_people_pages.list_html).
   The page carries the first rows; the rest are fetched from people/all/<id>.html the first time they are needed. */
(() => {
  for (const box of document.querySelectorAll('.wbox')) {
    const list = box.querySelector('.wlist'), form = box.querySelector('.wfilt'), count = box.querySelector('.wcount');
    const step = +box.dataset.step, total = +box.dataset.n, all = box.dataset.all;
    let rows = [...list.children], loaded = !all, shown = step, pending = null;
    const nf = n => n.toLocaleString('en-US');
    const load = () => loaded ? Promise.resolve() : pending ??= fetch(new URL(all, document.baseURI)).then(r => {
      if (!r.ok) throw Error(r.status);
      return r.text();
    }).then(t => {
      rows = [...new DOMParser().parseFromString(t, 'text/html').querySelectorAll('.wlist > li')].map(li => document.adoptNode(li));
      loaded = true;
    });
    const old = box.querySelector('.wmore'), more = document.createElement('p');
    more.className = 'wmore';
    const btn = document.createElement('button');
    btn.type = 'button'; btn.className = 'btn alt';
    more.append(btn);
    if (old) { more.append(old.firstElementChild); old.replaceWith(more); } else { box.append(more); }
    const selects = form ? [...form.querySelectorAll('select')] : [];
    const clear = form?.querySelector('[type=reset]');
    const draw = () => {
      const want = selects.filter(s => s.value && s.dataset.k !== 'sort');
      const sort = selects.find(s => s.dataset.k === 'sort')?.value;
      let hit = rows.filter(li => want.every(s => (li.dataset[s.dataset.k] || '').split('|').includes(s.value)));
      if (sort === 'd') hit = hit.slice().sort((a, b) => b.dataset.d.localeCompare(a.dataset.d));
      if (sort === 'p') hit = hit.slice().sort((a, b) => b.dataset.p - a.dataset.p);
      const n = loaded || want.length ? hit.length : total;
      list.replaceChildren(...hit.slice(0, shown));
      const on = Math.min(shown, n);
      count.textContent = !n ? 'No target matches these filters.' : on < n ? `${nf(on)} of ${nf(n)} shown` : `${nf(n)} target${n === 1 ? '' : 's'}`;
      more.hidden = on >= n;
      btn.textContent = `Show ${nf(Math.min(step, n - on))} more`;
      if (clear) clear.hidden = !want.length && !sort;
    };
    const update = () => {
      box.setAttribute('aria-busy', 'true');
      return load().then(draw, () => { pending = null; count.innerHTML = `The rest of the list did not load. <a href="${all}">Open it on its own page</a>.`; })
        .finally(() => box.removeAttribute('aria-busy'));
    };
    btn.addEventListener('click', () => {
      const from = shown;
      shown += step;
      update().then(() => list.children[from]?.querySelector('summary')?.focus({ preventScroll: true }));
    });
    if (form) {
      form.hidden = false;
      form.addEventListener('change', () => { shown = step; update(); });
      form.addEventListener('submit', e => e.preventDefault());
      form.addEventListener('reset', () => setTimeout(() => { shown = step; update(); }));
    }
    draw();
  }
})();
