// Home page controls and shortcuts.
// The cipher wheel (hero-dial.js, its engine and three.js, about 1.5 MB) stands as a still until it is wanted: on a
// computer it is fetched once the page has loaded and the browser is idle, on a phone or with data saving on when touched.
(()=>{
  const tag=document.getElementById('dial-script'), dial=document.querySelector('.dial');
  if(!tag||!dial) return;
  const wheel=dial.querySelector('.wheel');
  let woken=false;
  const wake=()=>{ if(woken) return; woken=true; dial.classList.add('live');
    const s=document.createElement('script'); s.src=tag.getAttribute('src'); document.body.append(s); };
  wheel.addEventListener('click',wake,{once:true});
  if(matchMedia('(max-width:760px)').matches || (navigator.connection&&navigator.connection.saveData)) return;
  const soon=()=>'requestIdleCallback' in window?requestIdleCallback(wake,{timeout:2500}):setTimeout(wake,600);
  if(document.readyState==='complete') soon(); else addEventListener('load',soon,{once:true});
})();
(()=>{
  // random cipher
  const rb=document.querySelector('.randbtn');
  if(rb) rb.addEventListener('click',async()=>{ try{ const ps=await (await fetch('pages.json')).json();
    location.href=ps[Math.floor(Math.random()*ps.length)].slug+'.html'; }catch(e){ location.href='writeups.html'; } });

  // the hero video: herovid.js. It waits in a dialog; the film button opens it and plays it from the start with sound,
  // closing it stops it. Without JavaScript, or without <dialog>, the button is a plain link to the file.
  // the poster shelf (_films_page.py): a card opens the dialog with its data-film id; a card with no dialog stays a link
  const bound=new Set();
  const fds=[...document.querySelectorAll('.filmdlg')];
  document.querySelectorAll('.filmbtn,.filmcard[data-film]').forEach((fb,i)=>{
    const fd=fb.dataset.film?document.querySelector(`.filmdlg[data-film="${fb.dataset.film}"]`):fds[i]; if(!fd || !fd.showModal) return;
    const fv=fd.querySelector('video'), yt=fd.querySelector('iframe[data-src]');   // a YouTube player loads on opening only
    fb.addEventListener('click',e=>{ e.preventDefault(); if(fv&&fv.dataset.poster){ fv.poster=fv.dataset.poster; delete fv.dataset.poster; } fd.showModal(); if(yt) yt.src=yt.dataset.src; const b=fd.querySelector('.hv-sound'); if(b) b.click(); });
    if(bound.has(fd)) return;
    bound.add(fd);
    fd.addEventListener('close',()=>{ if(fv) fv.pause(); if(yt) yt.removeAttribute('src'); });
    fd.addEventListener('click',e=>{ if(e.target===fd || e.target.closest('.film-x')) fd.close(); });
  });

  // On a phone the four reference sections (results, browse, the catalogue queue, contributors) fold to a row each:
  // style.css hides their bodies under html.js until .open. The row is the heading, with a hint of what is inside and
  // a button over it; a link to anything inside a folded section opens it first.
  const setOpen=(s,on)=>{ s.classList.toggle('open',on); const b=s.querySelector('.fold-btn');
    b.setAttribute('aria-expanded',String(on)); b.setAttribute('aria-label',(on?'Hide: ':'Show: ')+b.dataset.name); };
  [['#scoreboard',s=>{ const b=s.querySelector('.progress-summary h3'); return b?b.textContent:''; }],
   ['.browse',s=>{ const m=/([\d,]+) write-ups/.exec(s.textContent); return m?m[1]+' write-ups':''; }],
   ['.catq',s=>{ const m=/^\s*([\d,]+)/.exec((s.querySelector('p')||{}).textContent||''); return m?m[1]+' open':''; }],
   ['#contributors',()=>'sources']].forEach(([q,hint])=>{
    const s=document.querySelector(q), h=s&&s.querySelector('h2'); if(!h) return;
    const name=[...h.childNodes].filter(n=>n.nodeType===3).map(n=>n.textContent).join('').trim(), t=document.createElement('span'), b=document.createElement('button');
    t.className='fold-hint'; t.textContent=hint(s);
    b.type='button'; b.className='fold-btn'; b.dataset.name=name;
    h.append(t,b); s.classList.add('folds'); setOpen(s,false);
    b.addEventListener('click',()=>setOpen(s,!s.classList.contains('open')));
  });
  const unfold=()=>{ let t=null; try{ t=location.hash.length>1&&document.getElementById(decodeURIComponent(location.hash.slice(1))); }catch(e){}
    const s=t&&t.closest('.folds'); if(s&&!s.classList.contains('open')){ setOpen(s,true); t.scrollIntoView(); } };
  unfold(); addEventListener('hashchange',unfold);
  document.addEventListener('click',e=>{ if(e.target.closest('a[href^="#"]')) setTimeout(unfold,0); });

  // ...and a bar of the common routes comes up once the hero's own buttons have scrolled away
  const cta=document.querySelector('.hero-cta');
  if(cta && 'IntersectionObserver' in window){
    const bar=document.createElement('nav'); bar.className='tabbar'; bar.setAttribute('aria-label','Shortcuts');
    bar.innerHTML='<a href="writeups.html">Results</a><a href="catalogue.html">Help solve</a>'+
      '<button type="button"><svg width="14" height="14" viewBox="0 0 16 16" aria-hidden="true"><circle cx="7" cy="7" r="4.6" fill="none" stroke="currentColor" stroke-width="1.6"/><path d="M10.5 10.5L14 14" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg>Search</button>';
    document.body.append(bar);
    bar.querySelector('button').addEventListener('click',()=>{ const b=document.querySelector('.searchbtn'); if(b) b.click(); });
    new IntersectionObserver(es=>bar.classList.toggle('on',!es[0].isIntersecting && es[0].boundingClientRect.top<0)).observe(cta);
  }

})();
// Version the dismissal key by update date so earlier dismissals don't hide new notices.
(function(){
  const KEY='notice-crypto-restrict-2026-12-21';
  try{ if(localStorage.getItem(KEY)==='off' || sessionStorage.getItem(KEY)==='seen') return; }catch(e){}
  if(new URLSearchParams(location.search).has('nonotice')) return;
  const host=document.querySelector('#project');
  if(!host) return;
  const wrap=document.createElement('details');
  wrap.className='hc-notice';
  wrap.innerHTML=`<summary>Notice &middot; AI providers are restricting cryptanalysis</summary>
    <p><strong>Update, 21 December 2026.</strong> Anthropic has released <a href="https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6" target="_blank" rel="noopener">Claude Opus 5.6</a>. We tried it on a historical cryptanalysis request, and it worked. Based on that experience, we recommend Claude for historical research on Cyphersolver. Anthropic&rsquo;s cryptography safeguards still apply, so other requests may get different results.</p>
    <p>OpenAI and Anthropic said on 5 December 2026 that they are adding safeguards so their models do not help develop attacks on modern cryptography (<a href="https://openai.com/index/joint-statement-recent-advances-cryptography" target="_blank" rel="noopener">joint statement</a>). In our own work, OpenAI models now refuse cryptanalysis requests even when the cipher is historical and centuries old. We expect similar limits may reach the other major models, Google's included. If that happens, new readings on this site may slow down or stop. The results already published, and the keys and transcriptions behind them, stay up.</p>
    <p>We will also evaluate other models, such as Mistral and DeepSeek, on historical ciphers and report back here. We encourage our contributors to experiment with ways to continue this historical research as these restrictions arrive, and to tell us what works.</p>
    <div class="row"><label><input type="checkbox"> Don't show this again</label><button class="ok" type="button">Close</button></div>
`;
  wrap.querySelector('.ok').addEventListener('click',()=>{
    try{
      if(wrap.querySelector('input').checked) localStorage.setItem(KEY,'off');
      sessionStorage.setItem(KEY,'seen');
    }catch(e){}
    wrap.remove();
  });
  host.append(wrap);
})();
// Community news: the read bar of 1 January 2027.
(function(){
  const KEY='notice-read-bar-2027-01-01';
  try{ if(localStorage.getItem(KEY)==='off' || sessionStorage.getItem(KEY)==='seen') return; }catch(e){}
  if(new URLSearchParams(location.search).has('nonotice')) return;
  const host=document.querySelector('#project');
  if(!host) return;
  const wrap=document.createElement('details');
  wrap.className='hc-notice';
  wrap.innerHTML=`<summary>Community news &middot; What counts as &ldquo;read&rdquo; has changed</summary>
    <p><strong>1 January 2027.</strong> A text now counts as <strong>read</strong> when at least 75% of its cipher words read as sense, and as <strong>read in part</strong> from 40%. The bar was 95% before, which was harsh, above all on code books. The new thresholds are the ones George Lasry uses for deciphered and partially deciphered.</p>
    <p>One rule stays: the words must build coherent sentences. Loose words are &ldquo;decoded, not read&rdquo; at any percentage.</p>
    <p>We applied the new bar to the counts already on record: 615 targets moved up to read, and 34 moved down to not read. No text was deciphered or counted again, and the percentages on the pages are the same as before. Where a page still mentions 95%, it says that this was the earlier bar. <a href="method.html#decoded-is-not-read">How we decide what is read</a>.</p>
    <p>If the label on your contribution looks wrong, please <a href="https://github.com/dbourdeau/cyphersolver/issues" target="_blank" rel="noopener">open an issue</a>.</p>
    <div class="row"><label><input type="checkbox"> Don't show this again</label><button class="ok" type="button">Close</button></div>
`;
  wrap.querySelector('.ok').addEventListener('click',()=>{
    try{
      if(wrap.querySelector('input').checked) localStorage.setItem(KEY,'off');
      sessionStorage.setItem(KEY,'seen');
    }catch(e){}
    wrap.remove();
  });
  host.append(wrap);
})();
// Keep the community announcement available without covering the page.
(function(){
  const KEY='notice-hc2027-v2';
  try{ if(localStorage.getItem(KEY)==='off' || sessionStorage.getItem(KEY)==='seen') return; }catch(e){}
  if(new URLSearchParams(location.search).has('nonotice')) return;
  const base='';
  const wrap=document.createElement('details');
  wrap.className='hc-notice';
  wrap.innerHTML=`<summary>Community news &middot; HistoCrypt 2027 submissions</summary>
    <h2>Thank you, all of you</h2>
    <p>To everyone who has sent a transcription, a correction, a key, a lead or a review: thank you for being part of this project. Every one of those results carries your work, and you are credited on the <a href="${base}contributors.html">contributors page</a>.</p>
    <div class="hc"><strong>Solved a cipher with AI? Submit it to HistoCrypt 2027.</strong> The International Conference on Historical Cryptology (Stockholm, 22&ndash;23 June 2027) has a separate track for AI-assisted cipher solutions. They go in as structured evidence records through the HistoCrypt cipher solution portal, not as papers through EasyChair, and accepted solutions are credited in a joint overview article. Submissions close 22 January 2027. Please submit only your best one to three solutions, so the organizers are not overloaded. <a href="https://histocrypt.kopaldev.de/" target="_blank" rel="noopener">Open the solution portal</a> &middot; <a href="https://histocrypt.org/cfp/" target="_blank" rel="noopener">read the call</a>.</div>
    <div class="row"><label><input type="checkbox"> Don't show this again</label><button class="ok" type="button">Close</button></div>
`;
  wrap.querySelector('.ok').addEventListener('click',()=>{
    try{
      if(wrap.querySelector('input').checked) localStorage.setItem(KEY,'off');
      sessionStorage.setItem(KEY,'seen');
    }catch(e){}
    wrap.remove();
  });
  document.querySelector('#project').append(wrap);
})();

