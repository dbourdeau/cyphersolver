// The home page's live header: the wordmark deciphers itself; the random button opens any write-up.
(async()=>{
  const still=matchMedia('(prefers-reduced-motion: reduce)').matches;
  const esc=s=>String(s??'').replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
  const wait=ms=>new Promise(r=>setTimeout(r,ms));

  // random cipher
  const rb=document.querySelector('.randbtn');
  if(rb) rb.addEventListener('click',async()=>{ try{ const ps=await (await fetch('pages.json')).json();
    location.href=ps[Math.floor(Math.random()*ps.length)].slug+'.html'; }catch(e){ location.href='writeups.html'; } });

  // the wordmark: every letter deciphers out of a run of glyphs, left to right, once. It then stays still: the name
  // has to be readable, and the decipher panel beside it is the one thing in the hero that keeps moving
  const wm=document.querySelector('.wordmark .wm');
  if(wm && !still){
    const Ls=[...wm.querySelectorAll('.l')], WG='0123456789§¶†‡∴⊕ABDFGKMNQTXZ';
    const g=()=>WG[Math.random()*WG.length|0];
    const flip=(l,ms)=>new Promise(res=>{ l.classList.add('enc'); const t0=performance.now(); let last=0;
      const f=now=>{ if(now-last>55){ l.dataset.g=g(); last=now; }
        if(now-t0<ms) return requestAnimationFrame(f);
        l.classList.remove('enc'); l.classList.add('flash'); requestAnimationFrame(()=>requestAnimationFrame(()=>l.classList.remove('flash'))); res(); };
      requestAnimationFrame(f); });
    Ls.forEach(l=>{ l.dataset.g=g(); l.classList.add('enc'); });
    Ls.forEach((l,i)=>setTimeout(()=>flip(l,380+Math.random()*260),300+i*90));
  }

  // the hero video: herovid.js. It waits in a dialog; the film button opens it and plays it from the start with sound,
  // closing it stops it. Without JavaScript, or without <dialog>, the button is a plain link to the file.
  // the poster shelf (_films_page.py): a card opens the dialog with its data-film id; a card with no dialog stays a link
  const fds=[...document.querySelectorAll('.filmdlg')];
  document.querySelectorAll('.filmbtn,.filmcard[data-film]').forEach((fb,i)=>{
    const fd=fb.dataset.film?document.querySelector(`.filmdlg[data-film="${fb.dataset.film}"]`):fds[i]; if(!fd || !fd.showModal) return;
    const fv=fd.querySelector('video');
    fb.addEventListener('click',e=>{ e.preventDefault(); fd.showModal(); const b=fd.querySelector('.hv-sound'); if(b) b.click(); });
    fd.addEventListener('close',()=>{ if(fv) fv.pause(); });
    fd.addEventListener('click',e=>{ if(e.target===fd || e.target.closest('.film-x')) fd.close(); });
  });

  // On a phone the four reference sections (results, browse, the catalogue queue, contributors) fold to a row each:
  // style.css hides their bodies under html.js until .open. The row is the heading, with a hint of what is inside and
  // a button over it; a link to anything inside a folded section opens it first.
  const setOpen=(s,on)=>{ s.classList.toggle('open',on); const b=s.querySelector('.fold-btn');
    b.setAttribute('aria-expanded',String(on)); b.setAttribute('aria-label',(on?'Hide: ':'Show: ')+b.dataset.name); };
  [['#scoreboard',s=>{ const b=s.querySelector('.sb-big b'); return b?b.textContent+' keys recovered':''; }],
   ['.browse',s=>{ const m=/([\d,]+) write-ups/.exec(s.textContent); return m?m[1]+' write-ups':''; }],
   ['.catq',s=>{ const m=/^\s*([\d,]+)/.exec((s.querySelector('p')||{}).textContent||''); return m?m[1]+' open':''; }],
   ['#contributors',()=>'who did what']].forEach(([q,hint])=>{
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
// announcement popup (home page only): thanks to contributors, the count nearing 1,000, the HistoCrypt 2027 AI-solutions track.
// "Don't show this again" stores the dismissal; closing without it hides the popup for the rest of the visit only.
(function(){
  const KEY='notice-hc2027-v2';
  try{ if(localStorage.getItem(KEY)==='off' || sessionStorage.getItem(KEY)==='seen') return; }catch(e){}
  if(new URLSearchParams(location.search).has('nonotice')) return;
    const base='';
  const css=`
  .hc-notice{position:fixed;inset:0;z-index:1000;display:flex;align-items:center;justify-content:center;padding:20px;background:rgba(0,0,0,.55);backdrop-filter:blur(3px);animation:hcfade .25s ease}
  .hc-notice .box{position:relative;max-width:520px;width:100%;max-height:calc(100vh - 40px);overflow:auto;background:var(--bg2);color:var(--ink);border:1px solid var(--rule);border-top:3px solid var(--gold);border-radius:var(--radius);box-shadow:var(--shadow);padding:28px 28px 22px;font-family:var(--serif);font-size:var(--fs-md);line-height:1.55}
  .hc-notice h2{font-family:var(--display);color:var(--head);font-size:var(--fs-2xl);margin:0 0 12px;line-height:1.2}
  .hc-notice p{margin:0 0 12px}
  .hc-notice .count{display:flex;align-items:baseline;gap:10px;margin:4px 0 14px;font-family:var(--ui)}
  .hc-notice .count b{font-size:var(--fs-5xl);color:var(--gold);font-variant-numeric:tabular-nums;line-height:1}
  .hc-notice .count span{color:var(--muted);font-size:var(--fs-sm)}
  .hc-notice .bar{height:6px;border-radius:3px;background:var(--panel2);overflow:hidden;margin:-6px 0 16px}
  .hc-notice .bar i{display:block;height:100%;background:linear-gradient(90deg,var(--gold),var(--gold2))}
  .hc-notice .hc{background:var(--panel);border:1px solid var(--rule);border-radius:10px;padding:12px 14px;margin:6px 0 16px}
  .hc-notice .hc strong{color:var(--head)}
  .hc-notice a{color:var(--gold2)}
  .hc-notice .row{display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap;font-family:var(--ui);font-size:var(--fs-ui)}
  .hc-notice label{display:flex;align-items:center;gap:8px;color:var(--ink2);cursor:pointer}
  .hc-notice label input{accent-color:var(--gold);width:16px;height:16px}
  .hc-notice .ok{background:var(--gold);color:var(--gold-ink);border:0;border-radius:8px;padding:8px 18px;font:600 var(--fs-ui) var(--ui);cursor:pointer}
  .hc-notice .ok:hover{background:var(--gold2)}
  .hc-notice .x{position:absolute;top:10px;right:12px;background:none;border:0;color:var(--muted);font-size:24px;line-height:1;cursor:pointer;padding:4px}
  .hc-notice .x:hover{color:var(--head)}
  @keyframes hcfade{from{opacity:0}to{opacity:1}}
  @media (prefers-reduced-motion:reduce){.hc-notice{animation:none}}`;
  // the count comes from the page's own momentum line ("937 of 1,081 taken on so far"), written at each build
  let solved=937;
  const mb=[...document.querySelectorAll('.momentum span')].find(x=>/taken on/.test(x.textContent));
  if(mb){ const n=parseInt(mb.querySelector('b')?.textContent.replace(/[^0-9]/g,''),10); if(n) solved=n; }
  const wrap=document.createElement('div');
  wrap.className='hc-notice'; wrap.setAttribute('role','dialog'); wrap.setAttribute('aria-modal','true'); wrap.setAttribute('aria-labelledby','hc-title');
  wrap.innerHTML=`<style>${css}</style><div class="box">
    <button class="x" type="button" aria-label="Close">&times;</button>
    <h2 id="hc-title">Thank you, all of you</h2>
    <p>To everyone who has sent a transcription, a correction, a key, a lead or a review: thank you for being part of this project. Every one of those results carries your work, and you are credited on the <a href="${base}contributors.html">contributors page</a>.</p>
    <div class="count"><b>${solved}</b><span>solved so far, and counting. ${solved<1000 ? `We are almost at 1,000: only ${1000-solved} to go.` : 'Past 1,000!'}</span></div>
    <div class="bar" aria-hidden="true"><i style="width:${Math.min(100,solved/10)}%"></i></div>
    <div class="hc"><strong>Solved a cipher with AI? Submit it to HistoCrypt 2027.</strong> The International Conference on Historical Cryptology (Stockholm, 22&ndash;23 June 2027) has a separate track for AI-assisted cipher solutions. They go in as structured evidence records through the HistoCrypt cipher solution portal, not as papers through EasyChair, and accepted solutions are credited in a joint overview article. Submissions close 22 January 2027. Please submit only your best one to three solutions, so the organizers are not overloaded. <a href="https://histocrypt.kopaldev.de/" target="_blank" rel="noopener">Open the solution portal</a> &middot; <a href="https://histocrypt.org/cfp/" target="_blank" rel="noopener">read the call</a>.</div>
    <div class="row"><label><input type="checkbox"> Don't show this again</label><button class="ok" type="button">Close</button></div>
  </div>`;
  const prevFocus=document.activeElement;
  function close(){
    try{
      if(wrap.querySelector('input').checked) localStorage.setItem(KEY,'off');
      sessionStorage.setItem(KEY,'seen');
    }catch(e){}
    wrap.remove(); document.removeEventListener('keydown',onKey);
    if(prevFocus && prevFocus.focus) prevFocus.focus();
  }
  function onKey(e){ if(e.key==='Escape') close(); }
  wrap.addEventListener('click',e=>{ if(e.target===wrap) close(); });
  wrap.querySelector('.x').addEventListener('click',close);
  wrap.querySelector('.ok').addEventListener('click',close);
  document.addEventListener('keydown',onKey);
  const show=()=>{ document.body.appendChild(wrap); wrap.querySelector('.ok').focus(); };
  if(document.body) setTimeout(show,600); else document.addEventListener('DOMContentLoaded',()=>setTimeout(show,600));
})();
