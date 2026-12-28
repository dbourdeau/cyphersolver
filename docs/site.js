// shared behaviour: theme, menu, active link, contents strip, card glow, interlinear tiles, queue filter
import('./exhibit/main.js').catch(error=>console.warn('Exhibition enhancements unavailable',error));
(function(){
  // theme: stored choice wins, otherwise dark (the site's own look, whatever the OS asks for)
  const root=document.documentElement;
  let stored=null; try{ stored=localStorage.getItem('theme'); }catch(e){}
  root.dataset.theme = stored==='light' ? 'light' : 'dark';
  document.querySelectorAll('.nav .theme').forEach(b=>b.addEventListener('click',()=>{
    root.dataset.theme = root.dataset.theme==='dark' ? 'light' : 'dark';
    try{ localStorage.setItem('theme', root.dataset.theme); }catch(e){}
  }));
  // mobile menu
  const nav=document.querySelector('.nav'), tog=document.querySelector('.navtoggle');
  if(tog){ tog.addEventListener('click',()=>{ const open=nav.classList.toggle('open'); tog.setAttribute('aria-expanded',open); }); }
  // write-ups dropdown: close on outside click or Escape
  // dropdowns (Write-ups, Explore): one open at a time; close on outside click or Escape
  const menus=[...document.querySelectorAll('.nav details.menu')];
  menus.forEach(m=>m.addEventListener('toggle',()=>{ if(m.open) menus.forEach(o=>{ if(o!==m) o.open=false; }); }));
  if(menus.length){
    document.addEventListener('click',e=>{ menus.forEach(m=>{ if(m.open && !m.contains(e.target)) m.open=false; }); });
    document.addEventListener('keydown',e=>{ if(e.key==='Escape'){ menus.forEach(m=>m.open=false); nav.classList.remove('open'); if(tog) tog.setAttribute('aria-expanded','false'); } });
  }
  // active section links (index) and active page
  const here=location.pathname.split('/').pop()||'index.html';
  document.querySelectorAll('.nav .links > a').forEach(a=>{ const h=a.getAttribute('href').split('#')[0]; if(h===here && !a.getAttribute('href').includes('#')) a.classList.add('active'); });
  document.querySelectorAll('.nav .panel a[aria-current]').forEach(a=>{ const sum=a.closest('details.menu')?.querySelector('summary'); if(sum) sum.classList.add('active'); });
  // card glow follows the pointer
  document.querySelectorAll('.card').forEach(c=>c.addEventListener('pointermove',e=>{ const r=c.getBoundingClientRect(); c.style.setProperty('--mx',((e.clientX-r.left)/r.width*100)+'%'); }));
  // contents strip: highlight the section in view
  const toc=document.querySelector('.toc');
  if(toc && 'IntersectionObserver' in window){
    const links=[...toc.querySelectorAll('a')]; const map=new Map(links.map(a=>[a.getAttribute('href').slice(1),a]));
    const io=new IntersectionObserver(es=>{ es.forEach(e=>{ if(e.isIntersecting){ links.forEach(l=>l.classList.remove('on')); const l=map.get(e.target.id); if(l) l.classList.add('on'); } }); },{rootMargin:'-20% 0px -70% 0px'});
    map.forEach((a,id)=>{ const h=document.getElementById(id); if(h) io.observe(h); });
  }
})();
// render [{g:'972', p:'the', cls:''}, ...] as interlinear tiles into a container
function renderTiles(el, items){
  el.innerHTML='';
  for(const it of items){
    const t=document.createElement('span'); t.className='tile '+(it.cls||'');
    const p=document.createElement('span'); p.className='p'; p.textContent=it.p;
    const g=document.createElement('span'); g.className='g'; g.textContent=it.g||' ';
    t.appendChild(p); t.appendChild(g); el.appendChild(t);
  }
}
// the Write-ups menu's Latest and By outcome groups live in menu.json, so a new write-up does not rewrite every page
(function(){
  const panel=document.querySelector('.nav .panel.wp'), nav=document.querySelector('.nav'); if(!panel) return;
  let asked=false;
  const fill=()=>{ if(asked) return; asked=true;
    fetch('menu.json').then(r=>r.ok?r.json():Promise.reject()).then(m=>{
      panel.querySelector('.foot').insertAdjacentHTML('beforebegin',m.groups);
      const here=location.href.split('#')[0];
      panel.querySelectorAll('.grp a').forEach(a=>{ if(a.href===here) a.setAttribute('aria-current','page'); });
      const all=panel.querySelector('.foot .all'); if(all) all.textContent=m.all;
    }).catch(()=>{});
  };
  ['pointerover','focusin','touchstart'].forEach(ev=>nav.addEventListener(ev,fill,{once:true,passive:true}));
  if('requestIdleCallback' in window) requestIdleCallback(fill,{timeout:4000}); else setTimeout(fill,2000);
})();
// reading aids: skip link, section menu on long pages, heading links, expand all, cite buttons, long hero summaries on phones
(function(){
  const pageUrl=location.pathname+location.search;
  // a page with <base> (solve, further, 404) would send a bare #anchor to the base address
  if(document.querySelector('base')) document.querySelectorAll('a[href^="#"]').forEach(a=>{ a.href=pageUrl+a.getAttribute('href'); });
  const skip=document.querySelector('.nav .skip'), target=document.getElementById('content');
  if(skip&&target) skip.addEventListener('click',e=>{ e.preventDefault(); target.focus(); });
  const copy=(text,el,done)=>{
    if(!navigator.clipboard) return;
    navigator.clipboard.writeText(text).then(()=>{ const was=el.textContent; el.textContent=done; setTimeout(()=>{ el.textContent=was; },1400); },()=>{});
  };
  document.querySelectorAll('[data-copy]').forEach(b=>b.addEventListener('click',()=>copy(b.dataset.copy,b,'Copied')));
  // each section heading carries a link to itself; a click copies the address
  document.querySelectorAll('main h2[id], main h3[id]').forEach(h=>{
    const a=document.createElement('a'); a.className='hlink'; a.href=pageUrl+'#'+h.id; a.textContent='#';
    a.setAttribute('aria-label','Copy a link to this section'); a.title='Copy a link to this section';
    a.addEventListener('click',e=>{ e.preventDefault(); history.replaceState(null,'',a.href); copy(a.href,a,'copied'); });
    h.appendChild(a);
  });
  // expand all: the collapsed texts of a page, also opened for printing
  const folds=[...document.querySelectorAll('main details')].filter(d=>!d.closest('.cfilters')&&!d.classList.contains('cite'));
  const toggles=[];
  const syncToggles=()=>{ const open=folds.every(d=>d.open); toggles.forEach(b=>{ b.textContent=open?'Collapse all':'Expand all '+folds.length; b.setAttribute('aria-pressed',open?'true':'false'); }); };
  const makeToggle=()=>{ const b=document.createElement('button'); b.type='button'; b.className='expandall'; toggles.push(b);
    b.addEventListener('click',()=>{ const open=!folds.every(d=>d.open); folds.forEach(d=>{ d.open=open; }); syncToggles(); }); return b; };
  if(folds.length>=3){
    const texts=document.getElementById('texts');
    if(texts){ const lead=texts.nextElementSibling&&texts.nextElementSibling.tagName==='P'?texts.nextElementSibling:texts; lead.after(makeToggle()); }
    folds.forEach(d=>d.addEventListener('toggle',syncToggles));
    let reopen=[];
    addEventListener('beforeprint',()=>{ reopen=folds.filter(d=>!d.open); reopen.forEach(d=>{ d.open=true; }); });
    addEventListener('afterprint',()=>{ reopen.forEach(d=>{ d.open=false; }); });
  }
  // sections: a rail beside the text on a wide screen, a button with a list on anything narrower
  const toc=document.querySelector('main .toc');
  const links=toc?[...toc.querySelectorAll('a')]:[];
  if(links.length>=3 && document.documentElement.scrollHeight>innerHeight*3 && 'IntersectionObserver' in window){
    const box=document.createElement('aside'); box.className='secnav'; box.setAttribute('aria-label','Sections');
    const btn=document.createElement('button'); btn.type='button'; btn.className='secbtn'; btn.textContent='Sections'; btn.setAttribute('aria-expanded','false'); btn.setAttribute('aria-controls','seclist');
    const list=document.createElement('nav'); list.className='seclist'; list.id='seclist'; list.setAttribute('aria-label','On this page');
    const head=document.createElement('p'); head.className='sechead'; head.textContent='On this page'; list.appendChild(head);
    const own=new Map();
    links.forEach(l=>{ const a=l.cloneNode(true); a.classList.remove('on'); list.appendChild(a); own.set(l.getAttribute('href').split('#').pop(),a); });
    const cite=document.getElementById('cite');
    if(cite){ const a=document.createElement('a'); a.href=pageUrl+'#cite'; a.textContent='Cite this page'; a.className='seccite'; a.addEventListener('click',()=>{ cite.open=true; }); list.appendChild(a); }
    if(folds.length>=3){ const t=document.createElement('div'); t.className='sectools'; t.appendChild(makeToggle()); list.appendChild(t); }
    box.append(list,btn); document.body.appendChild(box); document.body.classList.add('has-secnav');
    // a page with a table or a figure wider than the text column keeps the rail off it until the window has room for both
    const mainEl=toc.closest('main');
    const railSpace=()=>{
      const wide=mainEl.offsetWidth>980 || document.querySelector('.khero') ||
        [...mainEl.querySelectorAll(':scope > *, :scope > section > *')].some(e=>e.offsetWidth>1040);
      document.body.classList.toggle('has-wide',!!wide);
    };
    railSpace();
    new ResizeObserver(railSpace).observe(document.documentElement);
    // the button gets out of the way while the reader scrolls down, and returns on the way up or at rest
    let lastY=scrollY, rest=0;
    addEventListener('scroll',()=>{ const y=scrollY; if(Math.abs(y-lastY)<8) return; box.classList.toggle('away',y>lastY&&!box.classList.contains('open')); lastY=y;
      clearTimeout(rest); rest=setTimeout(()=>box.classList.remove('away'),1400); },{passive:true});
    const setOpen=on=>{ box.classList.toggle('open',on); btn.setAttribute('aria-expanded',on?'true':'false'); };
    btn.addEventListener('click',e=>{ e.stopPropagation(); setOpen(!box.classList.contains('open')); });
    list.addEventListener('click',e=>{ if(e.target.closest('a')) setOpen(false); });
    document.addEventListener('click',e=>{ if(!box.contains(e.target)) setOpen(false); });
    document.addEventListener('keydown',e=>{ if(e.key==='Escape'&&box.classList.contains('open')){ setOpen(false); btn.focus(); } });
    new IntersectionObserver(es=>{ box.classList.toggle('past',!es[es.length-1].isIntersecting); }).observe(document.querySelector('.hero.op')||toc);      // a write-up's strip is replaced by the chapters bar, so its opening is watched
    // the section in view: the last heading above the upper third of the window, so a jump lands on the right one too
    const heads=[...own.keys()].map(id=>[id,document.getElementById(id)]).filter(x=>x[1]);
    let tick=0, shown=null;
    const spot=()=>{ tick=0; let cur=null;
      for(const [id,h] of heads){ if(h.getBoundingClientRect().top<=innerHeight*.3) cur=id; else if(cur) break; }
      if(cur===shown) return; shown=cur;
      own.forEach((a,id)=>a.classList.toggle('on',id===cur));
      const a=own.get(cur); if(!a) return;
      const r=a.getBoundingClientRect(), R=list.getBoundingClientRect(); if(R.height&&(r.top<R.top||r.bottom>R.bottom)) list.scrollTop+=r.top-R.top-R.height/2; };
    addEventListener('scroll',()=>{ if(!tick) tick=setTimeout(spot,80); },{passive:true}); spot();
  }
  syncToggles();
  // phones: a long hero summary folds to a few lines, so the page itself comes sooner
  if(matchMedia('(max-width:760px)').matches){
    document.querySelectorAll('section.hero:not(.solve) > p.sub').forEach(p=>{
      const line=parseFloat(getComputedStyle(p).lineHeight)||26;
      if(p.offsetHeight<line*6.5) return;
      p.classList.add('folded');
      const b=document.createElement('button'); b.type='button'; b.className='subless'; b.textContent='More'; b.setAttribute('aria-expanded','false');
      b.addEventListener('click',()=>{ const on=p.classList.toggle('folded'); b.textContent=on?'More':'Less'; b.setAttribute('aria-expanded',on?'false':'true'); });
      p.after(b);
    });
  }
})();
// 'show more' blocks on the home page
// .showmore reveals its hidden box; with data-step it reveals the box's <li> a batch at a time, then offers to fold them back
document.querySelectorAll('.showmore').forEach(b=>b.addEventListener('click',()=>{
  const box=b.previousElementSibling, step=+b.dataset.step||0;
  if(!step){ const open=box.hasAttribute('hidden'); if(open) box.removeAttribute('hidden'); else box.setAttribute('hidden',''); b.textContent = open ? 'Show fewer' : b.dataset.label || b.textContent; return; }
  const items=[...box.querySelectorAll('li')], shown=items.filter(li=>!li.hidden).length;
  if(!box.hasAttribute('hidden') && shown>=items.length){ box.setAttribute('hidden',''); items.forEach(li=>li.hidden=false); b.textContent=b.dataset.label; b.scrollIntoView({block:'center'}); return; }
  const first=box.hasAttribute('hidden'); if(first){ items.forEach(li=>li.hidden=true); box.removeAttribute('hidden'); }
  const upto=(first?0:shown)+step; items.forEach((li,i)=>{ if(i<upto) li.hidden=false; });
  const left=items.length-Math.min(upto,items.length);
  b.textContent = left ? `Show ${Math.min(step,left)} more (${left} left)` : 'Show fewer';
}));
document.querySelectorAll('.showmore').forEach(b=>b.dataset.label=b.textContent);
// the nav stickers hang below the bar only at the top of the page; once scrolled they tuck into it (style.css)
(function(){
  const nav=document.querySelector('.nav'); if(!nav) return;
  const f=()=>nav.classList.toggle('scrolled',scrollY>24);
  addEventListener('scroll',f,{passive:true}); f();
})();
// priority-queue filter: show one tier at a time
(function(){
  const btns=document.querySelectorAll('.qf'); if(!btns.length) return;
  const tiers=document.querySelectorAll('h3.tier');
  const cards=document.querySelectorAll('.tg');
  function apply(f, remember){
    cards.forEach(c=>{ c.hidden = !(f==='all' || c.classList.contains(f)); });
    tiers.forEach(t=>{ t.hidden = !(f==='all' || t.dataset.t===f); });
    btns.forEach(b=>b.classList.toggle('on', b.dataset.f===f));
    if(remember){ try{ history.replaceState(null,'',f==='live'?location.pathname:'#q='+f); }catch(e){} }
  }
  btns.forEach(b=>b.addEventListener('click',()=>apply(b.dataset.f, true)));
  const m=/^#q=(\w+)$/.exec(location.hash); apply(m ? m[1] : 'live', false);
  // each queue block shows three lines until clicked
  cards.forEach(c=>{ const p=c.querySelector('.tg-b p'); if(!p) return; const t=document.createElement('div'); t.className='tgmore'; t.textContent='more'; p.after(t);
    const toggle=()=>{ const on=c.classList.toggle('x'); t.textContent=on?'less':'more'; }; p.addEventListener('click',toggle); t.addEventListener('click',toggle); });
})();
// phones: the dropdowns of a .cfilters bar (catalogue, write-ups) fold into one full-screen "Filters" sheet, one section
// each, with a button that shows how many results the choices leave. On wider screens the wrapper is display:contents and
// nothing changes. The pages' own scripts keep reading and writing the chips and details.dd exactly as before.
(function(){
  const bar=document.querySelector('.cfilters'); if(!bar) return;
  const dds=[...bar.querySelectorAll('details.dd')]; if(!dds.length) return;
  const anchor=bar.querySelector('input[type=search]')||dds[0], cnt=bar.querySelector('.count'), reset=bar.querySelector('#reset')||bar.querySelector('#wreset');
  const sheet=document.createElement('div'); sheet.className='fsheet'; sheet.setAttribute('role','dialog'); sheet.setAttribute('aria-modal','true'); sheet.setAttribute('aria-label','Filters');
  sheet.innerHTML='<div class="fs-hd"><b>Filters</b><button type="button" class="fs-clear">Clear all</button><button type="button" class="fs-x" aria-label="Close filters">&times;</button></div>'
    +'<div class="fs-body"></div><div class="fs-ft"><button type="button" class="fs-go">Show results</button></div>';
  const body=sheet.querySelector('.fs-body'), go=sheet.querySelector('.fs-go'), x=sheet.querySelector('.fs-x'), clear=sheet.querySelector('.fs-clear');
  dds[0].before(sheet); dds.forEach(d=>body.appendChild(d));
  const t=document.createElement('button'); t.type='button'; t.id='ftoggle'; t.className='chip'; t.setAttribute('aria-expanded','false'); t.setAttribute('aria-haspopup','dialog');
  anchor.after(t);
  const phone=matchMedia('(max-width:760px)');
  const label=()=>{ const n=sheet.querySelectorAll('.chip[aria-pressed=true]').length;
    t.textContent='Filters'+(n?' ('+n+')':''); t.classList.toggle('on',n>0); clear.hidden=!n;
    const c=cnt?cnt.textContent.replace(/^All /,'').trim():''; go.textContent=c?'Show '+c:'Show results'; };
  const open=on=>{ bar.classList.toggle('fopen',on); t.setAttribute('aria-expanded',on?'true':'false'); document.documentElement.classList.toggle('fs-lock',on);
    if(on){ label(); x.focus(); } else { dds.forEach(d=>{ d.open=false; }); t.focus(); } };
  t.addEventListener('click',()=>open(!bar.classList.contains('fopen')));
  x.addEventListener('click',()=>open(false)); go.addEventListener('click',()=>open(false));
  clear.addEventListener('click',()=>{ if(reset) reset.click(); });
  document.addEventListener('keydown',ev=>{ if(ev.key==='Escape'&&bar.classList.contains('fopen')) open(false); });
  phone.addEventListener('change',()=>{ if(!phone.matches&&bar.classList.contains('fopen')) open(false); });
  const mo=new MutationObserver(label); mo.observe(sheet,{subtree:true,attributes:true,attributeFilter:['aria-pressed']});
  if(cnt) mo.observe(cnt,{childList:true,characterData:true,subtree:true});
  label();
})();
// write-ups index: method / extent / language / century / where dropdowns, text search, state in the hash
// (writeups.html#kind=ct&q=rome). Same toolbar as catalogue.html: each chip counts the entries it would show given
// every other facet and the search, empty chips dim, each dropdown button names what is chosen in it.
(function(){
  const items=[...document.querySelectorAll('ul.wl li')]; if(!items.length||!document.querySelector('.cfilters')) return;   // only where the filter bar is
  const chips=[...document.querySelectorAll('.cfilters .chip[data-facet]')], q=document.getElementById('wq'),
        count=document.getElementById('wcount')||{}, reset=document.getElementById('wreset'),
        dds=[...document.querySelectorAll('.cfilters details.dd')];
  const state={f:{}, q:''};
  const text=li=>li._q??(li._q=((li.dataset.q||'')+' '+li.textContent).toLowerCase());   // data-q: label and place, not shown in the row
  const vals=(li,k)=>(li.dataset[k]||'').split(' ').filter(Boolean);   // lang and by hold several space-separated ids
  dds.forEach(d=>d.addEventListener('toggle',()=>{ if(!d.open) return; dds.forEach(o=>{ if(o!==d) o.open=false; });
    const p=d.querySelector('.pop'); p.style.left=''; p.style.right='';
    if(p.getBoundingClientRect().right>document.documentElement.clientWidth-8){ p.style.left='auto'; p.style.right='0'; } }));
  document.addEventListener('click',ev=>{ if(!ev.target.closest('.cfilters details.dd,.fsheet')) dds.forEach(d=>d.open=false); });
  document.addEventListener('keydown',ev=>{ if(ev.key==='Escape') dds.forEach(d=>{ if(d.open){ d.open=false; d.querySelector('summary').focus(); } }); });
  function parse(){
    state.f={}; state.q='';
    location.hash.slice(1).split('&').forEach(kv=>{ if(!kv) return; const i=kv.indexOf('='); const k=i<0?kv:kv.slice(0,i), v=i<0?'':decodeURIComponent(kv.slice(i+1));
      if(k==='q') state.q=v; else if(k) state.f[k]=v.split(',').filter(Boolean); });
    const c=state.f.century, i=c?c.indexOf('early'):-1;       // links from when everything before 1400 was one choice
    if(i>=0) c.splice(i,1,'bc','first','1000s','1100s','1200s','1300s');
  }
  function match(li,needle,skip){
    if(needle && !text(li).includes(needle)) return false;
    for(const k in state.f){ const vs=state.f[k]; if(k===skip || !vs.length) continue; const d=vals(li,k); if(!vs.some(v=>d.includes(v))) return false; }
    return true;
  }
  function apply(remember){
    if(q && q.value!==state.q) q.value=state.q;
    const needle=state.q.trim().toLowerCase(); let n=0;
    items.forEach(li=>{ const ok=match(li,needle); li.hidden=!ok; if(ok) n++; });
    document.querySelectorAll('.wsec').forEach(s=>{ s.hidden=![...s.querySelectorAll('li')].some(li=>!li.hidden); });
    const c={}; new Set(chips.map(b=>b.dataset.facet)).forEach(k=>items.forEach(li=>{ if(match(li,needle,k)) vals(li,k).forEach(v=>{ c[k+'|'+v]=(c[k+'|'+v]||0)+1; }); }));
    chips.forEach(b=>{ const on=(state.f[b.dataset.facet]||[]).includes(b.dataset.val), x=c[b.dataset.facet+'|'+b.dataset.val]||0;
      b.setAttribute('aria-pressed',on?'true':'false'); b.querySelector('.n').textContent=x; b.classList.toggle('z',!x&&!on); });
    dds.forEach(d=>{ const k=d.dataset.dd, on=(state.f[k]||[]).map(v=>{ const b=d.querySelector(`.chip[data-facet="${k}"][data-val="${CSS.escape(v)}"]`); return b?b.firstChild.textContent:v; });
      d.querySelector('.dv').textContent=on.length?(on.length>2?on.length+' chosen':on.join(', ')):''; d.classList.toggle('act',on.length>0); });
    count.textContent = n===items.length ? 'All '+n+' entries' : n+' of '+items.length+' entries';
    const sets=[...document.querySelectorAll('.coll')];
    sets.forEach(a=>{ if((state.f.set||[]).includes(a.dataset.set)) a.setAttribute('aria-current','true'); else a.removeAttribute('aria-current'); });
    if((state.f.set||[]).length) count.textContent+=' in '+state.f.set.map(v=>(sets.find(a=>a.dataset.set===v)||{dataset:{name:v}}).dataset.name).join(' or ');
    if((state.f.by||[]).length){ let nm={}; try{ nm=JSON.parse(count.dataset.names||'{}'); }catch(e){}
      count.textContent += ', credited to '+state.f.by.map(v=>nm[v]||v).join(' or '); }
    let nf=0; for(const k in state.f) nf+=state.f[k].length;
    if(reset){ reset.hidden=!(nf||needle); reset.textContent=nf?'clear '+nf+' filter'+(nf>1?'s':''):'clear search'; }
    if(remember){ const parts=[]; for(const k in state.f) if(state.f[k].length) parts.push(k+'='+state.f[k].map(encodeURIComponent).join(','));
      if(needle) parts.push('q='+encodeURIComponent(state.q.trim()));
      try{ history.replaceState(null,'', parts.length ? '#'+parts.join('&') : location.pathname+location.search); }catch(e){} }
  }
  chips.forEach(c=>c.addEventListener('click',()=>{ const k=c.dataset.facet, a=state.f[k]=state.f[k]||[], i=a.indexOf(c.dataset.val); if(i<0) a.push(c.dataset.val); else a.splice(i,1); if(!a.length) delete state.f[k]; apply(true); }));
  if(q) q.addEventListener('input',()=>{ state.q=q.value; apply(true); });
  if(reset) reset.addEventListener('click',()=>{ state.f={}; state.q=''; apply(true); });
  window.addEventListener('hashchange',()=>{ if(!location.hash||location.hash.includes('=')){ parse(); apply(false); if(state.f.set) document.querySelector('.cfilters').scrollIntoView({block:'start'}); } });
  parse();
  // arriving with no hash: start on complete + partial, hiding the "text not obtained" rows (a hash, even #kind=ct, overrides)
  if(!location.hash){ state.f.extent=['complete','partial']; apply(true); } else apply(false);
})();
// site search: a palette opened from the nav button, "/" or Ctrl+K. The index (search.json, one entry per page,
// per h2 section and per catalogue entry) is fetched the first time the box opens; matching is accent- and
// case-insensitive, every term must occur, "quoted phrases" are one term, and results link straight to the section.
(function(){
  const box=document.getElementById('search'), input=document.getElementById('sq'), res=document.getElementById('sres'), sn=document.getElementById('sn');
  if(!box||!input||!res) return;
  const btns=document.querySelectorAll('.searchbtn'), closeBtn=box.querySelector('.sclose');
  const ver=(document.currentScript&&document.currentScript.src.split('?')[1])||'';
  let idx=null, loading=null, byU=new Map(), nextShard=0, shardBusy=false, fullAsked=false, shardFail=false, items=[], sel=-1, opener=null, typing=0;
  const SHARDS=16;      // _build_site.py has the same number
  // fold case, accents and curly quotes one UTF-16 unit at a time, so an index into the folded text is an index into the original
  const foldCh=c=>{ const f=c.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g,'').replace(/[‘’]/g,"'"); return f.length===1?f:(f.length?f[0]:''); };
  const fold=s=>s.replace(/[^\x00-\x40\x5b-\x7f]/g,foldCh);     // plain lowercase ASCII is most of it, and stays as it is
  function msg(t){ res.innerHTML=''; const p=document.createElement('p'); p.className='smsg'; p.textContent=t; res.appendChild(p); }
  function load(){
    if(loading) return loading;
    msg('Loading the index…');
    loading=fetch('search-t.json'+(ver?'?'+ver:'')).then(r=>{ if(!r.ok) throw new Error(r.status); return r.json(); }).then(d=>{
      idx=d.map(e=>(e.b='', {e, ft:fold(e.t+(e.h?' '+e.h:'')), fp:fold(e.p+' '+e.y+' '+e.stt), fb:''}));
      idx.forEach(r=>byU.set(r.e.u,r));
      return idx;
    }).catch(()=>{ idx=null; loading=null; msg('The search index could not be loaded.'); });
    return loading;
  }
  // the page and section texts are the big part of the index: fetched shard by shard after the first query, the results
  // drawn again as each arrives (titles, places and years match in the meantime). Closing the box stops the fetching; a
  // reader on a slow or data-saving connection is asked first.
  const slowNet=()=>{ const c=navigator.connection; return !!c&&(c.saveData||/2g/.test(c.effectiveType||'')); };
  const bodiesDone=()=>nextShard>=SHARDS||shardFail;
  async function loadBodies(){
    if(!idx||shardBusy||bodiesDone()||(slowNet()&&!fullAsked)) return;
    shardBusy=true;
    try{
      while(nextShard<SHARDS&&!box.hidden){
        const r=await fetch('search-b/'+String(nextShard).padStart(2,'0')+'.json'+(ver?'?'+ver:''));
        if(!r.ok) throw new Error(r.status);
        const rows=await r.json();
        let t=performance.now();
        for(const [u,b] of rows){
          const x=byU.get(u); if(x){ x.e.b=b; x.fb=fold(b); }
          if(performance.now()-t>12){ await new Promise(ok=>setTimeout(ok)); t=performance.now(); }
        }
        nextShard++;
        if(!box.hidden&&sel<0) render(input.value); else progress();
      }
    }catch(e){ shardFail=true; }
    shardBusy=false;
    if(!box.hidden&&sel<0&&bodiesDone()) render(input.value);
  }
  let nHits='';
  function progress(){ sn.textContent=nHits+(bodiesDone()||!nextShard&&!shardBusy?'':(nHits?' · ':'')+'searching full text '+Math.round(nextShard/SHARDS*100)+'%')+(shardFail?(nHits?' · ':'')+'full text not available':''); }
  function terms(q){
    const out=[], re=/"([^"]+)"|(\S+)/g; let m;
    while((m=re.exec(q))){ const t=fold(m[1]||m[2]).trim(); if(t) out.push(t); }
    return out;
  }
  function count(h,t){ let n=0,i=0; while((i=h.indexOf(t,i))>=0){ n++; i+=t.length; if(n>=20) break; } return n; }
  function wordStart(h,t){ const i=h.indexOf(t); return i===0 || (i>0 && /[^a-z0-9]/.test(h[i-1])); }
  function score(r,ts,whole){
    let s=0;
    for(const t of ts){
      const inT=r.ft.indexOf(t)>=0, inP=r.fp.indexOf(t)>=0, nB=count(r.fb,t);
      if(!inT&&!inP&&!nB) return 0;
      if(inT){ s+=30; if(wordStart(r.ft,t)) s+=10; if(!r.e.h) s+=15; }
      if(inP){ s+=20; if(!r.e.h) s+=10; }
      if(nB){ s+=5+Math.min(nB,10); if(wordStart(r.fb,t)) s+=3; }
    }
    if(ts.length>1 && whole && (r.ft.indexOf(whole)>=0 || r.fb.indexOf(whole)>=0)) s+=25;
    return s;
  }
  // mark every term occurrence in text (ftext is its folded twin), longest terms first, without overlaps
  function hilite(frag,text,ftext,ts){
    const marks=[];
    for(const t of [...ts].sort((a,b)=>b.length-a.length)){
      let i=0; while((i=ftext.indexOf(t,i))>=0){ const j=i+t.length; if(!marks.some(m=>i<m[1]&&j>m[0])) marks.push([i,j]); i=j; }
    }
    marks.sort((a,b)=>a[0]-b[0]);
    let at=0;
    for(const [i,j] of marks){ if(i>at) frag.appendChild(document.createTextNode(text.slice(at,i))); const m=document.createElement('mark'); m.textContent=text.slice(i,j); frag.appendChild(m); at=j; }
    if(at<text.length) frag.appendChild(document.createTextNode(text.slice(at)));
  }
  function snippet(r,ts){
    const b=r.e.b, fb=r.fb; if(!b) return null;
    let pos=-1; for(const t of ts){ const i=fb.indexOf(t); if(i>=0 && (pos<0||i<pos)) pos=i; }
    let start=0;
    if(pos>60){ start=pos-60; const sp=b.lastIndexOf(' ',start); if(sp>=0 && start-sp<30) start=sp+1; }
    let end=Math.min(b.length,start+180); if(end<b.length){ const sp=b.indexOf(' ',end); if(sp>0 && sp<end+24) end=sp; }
    const frag=document.createDocumentFragment();
    if(start>0) frag.appendChild(document.createTextNode('…'));
    hilite(frag,b.slice(start,end),fb.slice(start,end),ts);
    if(end<b.length) frag.appendChild(document.createTextNode('…'));
    return frag;
  }
  function render(q){
    if(!idx) return;
    const ts=terms(q); res.innerHTML=''; items=[]; sel=-1; input.removeAttribute('aria-activedescendant');
    nHits='';
    if(!ts.length&&!box.acceptEntry){ sn.textContent=''; msg(idx.length+' pages, sections and catalogue entries. Try a name, a place, a shelfmark, a year or a word of the cipher.'); return; }
    const whole=fold(q.replace(/"/g,'')).trim();
    const hits=[]; for(const r of idx){
      if(box.acceptEntry && !box.acceptEntry(r.e)) continue;
      const s=ts.length?score(r,ts,whole):Number(!r.e.h); if(s) hits.push([s,r]);
    }
    hits.sort((a,b)=>b[0]-a[0]);
    const per={}, out=[];
    for(const [s,r] of hits){ const k=r.e.u.split('#')[0]; per[k]=(per[k]||0)+1; if(per[k]>3) continue; out.push(r); if(out.length>=40) break; }
    nHits=hits.length?hits.length+(hits.length===1?' match':' matches'):''; progress();
    if(!out.length&&(!ts.length||bodiesDone())){ msg('No matching results. Try fewer filters or a different search.'); return; }
    if(!out.length&&!slowNet()){ msg('Nothing in the titles; still searching the full text…'); return; }
    if(slowNet()&&!fullAsked&&!bodiesDone()){ const b=document.createElement('button'); b.type='button'; b.className='sfull'; b.textContent='Also search the full text (about 8 MB)';
      b.addEventListener('click',()=>{ fullAsked=true; b.remove(); loadBodies(); }); if(!out.length) msg('Nothing in the titles.'); res.appendChild(b); }
    out.forEach((r,n)=>{
      const e=r.e, a=document.createElement('a'); a.className='sr'; a.href=e.u; a.id='sr-'+n; a.setAttribute('role','option');
      const t=document.createElement('span'); t.className='srt'; hilite(t,e.t,fold(e.t),ts);
      if(e.h){ const h=document.createElement('span'); h.className='sec'; hilite(h,e.h,fold(e.h),ts); t.appendChild(h); }
      a.appendChild(t);
      const m=document.createElement('span'); m.className='srm';
      const lab=document.createElement('span'); lab.textContent=e.p+(e.y?' · '+e.y:''); m.appendChild(lab);
      if(e.stt){ const st=document.createElement('span'); st.className='st '+(e.st||''); st.textContent=e.stt; m.appendChild(st); }
      a.appendChild(m);
      const sp=snippet(r,ts); if(sp){ const p=document.createElement('p'); p.className='srs'; p.appendChild(sp); a.appendChild(p); }
      a.addEventListener('click',()=>close());      // then the browser follows the link
      box.decorateResult?.(a,e);
      res.appendChild(a); items.push(a);
    });
  }
  function open(){
    if(!box.hidden){ input.focus(); return; }
    opener=document.activeElement; box.hidden=false; document.documentElement.classList.add('sopen');
    input.focus(); input.select();
    load().then(()=>{ if(idx){ if(input.value.trim().length>1) loadBodies(); render(input.value); } });
  }
  function close(){
    if(box.hidden) return;
    box.hidden=true; document.documentElement.classList.remove('sopen');
    if(opener&&opener.focus&&opener!==document.body) opener.focus();
  }
  function move(d){
    if(!items.length) return;
    if(sel>=0) items[sel].classList.remove('on');
    sel=(sel+d+items.length)%items.length;
    items[sel].classList.add('on'); items[sel].scrollIntoView({block:'nearest'}); input.setAttribute('aria-activedescendant',items[sel].id);
  }
  box.refreshResults=()=>render(input.value);
  btns.forEach(b=>b.addEventListener('click',open));
  closeBtn.addEventListener('click',close);
  box.addEventListener('click',e=>{ if(e.target===box) close(); });
  input.addEventListener('input',()=>{ clearTimeout(typing); typing=setTimeout(()=>{ if(input.value.trim().length>1) loadBodies(); render(input.value); },nextShard?110:30); });
  input.addEventListener('keydown',e=>{
    if(e.key==='ArrowDown'){ e.preventDefault(); move(1); }
    else if(e.key==='ArrowUp'){ e.preventDefault(); move(-1); }
    else if(e.key==='Enter'){ const a=items[sel>=0?sel:0]; if(a){ e.preventDefault(); a.click(); } }
  });
  document.addEventListener('keydown',e=>{
    if(e.key==='Escape'){ close(); return; }
    const t=e.target, typing=t&&(t.tagName==='INPUT'||t.tagName==='TEXTAREA'||t.tagName==='SELECT'||t.isContentEditable);
    if((e.key==='/' && !typing && !e.ctrlKey && !e.metaKey && !e.altKey) || ((e.key==='k'||e.key==='K') && (e.ctrlKey||e.metaKey))){ e.preventDefault(); open(); }
  });
  // ?q=word on any page but the catalogue (which has its own filter box) opens the search with that query
  const qm=/[?&]q=([^&#]+)/.exec(location.search);
  if(qm && !document.getElementById('q')){ input.value=decodeURIComponent(qm[1].replace(/\+/g,' ')); open(); }
})();
// ledger timeline: nearest-dot tooltip (hover, focus, tap to pin), arrow keys, and the method key as a filter
// A phone shows the century summary first and can open the scrollable timeline.
(function(){
  const wrap=document.querySelector('.tlwrap[data-src]'); if(!wrap) return;
  const box=wrap.querySelector('.tlbox'), key=document.querySelector('.sb-key'), mini=document.querySelector('.tl-mini');
  const wide=matchMedia('(min-width:761px)');
  const toggle=document.querySelector('.tl-expand');
  let chart=null, on=[];
  const boot=()=>{ if((!wide.matches && !wrap.classList.contains('full-timeline')) || wrap.dataset.on) return; wrap.dataset.on='1';
    fetch(wrap.dataset.src).then(r=>r.ok?r.text():Promise.reject()).then(t=>{
      box.innerHTML=t; box.style.aspectRatio=''; chart=init(box.querySelector('svg.tl')); if(on.length) chart(on); })
    .catch(()=>{ wrap.hidden=true; if(mini) mini.style.display='flex'; }); };
  boot(); wide.addEventListener('change',boot);
  if(toggle) toggle.addEventListener('click',()=>{
    const open=wrap.classList.toggle('full-timeline');
    toggle.setAttribute('aria-expanded', String(open));
    toggle.textContent=open?'Hide clickable timeline':'Show clickable timeline';
    if(open) boot();
  });

  // the key: a method toggles itself, a family heading all of its methods; nothing chosen shows everything
  if(key){
    const alls=document.querySelectorAll('.sb-all'), lgs=[...key.querySelectorAll('.lg')], heads=[...key.querySelectorAll('.kh')], cats=h=>h.dataset.cats.split(' ');
    const set=next=>{
      on=next.length===lgs.length?[]:next;
      lgs.forEach(b=>b.setAttribute('aria-pressed',String(on.includes(b.dataset.cat))));
      heads.forEach(h=>h.setAttribute('aria-pressed',String(cats(h).every(c=>on.includes(c)))));
      key.classList.toggle('filtering',on.length>0); alls.forEach(b=>{ b.hidden=!on.length; });
      if(mini) mini.querySelectorAll('a').forEach(a=>{
        let n=0; a.querySelectorAll('.col i').forEach(i=>{ const keep=!on.length||on.includes(i.dataset.cat); i.hidden=!keep; if(keep) n+=+i.dataset.n; });
        a.querySelector('.n').textContent=n; a.querySelector('.col').style.setProperty('--h',100*n/mini.dataset.top);
      });
      if(chart) chart(on);
    };
    key.addEventListener('click',e=>{
      const b=e.target.closest('button'); if(!b) return;
      const mine=b.dataset.cat?[b.dataset.cat]:cats(b), off=b.getAttribute('aria-pressed')==='true';
      set(off? on.filter(c=>!mine.includes(c)) : [...new Set([...on,...mine])]);
    });
    alls.forEach(b=>b.addEventListener('click',()=>{ set([]); key.querySelector('button').focus({preventScroll:true}); }));
    document.addEventListener('keydown',e=>{ if(e.key==='Escape' && on.length && key.contains(document.activeElement)) set([]); });
  }

  function init(svg){
  const tip=wrap.querySelector('.tltip'), cur=svg.querySelector('.cursor'), curYr=cur.querySelector('.cur-yr');
  // every dot with its place; a bin's places are its stack from the axis outward, and a filter refills them in order
  const bins=[...svg.querySelectorAll('.bin')].map(g=>{
    const dots=[...g.children].map(p=>{ const c=p.firstElementChild; return {p, x:+c.getAttribute('cx'), y:+c.getAttribute('cy')}; });
    return {g, name:g.dataset.bin, lane:g.classList[1].slice(2), dots, slots:dots.map(d=>[d.x,d.y]), shown:dots};
  });
  const of=new Map(); bins.forEach(b=>b.dots.forEach(d=>{ d.b=b; of.set(d.p,d); }));
  const laneName={key:'with key recovered',ext:'with an existing key or decipherment',no:'not solved or other'};
  const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
  if(!reduce && 'IntersectionObserver' in window){
    svg.classList.add('pre');
    const io=new IntersectionObserver(es=>{ if(es.some(e=>e.isIntersecting)){ svg.classList.remove('pre'); svg.classList.add('armed'); io.disconnect(); } },{threshold:.2});
    io.observe(svg);
  }
  const esc=s=>String(s||'').replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
  const clip=(s,n)=>s.length>n? s.slice(0,s.lastIndexOf(' ',n)).replace(/[;,.:]$/,'')+'…' : s;
  const READ={complete:'complete',partial:'partial',none:'text not read'};
  let pinned=null, hot=null, TL=null, asked=false, touch=false;
  const load=()=>{ if(asked) return; asked=true; fetch('timeline.json').then(r=>r.json()).then(t=>{ TL=t; if(hot) show(hot); }).catch(()=>{}); };
  ['pointerover','focusin','touchstart'].forEach(n=>svg.addEventListener(n,load,{once:true,passive:true}));
  const binText=b=>`${b.name}: ${b.shown.length} ${laneName[b.lane]}`;
  function show(d){
    load();
    const p=d.p, t=TL&&TL[p.dataset.i];
    if(hot && hot!==d) hot.p.classList.remove('hot'); hot=d; p.classList.add('hot'); svg.classList.toggle('link',p.hasAttribute('href'));
    const at=d.at||[d.x,d.y];
    cur.setAttribute('transform',`translate(${at[0]},0)`); cur.classList.add('on');
    curYr.textContent=t?t.year:/^\d+s$/.test(d.b.name)?d.b.name:'';
    if(!t) return;
    p.setAttribute('aria-label',`${t.name} (${t.date}): ${t.label}${READ[t.read]?', '+READ[t.read]:''}`);
    tip.style.setProperty('--c',getComputedStyle(p.firstElementChild).fill);
    const link=p.hasAttribute('href');
    tip.innerHTML=`<div class="tt-in"><span class="tt-pill"><i></i>${esc(t.label)}${READ[t.read]?` · ${READ[t.read]}`:''}</span>`+
      `<div class="tt-name">${esc(clip(t.name,110))}</div><div class="tt-date">${esc(t.date)}${t.when?` · ${esc(t.whenhead.toLowerCase())} ${esc(t.when)}`:''}</div>`+
      (t.note?`<p class="tt-note"><b>${esc(t.notehead)}</b>${esc(clip(t.note,190))}</p>`:'')+
      `<div class="tt-go"><span>${link?(touch?'Tap again for the write-up →':'Read the write-up →'):'Notes only, no page yet'}</span><span>${esc(binText(d.b))}</span></div></div>`;
    tip.hidden=false;
    // above the dot, or below it for the lane that hangs down, inside the wrapper; the other way when there is no room
    const wr=wrap.getBoundingClientRect(), pr=p.firstElementChild.getBoundingClientRect(), nav=document.querySelector('.nav');
    const cx=pr.left+pr.width/2-wr.left, tw=tip.offsetWidth, th=tip.offsetHeight, lim=(nav?nav.getBoundingClientRect().bottom:0)+6;
    const x=Math.max(4,Math.min(wr.width-tw-4,cx-tw/2)), down=pr.bottom+th+20<innerHeight, below=pr.top-th-14<lim||(d.b.lane==='ext'&&down);
    tip.classList.toggle('below',below);
    tip.style.setProperty('--tx',x+'px'); tip.style.setProperty('--ty',(below?pr.bottom-wr.top+14:pr.top-wr.top-th-14)+'px');
    tip.style.setProperty('--ox',(cx-x)+'px');
    requestAnimationFrame(()=>{ if(hot===d) tip.classList.add('show'); });
  }
  function hide(){
    if(pinned) return;
    tip.classList.remove('show'); if(hot) hot.p.classList.remove('hot'); hot=null; cur.classList.remove('on'); svg.classList.remove('link');
  }
  // the dot closest to the pointer, within reach, so nobody has to land on a six-pixel mark
  function nearest(e){
    const m=svg.getScreenCTM(); if(!m) return null;
    const x=(e.clientX-m.e)/m.a, y=(e.clientY-m.f)/m.d, reach=Math.max(13,(touch?22:12)/m.a);
    let best=null, bd=reach*reach;
    for(const b of bins){ const s=b.slots[0]; if(Math.abs(s[0]-x)>130) continue;
      for(const d of b.shown){ const at=d.at||[d.x,d.y], q=(at[0]-x)**2+(at[1]-y)**2; if(q<bd){ bd=q; best=d; } } }
    return best;
  }
  svg.addEventListener('pointerdown',e=>{ touch=e.pointerType==='touch'; });
  svg.addEventListener('pointermove',e=>{ if(e.pointerType==='touch'||pinned) return; touch=false; const d=nearest(e); if(d){ if(d!==hot) show(d); } else hide(); });
  svg.addEventListener('pointerleave',e=>{ if(e.pointerType!=='touch') hide(); });
  svg.addEventListener('click',e=>{
    if(e.detail===0 || e.target.closest('a.cap')) return;                         // Enter on a focused dot: the link itself
    const d=nearest(e);
    if(touch && pinned!==d){ e.preventDefault(); pinned=null; if(d){ show(d); pinned=d; } else hide(); return; }
    if(!d || e.target.closest('a.pt')===d.p) return; // on the dot: the browser follows the link
    e.preventDefault();
    const h=d.p.getAttribute('href'); if(!h) return;
    if(e.ctrlKey||e.metaKey||e.shiftKey) window.open(h,'_blank','noopener'); else location.href=h;
  });
  document.addEventListener('click',e=>{ if(pinned && !svg.contains(e.target) && !tip.contains(e.target)){ pinned=null; hide(); } });
  document.addEventListener('keydown',e=>{ if(e.key==='Escape' && hot){ pinned=null; hide(); } });
  window.addEventListener('resize',()=>{ pinned=null; hide(); });
  box.addEventListener('scroll',()=>{ pinned=null; hide(); },{passive:true});

  // keyboard: the chart is one tab stop; left and right change decade, up and down walk the stack, across lanes at its ends
  let stop=null;
  const setStop=d=>{ if(stop) stop.p.setAttribute('tabindex','-1'); stop=d; if(d) d.p.setAttribute('tabindex','0'); };
  const first=()=>{ const b=bins.find(b=>b.shown.length); setStop(b?b.shown[0]:null); };
  first();
  svg.addEventListener('focusin',e=>{ const d=of.get(e.target.closest('.pt')); if(d && !pinned){ setStop(d); if(e.target.matches(':focus-visible')) show(d); } });
  svg.addEventListener('focusout',hide);
  svg.addEventListener('keydown',e=>{
    const d=of.get(document.activeElement); if(!d) return;
    const step={ArrowLeft:-1,ArrowRight:1}[e.key], i=d.b.shown.indexOf(d); let go=null;
    if(step){ const lane=bins.filter(b=>b.lane===d.b.lane && b.shown.length), b=lane[lane.indexOf(d.b)+step]; if(b) go=b.shown[Math.min(i,b.shown.length-1)]; }
    else if(e.key==='ArrowUp'||e.key==='ArrowDown'){
      const out=(e.key==='ArrowUp')!==(d.b.lane==='ext'); go=d.b.shown[i+(out?1:-1)];
      if(!go){ const same=['key','ext','no'].map(l=>bins.find(b=>b.lane===l&&b.name===d.b.name&&b.shown.length)).filter(Boolean), b=same[same.indexOf(d.b)+(e.key==='ArrowUp'?-1:1)];
        if(b) go=b.shown[(b.lane==='ext')===(e.key==='ArrowDown')?0:b.shown.length-1]; } }
    else return;
    e.preventDefault(); if(go) go.p.focus();
  });

  // filter: the kept dots close up toward the axis, the rest fade
  return on=>{
    pinned=null; hide();
    bins.forEach(b=>{
      b.shown=b.dots.filter(d=>{ const keep=!on.length||on.includes(d.p.classList[1].slice(2)); d.p.classList.toggle('off',!keep); return keep; });
      b.shown.forEach((d,i)=>{ const s=b.slots[i]; d.at=s; d.p.style.transform=s[0]===d.x&&s[1]===d.y?'':`translate(${(s[0]-d.x).toFixed(1)}px,${(s[1]-d.y).toFixed(1)}px)`; });
    });
    svg.classList.toggle('filtered',on.length>0); first();
  };
  }
})();

// Cursor trail: faint cipher letters drift up and fade behind the pointer.
(function(){
  if(matchMedia('(prefers-reduced-motion: reduce)').matches || !matchMedia('(pointer: fine)').matches) return;
  const glyphs='ABCDEFGHIKLMNOPQRSTVXZ0123456789+·∆⊕☉♃♀Ꝑꝯ§';
  let last=0, lx=0, ly=0;
  addEventListener('pointermove', e=>{
    const now=performance.now(), dx=e.clientX-lx, dy=e.clientY-ly;
    if(now-last<45 || dx*dx+dy*dy<400) return;
    last=now; lx=e.clientX; ly=e.clientY;
    const s=document.createElement('span');
    s.className='cipher-trail'; s.setAttribute('aria-hidden','true');
    s.textContent=glyphs[Math.random()*glyphs.length|0];
    s.style.left=(e.clientX+(Math.random()*24-12))+'px';
    s.style.top=(e.clientY+(Math.random()*24-12))+'px';
    s.style.setProperty('--rot',(Math.random()*40-20)+'deg');
    document.body.appendChild(s);
    s.addEventListener('animationend',()=>s.remove());
  },{passive:true});
})();

// long lists: the first screenfuls, then "show more". A list of several hundred rows is not a page anyone scrolls, so
// each of these shows its first N entries and a button. The rest are only folded: a filter still counts and matches
// them (it sets [hidden], this sets .pg-cut), a link to a folded row opens the list as far as that row, and Ctrl+F
// opens everything so the browser's own search still finds every line.
(()=>{
  const SPEC=[['ul.findings',40],['section.wsec > ul.list',50],['table.ctable:not(.ledger) > tbody',15],['.ccards',10],['ul.cqueue',20],['ul.rqs',15],['#cat tbody',40]];
  const pagers=[];
  SPEC.forEach(([sel,step])=>document.querySelectorAll('main '+sel).forEach(box=>{
    if(box.closest('.hero')||box.children.length<=step*1.5) return;
    let limit=step;
    const bar=document.createElement('p'); bar.className='pager';
    const more=document.createElement('button'), all=document.createElement('button'), note=document.createElement('span');
    more.type=all.type='button'; more.className='pg-more'; all.className='pg-all'; bar.append(more,all,note);
    (box.closest('.tw')||box.closest('table')||box).after(bar);
    const live=()=>[...box.children].filter(k=>!k.hidden);
    const apply=()=>{ const ks=live(); ks.forEach((k,i)=>k.classList.toggle('pg-cut',i>=limit));
      const left=ks.length-limit; bar.hidden=left<=0&&limit<=step;
      more.hidden=all.hidden=left<=0; more.textContent='Show '+Math.min(step,Math.max(left,0))+' more'; all.textContent='Show all '+ks.length;
      note.textContent=left>0?Math.min(limit,ks.length)+' of '+ks.length+' shown':ks.length+' shown'; };
    const p={box,apply,open:n=>{ limit=Math.max(limit,n); apply(); }};
    more.addEventListener('click',()=>{ const at=live()[limit]; limit+=step; apply(); if(at&&at.focus){ at.tabIndex=-1; at.focus({preventScroll:true}); } });
    all.addEventListener('click',()=>p.open(1e9));
    // a filter that hides or shows rows starts the list again from the top
    let t=0; new MutationObserver(()=>{ clearTimeout(t); t=setTimeout(()=>{ limit=step; apply(); },30); }).observe(box,{attributes:true,attributeFilter:['hidden'],subtree:true,childList:true});
    apply(); pagers.push(p);
  }));
  if(!pagers.length) return;
  const reveal=()=>{ let el=null; try{ el=location.hash.length>1&&document.getElementById(decodeURIComponent(location.hash.slice(1))); }catch(e){}
    if(!el) return; let moved=false;
    pagers.forEach(p=>{ if(!p.box.contains(el)) return; const row=[...p.box.children].find(k=>k.contains(el)); const i=[...p.box.children].filter(k=>!k.hidden).indexOf(row);
      if(row&&row.classList.contains('pg-cut')){ p.open(i+1); moved=true; } });
    if(moved) el.scrollIntoView(); };
  addEventListener('hashchange',reveal); reveal();
  addEventListener('keydown',e=>{ if((e.ctrlKey||e.metaKey)&&e.key.toLowerCase()==='f') pagers.forEach(p=>p.open(1e9)); });
  addEventListener('beforeprint',()=>pagers.forEach(p=>p.open(1e9)));
})();

// the crypto-calypse card: the archivist bear asks whoever takes a cipher to send one back. It comes up in the corner of the
// pages where ciphers are picked, takes no focus and covers no page; closed, it stays away two weeks, or for good if asked.
// ?bear shows it at once, whatever was closed before.
(function(){
  const KEY='crypto-bear', q=new URLSearchParams(location.search), now=q.has('bear');
  if(!now){
    if(q.has('nonotice') || !/^\/(?:(?:index|catalogue|top25|solve\/\d+)(?:\.html)?)?$/.test(location.pathname)) return;
    try{ const v=localStorage.getItem(KEY); if(v==='off' || Date.now()-Number(v)<14*864e5) return; }catch(e){ return; }   // no storage: it could not be sent away
  }
  const show=()=>{
    // not over an open film, search, menu or filter sheet: it waits its turn
    if(!now && (document.hidden || document.querySelector('dialog[open],.nav details[open],.fopen') || /^(INPUT|SELECT|TEXTAREA)$/.test(document.activeElement.tagName))){ setTimeout(show,5000); return; }
    const card=document.createElement('aside'); card.className='bearcard'; card.setAttribute('aria-labelledby','bear-h');
    card.innerHTML=`<img src="crypto-bear.svg" width="400" height="500" alt="An archivist bear in a green eyeshade holds up a ciphered letter and points at you; behind it an archive burns.">
      <div class="bear-t"><h2 id="bear-h"><span>Only you</span> can prevent the crypto&#8209;calypse</h2>
      <p>Every cipher solved leaves the unsolved catalogue. When the last one goes, that is the crypto&#8209;calypse.</p>
      <p><b>Give as much as you take.</b> For each cipher you solve, help put a new one in: sweep an archive for ciphers nobody has read, or vet a lead that is waiting.</p>
      <p class="bear-go"><a class="btn" href="contribute.html#sweep">Sweep an archive</a> <a href="contribute.html#vet">Vet a lead</a></p>
      <label><input type="checkbox"> Don&rsquo;t show this again</label></div>
      <button class="bear-x" type="button" aria-label="Close">&times;</button>`;
    const keep=()=>{ try{ localStorage.setItem(KEY, card.querySelector('input').checked?'off':String(Date.now())); }catch(e){} };
    const close=()=>{ keep(); card.remove(); };
    card.querySelector('.bear-x').addEventListener('click',close);
    card.querySelectorAll('a').forEach(a=>a.addEventListener('click',keep));
    card.addEventListener('keydown',e=>{ if(e.key==='Escape') close(); });
    document.body.append(card);
  };
  if(now) show(); else setTimeout(show,8000);
})();

// visitor counts: GoatCounter (cookieless; dashboard at https://cyphersolver.goatcounter.com), on the live site only
(function(){
  if(!/(^|\.)cyphersolver\.com$/.test(location.hostname)) return;
  const s=document.createElement('script');
  s.async=true; s.src='https://gc.zgo.at/count.js';
  s.dataset.goatcounter='https://cyphersolver.goatcounter.com/count';
  document.head.appendChild(s);
})();