// Native horizontal scrolling stays available with touch, trackpad or keyboard.
(() => {
  const shelf=document.querySelector('.filmshelf');
  if(!shelf) return;
  const rail=shelf.querySelector('ul');
  const controls=document.createElement('div');
  controls.className='reel-controls';
  const reduced=matchMedia('(prefers-reduced-motion: reduce)');
  function arrow(direction,label){
    const button=document.createElement('button');
    button.type='button';
    button.setAttribute('aria-label',label);
    button.innerHTML='<svg aria-hidden="true" viewBox="0 0 24 24"><path d="M3 12h18m-7-7 7 7-7 7"/></svg>';
    button.addEventListener('click',()=>{
      const step=rail.children[1].offsetLeft-rail.children[0].offsetLeft;
      rail.scrollBy({left:step*Math.max(1,Math.round(rail.clientWidth/step)-1)*direction,
                     behavior:reduced.matches?'instant':'smooth'});
    });
    controls.append(button);
    return button;
  }
  const prev=arrow(-1,'Previous films'), next=arrow(1,'More films');
  shelf.querySelector('.fs-h').after(controls);
  const sync=()=>{
    prev.disabled=rail.scrollLeft<=2;
    next.disabled=rail.scrollWidth-rail.clientWidth-rail.scrollLeft<=2;
    controls.hidden=rail.scrollWidth<=rail.clientWidth;
  };
  rail.addEventListener('scroll',sync,{passive:true});
  new ResizeObserver(sync).observe(rail);
  sync();
})();

// All four starting lists remain in the document without JavaScript.
(() => {
  const grid=document.querySelector('.ws-grid');
  if(!grid) return;
  const panels=Array.from(grid.children);
  if(panels.length<2) return;
  const tabs=document.createElement('div');
  tabs.setAttribute('role','tablist');
  tabs.setAttribute('aria-label','Choose a list of ciphers');
  tabs.className='start-options';
  function activate(index){
    panels.forEach((panel,i)=>{
      panel.hidden=i!==index;
      const tab=tabs.children[i];
      tab.setAttribute('aria-selected',String(i===index));
      tab.tabIndex=i===index?0:-1;
    });
  }
  panels.forEach((panel,i)=>{
    const tab=document.createElement('button');
    tab.type='button';
    tab.id='start-tab-'+i;
    tab.textContent=panel.querySelector('h3').firstChild.textContent.trim();
    panel.id='start-list-'+i;
    tab.setAttribute('role','tab');
    tab.setAttribute('aria-controls',panel.id);
    panel.setAttribute('role','tabpanel');
    panel.setAttribute('aria-labelledby',tab.id);
    tab.onclick=()=>activate(i);
    tab.onkeydown=e=>{
      const n=panels.length;
      const target={ArrowLeft:(i+n-1)%n,ArrowRight:(i+1)%n,Home:0,End:n-1}[e.key];
      if(target===undefined)return;
      e.preventDefault();
      activate(target);
      tabs.children[target].focus();
    };
    tabs.append(tab);
  });
  grid.before(tabs);
  activate(0);
})();

// Contributor pictures are remote. Use initials when the picture is unavailable.
document.querySelectorAll('.homeboard .who img.av').forEach(img=>{
  function initials(){
    const label=img.parentElement?.querySelector('a')?.textContent;
    if(!label)return;
    const fallback=document.createElement('span');
    fallback.className='av ini';
    fallback.setAttribute('aria-hidden','true');
    fallback.textContent=label.trim().split(/\s+/).slice(0,2).map(name=>name[0]).join('').toUpperCase();
    img.replaceWith(fallback);
  }
  if(img.complete && !img.naturalWidth) initials();
  else img.addEventListener('error',initials,{once:true});
});

// A readable three-column view on phones, with the full standings on demand.
(() => {
  const standings=document.querySelector('.homeboard .tw');
  if(!standings) return;
  const expand=document.createElement('button');
  expand.type='button';
  expand.className='table-switch';
  standings.id='standings';
  expand.setAttribute('aria-controls',standings.id);
  function showColumns(full){
    standings.classList.toggle('all-columns',full);
    standings.scrollLeft=0;
    expand.setAttribute('aria-expanded',String(full));
    expand.textContent=full?'Show ranks only':'Show all columns';
  }
  showColumns(false);
  expand.onclick=()=>showColumns(!standings.classList.contains('all-columns'));
  standings.after(expand);
})();
(()=>{
  // "As seen in": one row that drifts slowly to the left and wraps round. It stops under the pointer, while a link in
  // it has the focus, and with the pause button; it can be scrolled by hand. Phones keep the grid, and a visitor who
  // asks for reduced motion gets a still row to scroll.
  const row=document.querySelector('.press-links');
  if(!row||!('IntersectionObserver' in window)||!('ResizeObserver' in window)) return;
  const ok=matchMedia('(min-width:701px) and (prefers-reduced-motion:no-preference)'), SPEED=28;   // px a second
  const own=[...row.children];
  let copies=[], loop=0, pos=0, last=0, raf=0, seen=false, stopped=false;
  const icon=d=>`<svg width="14" height="14" viewBox="0 0 14 14" aria-hidden="true"><path d="${d}" fill="currentColor"/></svg>`;
  const btn=document.createElement('button');
  btn.type='button'; btn.className='press-pause'; btn.hidden=true;
  const label=()=>{ btn.innerHTML=icon(stopped?'M3 1.5v11l9-5.5z':'M3 2h3v10H3zM8 2h3v10H8z');
    btn.setAttribute('aria-label',stopped?'Move the list of outlets':'Pause the moving list of outlets'); };
  btn.onclick=()=>{ stopped=!stopped; label(); };
  label(); row.before(btn);
  const step=t=>{
    const dt=Math.min(t-last,100)/1000; last=t;
    if(stopped||row.matches(':hover')||row.contains(document.activeElement)) pos=row.scrollLeft;
    else { pos+=SPEED*dt; if(pos>=loop) pos-=loop; row.scrollLeft=pos; }
    raf=requestAnimationFrame(step);
  };
  const run=()=>{ cancelAnimationFrame(raf); raf=0;
    if(seen&&copies.length){ last=performance.now(); pos=row.scrollLeft; raf=requestAnimationFrame(step); } };
  const clear=()=>{ copies.forEach(c=>c.remove()); copies=[]; row.classList.remove('drift'); btn.hidden=true; };
  const fit=()=>{
    const gap=parseFloat(getComputedStyle(row).columnGap)||0;
    const width=own.reduce((w,e)=>w+e.getBoundingClientRect().width+gap,0);
    if(!ok.matches||width-gap<=row.clientWidth){ if(copies.length){ clear(); row.scrollLeft=0; } run(); return; }
    loop=width;
    if(!copies.length){
      copies=own.map(e=>{ const c=e.cloneNode(true); c.setAttribute('aria-hidden','true');      // a second set, for the eye
        [c,...c.querySelectorAll('a')].forEach(a=>{ if(a.matches('a')) a.tabIndex=-1; }); return c; });
      row.append(...copies); row.classList.add('drift'); btn.hidden=false;
    }
    run();
  };
  new IntersectionObserver(([e])=>{ seen=e.isIntersecting;
    if(seen) row.querySelectorAll('img').forEach(i=>{ i.loading='eager'; });                    // logos past the edge too
    fit(); },{rootMargin:'200px'}).observe(row);
  const ro=new ResizeObserver(fit); [row,...own].forEach(e=>ro.observe(e));
  ok.addEventListener('change',fit);
})();
