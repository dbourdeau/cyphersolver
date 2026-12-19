// The Key Web: keys.json + pages.json. Keys and letters that connect to something else are a force-directed graph, letters
// pulled towards their year on the x axis; a key used on one letter alone is a mark in the date strip under the graph.
// Keys coloured by who made them (period / scholar / rebuilt here), sized by the letters they were used on; failed tests as
// red dashed edges behind a filter; hub spokes only for a selected hub; zoom and pan; a key card with its image; a link per
// key (keys.html#k-balbases). On a narrow screen time runs down the page, one finger scrolls the page and two move the web,
// a tap takes the nearest node, the card is a bottom sheet and the web is fitted into the space left above it.
(async()=>{
  const root=document.getElementById('kw'); if(!root) return;
  const message=document.getElementById('kwmessage');
  const load=async file=>{
    const response=await fetch(file);
    if(!response.ok) throw new Error(`Could not load ${file}: ${response.status}`);
    return response.json();
  };
  let K,pages;
  try {
    if(!window.d3) throw new Error('D3 is unavailable');
    [K,pages]=await Promise.all([load('keys.json'),load('pages.json')]);
  } catch(error) {
    message.textContent='The network could not load. Reload the page to try again.';
    console.error(error);
    return;
  }
  message.hidden=true;
  const page=Object.fromEntries(pages.map(p=>[p.slug,p]));
  const esc=s=>String(s??'').replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
  const yr=y=>y==null?'':Math.floor(y);
  const BANDS=[['period','Keys of the period'],['scholar',"Scholars' keys"],['here','Rebuilt here']];
  const band=k=>k.kind==="scholar's key"?'scholar':k.kind==='rebuilt here'?'here':'period';
  const EDGES=[['rebuilt','rebuilt from',h=>/rebuilt/.test(h)],['unchanged','used unchanged',h=>/unchanged|explained/.test(h)],
               ['adapted','adapted or partial',h=>/adapt|partial/.test(h)],['tried','tried, did not fit',h=>h==='tried']];
  const ecls=h=>(EDGES.find(e=>e[2](h))||EDGES[1])[0];
  // keys.json keeps its edge values; this is how they read on the page
  const HOW={'read unchanged':'key used unchanged','rebuilt from':'key rebuilt from this letter','adapted':'key adapted','partial':'key fits in part','explained':'explained with this key','tried':''};
  const narrow=root.clientWidth<620, W=narrow?620:1100, NS=narrow?1.45:1; let H=narrow?860:490;
  const coarse=matchMedia('(pointer:coarse)').matches, wrap=root.closest('.kw-wrap'), side=document.getElementById('kwside');
  const isFull=()=>root.classList.contains('full'), sheet=()=>matchMedia('(max-width:900px)').matches;
  root.classList.toggle('narrow',narrow);

  // nodes: keys, letters, sources; edges: use links, tried links, source links. A letter's date is .date: .x and .y are the layout's
  const nodes=[], byId={}, add=n=>(byId[n.id]=n,nodes.push(n),n);
  K.keys.forEach(k=>add({...k,type:'key',band:band(k),reads:[],tried:[],srcs:[],srcIds:new Set()}));
  (K.sources||[]).forEach(s=>add({...s,type:'src'}));
  const letter=slug=>{ const p=page[slug]; if(!p) return null;
    return byId['t:'+slug]||add({id:'t:'+slug,type:'t',slug,label:p.label,date:Number.isFinite(p.y)&&p.y!==0?p.y:null,st:p.st,stt:p.stt,reads:[],tried:[]}); };
  const links=[];
  K.links.forEach(l=>{ const k=byId[l.key], t=letter(l.target); if(!k||!t) return;
    const e={source:k,target:t,how:l.how||'',note:l.note||'',e:ecls(l.how||'')}; links.push(e); k.reads.push(e); t.reads.push(e); });
  (K.tried||[]).forEach(l=>{ const k=byId[l.key], t=letter(l.target); if(!k||!t) return;
    const e={source:k,target:t,how:'tried',note:l.note||'',e:'tried'}; links.push(e); k.tried.push(e); t.tried.push(e); });
  (K.source_links||[]).forEach(l=>{ const s=byId[l.source], k=byId[l.key]; if(!s||!k) return; links.push({source:s,target:k,how:'src',e:'src',me:s.id==='s-cyphersolver'}); k.srcIds.add(s.id); if(s.id!=='s-cyphersolver') k.srcs.push(s.label); });
  for(let i=nodes.length-1;i>=0;i--){ const n=nodes[i]; if(n.type==='key'&&!n.reads.length&&!n.tried.length){ delete byId[n.id]; nodes.splice(i,1); } }
  nodes.forEach(n=>{
    if(n.type==='key'){ n.letters=new Set(n.reads.map(e=>e.target.slug)).size; n.tonly=!n.letters; }
    if(n.type==='t') n.tonly=!n.reads.length;
    n.hay=(n.type==='key'?[n.id,n.label,n.by,n.kind,n.note,n.year,n.found,...n.srcs,...[...n.reads,...n.tried].flatMap(e=>[e.target.slug,e.target.label,e.note])]
         :n.type==='t'?[n.slug,n.label,...[...n.reads,...n.tried].flatMap(e=>[e.source.label,e.note])]:[n.label]).join(' ').toLowerCase();
    // the graph's short name: the part before any bracket, then cut
    const s=n.type==='t'?n.label.replace(/\s*\(.*?\)\s*/g,' ').trim():(n.label.replace(/\s*\(.*$/,'').length>=10?n.label.replace(/\s*\(.*$/,''):n.label);
    n.sh=s.length>38?s.slice(0,36)+'…':s;
  });
  const keys=nodes.filter(n=>n.type==='key');

  const connectedKeys=keys.filter(k=>k.letters);
  const lettersUsed=new Set(connectedKeys.flatMap(k=>k.reads.map(l=>l.target)));
  document.getElementById('kwstats').innerHTML=[
    [connectedKeys.length,'Keys used'],[lettersUsed.size,'Letters &amp; series'],
    [connectedKeys.filter(k=>k.letters>=2).length,'Shared keys']
  ].map(([n,label])=>`<div><dt>${label}</dt><dd>${n}</dd></div>`).join('');

  // layout: years on x, computed from a fixed seed so the web looks the same on every visit. It is a function of whether failed
  // tests count: a group of one key and one letter goes to the strip, a group of three or more to the graph
  const kyear=k=>{ const ys=[...k.reads,...(k.letters?[]:k.tried)].map(e=>e.target.date).filter(y=>y!=null); return ys.length?d3.mean(ys):(k.year||1600); };
  nodes.forEach(n=>{ n.y0=n.type==='t'?(n.date??1600):n.type==='key'?kyear(n):null; });
  const x=d3.scaleLinear();
  function mapBounds(on,withTried){
    H=narrow?(withTried?1000:720):490;
    const years=on.filter(n=>n.type==='t'&&n.date!=null).map(n=>n.date);
    const [first,last]=d3.extent(years.length?years:[1350,2000]);
    x.domain([Math.floor(first/50)*50,Math.ceil(last/50)*50]).range(narrow?[55,H-65]:[85,W-85]).clamp(true);
    drawAxis();
  }
  const deg=n=>n.type==='key'?n.letters:0, hubN=s=>links.filter(l=>l.source===s).length;
  let sim, pairs=[];
  function place(withTried){
    const counted=l=>l.e!=='src'&&(withTried||l.e!=='tried');
    const up=new Map(nodes.map(n=>[n,n])), find=a=>{ while(up.get(a)!==a){ up.set(a,up.get(up.get(a))); a=up.get(a); } return a; };
    links.filter(counted).forEach(l=>{ if(up.has(l.source)&&up.has(l.target)) up.set(find(l.source),find(l.target)); });
    const size=d3.rollup(nodes,v=>v.length,find);
    nodes.forEach(n=>{ const s=size.get(find(n)); n.strip=n.type!=='src'&&s===2; n.ing=n.type!=='src'&&s>=3; });
    const one=new Map(); links.filter(l=>counted(l)&&l.source.strip).forEach(l=>{ if(!one.has(l.source)) one.set(l.source,{key:l.source,letter:l.target,e:l.e,date:l.target.date}); });
    pairs=[...one.values()];
    nodes.filter(n=>n.type==='src').forEach(s=>{ const ks=links.filter(l=>l.source===s&&l.target.ing).map(l=>l.target.y0); s.ing=ks.length>0; s.y0=ks.length?d3.mean(ks):1600; });
    const on=nodes.filter(n=>n.ing), ls=links.filter(l=>l.source.ing&&l.target.ing&&(l.e==='src'||counted(l)));
    mapBounds(on,withTried);
    const rnd=d3.randomLcg(0.4242);
    on.forEach(n=>{ const a=x(n.y0)+(rnd()-.5)*20, b=(rnd()-.5)*.42; n.x=narrow?W/2+b*W:a; n.y=narrow?a:H/2+b*H; n.vx=n.vy=0; n.fx=n.fy=null; });
    const along=n=>x(n.y0), alongK=n=>n.type==='src'?.09:.27, mid=narrow?W/2:H/2, midK=withTried?.19:.14;
    const bounds={left:narrow?68:45,right:W-45,top:36,bottom:H-86};
    const keepInView=alpha=>on.forEach(n=>{
      n.vx+=(Math.max(bounds.left,Math.min(bounds.right,n.x))-n.x)*alpha*.85;
      n.vy+=(Math.max(bounds.top,Math.min(bounds.bottom,n.y))-n.y)*alpha*.85;
    });
    sim=d3.forceSimulation(on).randomSource(rnd)
      .force('link',d3.forceLink(ls).distance(l=>(l.e==='src'?110:l.e==='tried'?60:40)*(narrow?1.15:1)).strength(l=>l.e==='src'?.05:l.e==='tried'?(l.source.tonly?.6:.05):.75))
      .force('charge',d3.forceManyBody().strength(n=>n.type==='t'?-52:n.type==='src'?-100:-85-deg(n)*17).distanceMax(220))
      .force('x',narrow?d3.forceX(mid).strength(midK):d3.forceX(along).strength(alongK))
      .force('y',narrow?d3.forceY(along).strength(alongK):d3.forceY(mid).strength(midK))
      .force('collide',d3.forceCollide(n=>(n.type==='t'?8:n.type==='src'?23:11+deg(n)*1.3)*NS))
      .force('bounds',keepInView)
      .stop();
    for(let i=0;i<420;i++) sim.tick();
    sim.on('tick',draw);
  }

  // drawing
  const svg=d3.select('#kwplot').insert('svg','.kw-maphelp').attr('class','kw-canvas').attr('viewBox',`0 0 ${W} ${H}`).attr('role','group').style('aspect-ratio',`${W}/${H}`)
    .attr('aria-label','Network of cipher keys and the letters they were used on');
  const view=svg.append('g');
  const ax=view.append('g').attr('class','axis');
  function drawAxis(){
    svg.attr('viewBox',`0 0 ${W} ${H}`).style('aspect-ratio',`${W}/${H}`);
    ax.selectAll('*').remove();
    x.ticks(8).forEach(t=>{
      if(narrow){
        ax.append('line').attr('x1',57).attr('x2',W-14).attr('y1',x(t)).attr('y2',x(t));
        ax.append('text').attr('x',7).attr('y',x(t)+5).text(t);
      }else{
        ax.append('line').attr('x1',x(t)).attr('x2',x(t)).attr('y1',8).attr('y2',H-44);
        ax.append('text').attr('x',x(t)).attr('y',H-29).attr('text-anchor','middle').text(t);
      }
    });
  }
  const lk=view.append('g').selectAll('path').data(links).join('path').attr('class',l=>'lk '+l.e+(l.me?' me':''));
  const nd=view.append('g').selectAll('g').data(nodes).join('g')
    .attr('class',n=>['nd',n.type,n.band?'b-'+n.band:'',n.st||'',n.tonly?'tonly':'',n.id==='s-cyphersolver'?'me':''].join(' '))
    .attr('tabindex',0).attr('role','button').attr('aria-label',n=>n.label);
  const KEYPATH='M1.5,-1.7h7.8l1.7,1.7-1.6,1.6H7.8v1.1H6.1V1.6H1.5a4.4,4.4 0 1,1 0-3.3Z';
  nd.filter(n=>n.type==='key').append('path').attr('d',KEYPATH).attr('transform',n=>`scale(${(1.05+Math.min(n.letters,8)*.32)*NS})`);
  nd.filter(n=>n.type==='src').append('circle').attr('r',n=>(7+Math.min(Math.sqrt(hubN(n)),12))*NS);
  nd.filter(n=>n.type==='t').append('circle').attr('r',n=>(3.5+Math.min(n.reads.length+n.tried.length,4))*NS);
  nd.append('text').attr('dy',n=>n.type==='t'?'-.9em':n.type==='src'?'.35em':'1.9em').text(n=>n.sh);
  const arc=l=>{ const dx=l.target.x-l.source.x, dy=l.target.y-l.source.y, dr=Math.hypot(dx,dy)*1.6;
    return `M${l.source.x},${l.source.y}A${dr},${dr} 0 0,1 ${l.target.x},${l.target.y}`; };
  function draw(){ lk.attr('d',l=>l.source.ing&&l.target.ing?arc(l):null); nd.attr('transform',n=>n.ing?`translate(${n.x},${n.y})`:null); }

  // standing labels, placed for the current zoom: sources and keys biggest first, then letters when there is room, skipping
  // overlaps; the widths are measured. While a node is in focus only it and its neighbours are labelled; under a search, the matches.
  // Labels keep their size as the web is zoomed, so zooming in makes room for more of them
  const fsz={}; let hotSet=null;
  function measure(){ nd.each(function(n){ const t=this.lastChild; try{ const w=t.getComputedTextLength(); if(w>0) n.tw=w; }catch(e){}
    if(!fsz[n.type]) fsz[n.type]=parseFloat(getComputedStyle(t).fontSize)||12; }); }
  function labels(){
    const k=d3.zoomTransform(svg.node()).k, s=Math.pow(k,1-TP), wt=st.edges.has('tried'), filt=!!(st.q||st.src), boxes=[];
    const fits=n=>{ const f=fsz[n.type]||12, w0=(n.tw||n.sh.length*f*.55)*1.06+6, w=w0*s, dy=n.type==='t'?-.9:n.type==='src'?.35:1.9;
      n.anc=n.x<w0/2+8?'start':n.x>W-w0/2-8?'end':'middle';
      const cx=n.x*k, x0=n.anc==='start'?cx-3*s:n.anc==='end'?cx-w+3*s:cx-w/2, b={x0,x1:x0+w,y0:n.y*k+(dy-1)*f*s,y1:n.y*k+(dy+.4)*f*s};
      if(boxes.some(o=>o.n!==n&&b.x0<o.x1&&b.x1>o.x0&&b.y0<o.y1&&b.y1>o.y0)) return false; boxes.push(b); return true; };
    // the marks themselves are in the way too: those of the keys and sources, and of the letters once a node is in focus
    const marks=()=>(hotSet?[...hotSet]:nodes).forEach(n=>{ if(!n.ing||hidden(n)||n.type==='src'||(n.type==='t'&&!hotSet&&k<1.5)) return; const r=(n.type==='t'?4:6)*NS; boxes.push({n,x0:n.x*k-r,x1:n.x*k+r,y0:n.y*k-r,y1:n.y*k+r}); });
    nodes.forEach(n=>{ n.lab=false; n.anc='middle'; });
    const rank=(a,b)=>(b===pinned)-(a===pinned)||(b.type==='src')-(a.type==='src')||(b.type==='key')-(a.type==='key')||deg(b)-deg(a);
    if(hotSet) marks();
    if(hotSet) [...hotSet].filter(n=>n.ing&&!hidden(n)).sort(rank).forEach(n=>{ n.lab=fits(n); });
    else { const can=nodes.filter(n=>n.ing&&!hidden(n)&&lit(n));
      can.filter(n=>n.type==='src').forEach(n=>{ n.lab=fits(n); }); marks();
      can.filter(n=>n.type==='key'&&(!wt||n.letters>=2||k>1.5||filt)).sort(rank).forEach(n=>{ n.lab=fits(n); });
      if(k>1.5||filt||(!wt&&!narrow)) can.filter(n=>n.type==='t').forEach(n=>{ n.lab=fits(n); }); }
    nd.classed('lab',n=>!!n.lab); nd.select('text').attr('text-anchor',n=>n.anc||'middle');
  }

  // zoom and pan; labels keep their size as you zoom in. A touch moves the web with two fingers, or with one once it is expanded,
  // so that one finger on the web still scrolls the page
  let lastK=1; const TP=narrow?.8:.6;   // how much of the zoom a label gives back
  const zoom=d3.zoom().scaleExtent([.6,8])
    .filter(e=>(!e.ctrlKey||e.type==='wheel')&&!e.button&&(!/^touch/.test(e.type)||isFull()||e.touches.length>1))
    .on('zoom',e=>{ view.attr('transform',e.transform); nd.selectAll('text').attr('transform',`scale(${Math.pow(e.transform.k,-TP)})`); })
    .on('end',e=>{ if(Math.abs(e.transform.k-lastK)>.02){ lastK=e.transform.k; labels(); } });
  svg.call(zoom).on('dblclick.zoom',null);
  const still=()=>matchMedia('(prefers-reduced-motion: reduce)').matches||document.hidden;
  // fit some nodes into the part of the web that can be seen: under the site's bar, above the card when it is a bottom sheet
  const fit=(ns,dur=600,kmax=8)=>{ if(!ns.length) return; const el=svg.node(), r=el.getBoundingClientRect(), m=el.getScreenCTM(); if(!m||!r.width) return;
    let top=Math.max(r.top,isFull()?0:60), bot=Math.min(r.bottom,innerHeight);
    if(sheet()&&side.classList.contains('open')) bot=Math.min(bot,innerHeight-side.offsetHeight);
    if(bot-top<140){ top=r.top; bot=r.bottom; }
    const inv=m.inverse(), a=new DOMPoint(r.left,top).matrixTransform(inv), b=new DOMPoint(r.right,bot).matrixTransform(inv);
    const [x0,x1]=d3.extent(ns,n=>n.x), [y0,y1]=d3.extent(ns,n=>n.y), pad=narrow?110:80;
    const k=Math.max(.6,Math.min(kmax,.9*Math.min((b.x-a.x)/(x1-x0+pad),(b.y-a.y)/(y1-y0+pad))));
    const to=d3.zoomIdentity.translate((a.x+b.x)/2,(a.y+b.y)/2).scale(k).translate(-(x0+x1)/2,-(y0+y1)/2);
    svg.interrupt();
    if(still()||!dur) svg.call(zoom.transform,to); else svg.transition().duration(dur).call(zoom.transform,to); };
  const fitAll=(dur=500)=>fit(pinned&&pinned.ing?around(pinned):nodes.filter(n=>n.ing&&!hidden(n)),dur,pinned?(narrow?2.6:4):8);
  document.getElementById('kwfit').addEventListener('click',()=>fit(nodes.filter(n=>n.ing&&!hidden(n)),500));
  const zby=f=>()=>{ still()?svg.call(zoom.scaleBy,f):svg.transition().duration(250).call(zoom.scaleBy,f); };
  document.getElementById('kwzin').addEventListener('click',zby(1.6)); document.getElementById('kwzout').addEventListener('click',zby(1/1.6));
  const lb=document.getElementById('kwlabels');
  lb.addEventListener('click',()=>{ const on=!root.classList.contains('all'); root.classList.toggle('all',on); lb.setAttribute('aria-pressed',on); });
  // expanded: the web takes the whole screen, and one finger moves it
  const fb=document.getElementById('kwfull');
  function setFull(on){ root.classList.toggle('full',on); wrap.classList.toggle('full',on); document.documentElement.classList.toggle('kw-lock',on);
    fb.textContent=on?'Collapse':'Expand'; fb.setAttribute('aria-pressed',on); requestAnimationFrame(()=>fitAll(0)); }
  fb.addEventListener('click',()=>setFull(!isFull()));
  // one finger across the web does nothing until it is expanded: say so
  const hint=document.getElementById('kwhint'); let t0=null, hintT=0;
  svg.on('touchstart.hint',e=>{ t0=e.touches.length===1?e.touches[0]:null; },{passive:true})
    .on('touchmove.hint',e=>{ if(!t0||isFull()||e.touches.length!==1) return; const t=e.touches[0];
      if(Math.abs(t.clientX-t0.clientX)>24&&Math.abs(t.clientX-t0.clientX)>Math.abs(t.clientY-t0.clientY)){ hint.classList.add('on'); clearTimeout(hintT); hintT=setTimeout(()=>hint.classList.remove('on'),2200); t0=null; } },{passive:true});

  // drag a node (a light reheat of the layout)
  nd.call(d3.drag().filter(e=>!e.ctrlKey&&!e.button&&(!/^touch/.test(e.type)||isFull())).on('start',(e,n)=>{ if(!e.active) sim.alpha(.15).restart(); n.fx=n.x; n.fy=n.y; })
    .on('drag',(e,n)=>{ n.fx=e.x; n.fy=e.y; }).on('end',(e,n)=>{ if(!e.active) sim.alphaTarget(0); n.fx=null; n.fy=null; }));

  // The strip groups isolated pairs into date bands. Dense bands get more columns.
  const stripBox=document.getElementById('kwstripbox'), tip=document.getElementById('kwtip');
  const strip=d3.select(stripBox).insert('svg',':first-child').attr('tabindex',0).attr('aria-label','Isolated key and letter pairs, grouped by date. Arrow keys move, Enter opens the card');
  let marks=strip.selectAll('g.pr'), hotPair=null;
  const byDate=(a,b)=>(a.date??Infinity)-(b.date??Infinity);
  const shownPairs=()=>pairs.filter(p=>!hidden(p.key)&&!hidden(p.letter)).sort(byDate);
  function renderStrip(){
    const w=stripBox.clientWidth||600, pw=w<500?5.5:8, ph=w<500?6:7, axisH=21;
    const ps=[...pairs].sort(byDate);
    const grouped=Array.from(d3.group(ps,p=>p.date==null?'Undated':p.date<1400?'Before 1400':Math.floor(p.date/50)*50));
    const gap=w<500?4:8, pad=5, columns=rows=>grouped.map(([,band])=>Math.ceil(band.length/rows));
    const available=Math.floor((w-pad*2-gap*Math.max(0,grouped.length-1))/pw);
    let rows=1;
    while(rows<ps.length&&d3.sum(columns(rows))>available) rows++;
    const cols=columns(rows);
    const extra=Math.max(0,w-pad*2-d3.sum(cols)*pw-gap*Math.max(0,cols.length-1));
    const bandGap=gap+extra/Math.max(1,cols.length-1);
    const base=rows*ph+2, h=base+axisH;
    strip.attr('viewBox',`0 0 ${w} ${h}`).attr('height',h).selectAll('*').remove();
    const axis=strip.append('g').attr('class','axis');
    axis.append('line').attr('x1',0).attr('x2',w).attr('y1',base+1).attr('y2',base+1);
    let left=pad, labelEnd=-Infinity;
    grouped.forEach(([label,band],index)=>{
      band.forEach((p,i)=>{
        p.cx=left+(i%cols[index]+.5)*pw;
        p.my=base-(Math.floor(i/cols[index])+.5)*ph;
      });
      const caption=String(label), textWidth=caption.length*7, center=left+cols[index]*pw/2;
      const at=Math.max(textWidth/2,Math.min(w-textWidth/2,center));
      axis.append('line').attr('x1',center).attr('x2',center).attr('y1',base+1).attr('y2',base+5);
      if(at-textWidth/2>=labelEnd+7){
        axis.append('text').attr('x',at).attr('y',base+17).attr('text-anchor','middle').text(caption);
        labelEnd=at+textWidth/2;
      }
      left+=cols[index]*pw+bandGap;
    });
    marks=strip.append('g').selectAll('g').data(ps).join('g').attr('class',p=>`pr b-${p.key.band} ${p.letter.st||''}${p.e==='tried'?' tr':''}`)
      .attr('transform',p=>`translate(${p.cx-(pw-1)/2},${p.my-(ph-1.25)/2})`);
    const half=(pw-1)/2;
    marks.append('rect').attr('class','mk').attr('width',half).attr('height',ph-1.25);
    marks.append('rect').attr('class','ml').attr('x',half).attr('width',half).attr('height',ph-1.25);
    document.getElementById('kwstripn').textContent=pairs.length;
  }
  function hotMark(p){ hotPair=p; marks.classed('hot',q=>q===p);
    if(!p){ tip.hidden=true; return; }
    tip.textContent=`${p.key.label} → ${p.letter.label}${p.letter.date!=null?' ('+yr(p.letter.date)+')':''}`; tip.hidden=false;
    const w=stripBox.clientWidth, half=tip.offsetWidth/2; tip.style.left=Math.max(half,Math.min(w-half,p.cx))+'px'; tip.style.top=(p.my-8)+'px'; }
  const nearest=e=>{ const [mx,my]=d3.pointer(e,strip.node()); let best=null, bd=18*18; shownPairs().forEach(p=>{ const d=(p.cx-mx)**2+(p.my-my)**2; if(d<bd){ bd=d; best=p; } }); return best; };
  strip.on('pointermove',e=>{ if(e.pointerType!=='touch') hotMark(nearest(e)); }).on('pointerleave',()=>hotMark(null))
    .on('click',e=>{ const p=nearest(e); if(p){ hotMark(null); pin(pinned===p.key?null:p.key); } });
  strip.on('blur',()=>hotMark(null)).on('keydown',e=>{ const ps=shownPairs(), i=ps.indexOf(hotPair);
    if(e.key==='ArrowRight'||e.key==='ArrowDown'){ e.preventDefault(); hotMark(ps[Math.min(ps.length-1,i+1)]); }
    else if(e.key==='ArrowLeft'||e.key==='ArrowUp'){ e.preventDefault(); hotMark(ps[Math.max(0,i<0?0:i-1)]); }
    else if((e.key==='Enter'||e.key===' ')&&hotPair){ e.preventDefault(); pin(hotPair.key,{focusCard:true}); } });

  // filters: bands, edge kinds, one source and a search. Failed tests start hidden; the rest dims rather than disappears
  const st={q:'',src:null,bands:new Set(BANDS.map(b=>b[0])),edges:new Set(['rebuilt','unchanged','adapted'])};
  const chips=(el,list,set,cls,after)=>{ el.insertAdjacentHTML('beforeend',list.map(([id,label])=>`<button type="button" class="kw-chip ${cls(id)}" data-v="${id}" aria-pressed="${set.has(id)}">${cls(id).startsWith('e-')?'<i></i>':''}${esc(label)}</button>`).join(''));
    el.addEventListener('click',e=>{ const b=e.target.closest('button'); if(!b) return; const v=b.dataset.v;
      set.has(v)?set.delete(v):set.add(v); b.setAttribute('aria-pressed',set.has(v)); after?after(v):apply(); }); };
  chips(document.getElementById('kwband'),BANDS,st.bands,id=>'b-'+id);
  chips(document.getElementById('kwedge'),EDGES,st.edges,id=>'e-'+id,v=>v==='tried'?relayout():apply());
  // one source at a time: its spokes appear in the graph and its keys stay lit, in the strip too
  const srcEl=document.getElementById('kwsrc'), srcs=nodes.filter(n=>n.type==='src').sort((a,b)=>hubN(b)-hubN(a));
  srcEl.innerHTML='<span class="kw-lab">Held or published by</span>'+srcs.map(s=>`<button type="button" class="kw-chip" data-v="${esc(s.id)}" aria-pressed="false">${esc(s.label.replace(/\s*\(.*$/,''))} <small>${hubN(s)}</small></button>`).join('');
  srcEl.addEventListener('click',e=>{ const b=e.target.closest('button'); if(!b) return; st.src=st.src===b.dataset.v?null:b.dataset.v;
    srcEl.querySelectorAll('button').forEach(o=>o.setAttribute('aria-pressed',o.dataset.v===st.src)); apply(); });
  const ft=document.getElementById('kwftoggle'), filters=document.getElementById('kwfilters');
  ft.addEventListener('click',()=>{ filters.hidden=!filters.hidden; ft.setAttribute('aria-expanded',!filters.hidden); });
  const q=document.getElementById('kwq');
  q.addEventListener('input',()=>{ st.q=q.value.trim().toLowerCase(); apply(); });
  q.addEventListener('keydown',e=>{ if(e.key==='Enter'){ const m=nodes.filter(n=>n.type!=='src'&&n.ing&&!hidden(n)&&matches(n)); if(m.length) fit(m.length>40?m.slice(0,40):m); else if(pairs.some(p=>keyOn(p.key))) stripBox.scrollIntoView({block:'center'}); } });
  const showE=l=>l.e==='src'||st.edges.has(l.e);
  const hidden=n=>n.type==='src'?false:![...n.reads,...n.tried].some(showE);
  const matches=n=>(!st.q||st.q.split(/\s+/).every(w=>n.hay.includes(w)));
  const keyOn=k=>st.bands.has(k.band)&&matches(k)&&(!st.src||k.srcIds.has(st.src));
  const lit=n=>n.type==='key'?keyOn(n):n.type==='t'?((st.q&&matches(n))||[...n.reads,...n.tried].some(l=>showE(l)&&keyOn(l.source))):(n.id===st.src||(!st.q&&!st.src));
  function apply(){
    labels();
    nd.style('display',n=>!n.ing||hidden(n)?'none':null).classed('dim',n=>!lit(n));
    lk.style('display',l=>l.source.ing&&l.target.ing&&showE(l)&&!hidden(l.source)&&!hidden(l.target)?null:'none').classed('dim',l=>l.e==='src'?l.source.id!==st.src&&!!st.q:!(keyOn(l.source)))
      .classed('on',l=>l.e==='src'&&l.source.id===st.src);
    marks.style('display',p=>hidden(p.key)||hidden(p.letter)?'none':null).classed('dim',p=>!keyOn(p.key)).classed('pin',p=>p.key===pinned||p.letter===pinned);
    const shown=keys.filter(k=>!hidden(k)&&keyOn(k)).length;
    document.getElementById('kwcount').textContent=`${shown} of ${keys.length} keys`;
    const nf=BANDS.length-st.bands.size+(st.src?1:0)+['rebuilt','unchanged','adapted'].filter(v=>!st.edges.has(v)).length+(st.edges.has('tried')?1:0);
    ft.querySelector('span').textContent=nf?`Filters · ${nf}`:'Filters';
    renderTried();
  }
  function relayout(){ sim.stop(); place(st.edges.has('tried')); renderStrip(); lastK=1; svg.interrupt().call(zoom.transform,d3.zoomIdentity); draw(); apply(); focus(pinned); }
  const setTried=()=>{ if(st.edges.has('tried')) return; st.edges.add('tried'); document.querySelector('#kwedge [data-v="tried"]').setAttribute('aria-pressed','true'); relayout(); };

  // focus: a node, its edges and neighbours; a click pins it and opens its card
  const card=document.getElementById('kwcard'), close=side.querySelector('.x'), grab=side.querySelector('.grab');
  const nb=n=>links.filter(l=>(l.source===n||l.target===n)&&showE(l));
  function focus(n){
    root.classList.toggle('focus',!!n&&n.ing);
    if(!n){ nd.classed('hot',false); lk.classed('hot',false); if(hotSet){ hotSet=null; labels(); } return; }
    const ls=nb(n), set=new Set([n]); ls.forEach(l=>{ set.add(l.source); set.add(l.target); });
    nd.classed('hot',d=>set.has(d)); lk.classed('hot',l=>ls.includes(l)); hotSet=n.ing?set:null; labels();
  }
  const decode=k=>{ const m=(k.kind==='DECODE key record')&&(k.label.match(/\bR(\d{2,5})\b/)||k.id.match(/^k-r(\d{2,5})$/)); return m?`https://de-crypt.org/decrypt-web/RecordsView/${m[1]}`:null; };
  const howNote=e=>[HOW[e.how]??e.how,e.note].filter(Boolean).map(esc).join(' · ');
  const tli=e=>`<li><a href="${e.target.slug}.html">${esc(e.target.label)}</a><small>${[howNote(e),e.target.date!=null?yr(e.target.date):'',esc(e.target.stt)].filter(Boolean).join(' · ')}</small></li>`;
  const kli=e=>`<li><button type="button" class="kn" data-key="${esc(e.source.id)}">${esc(e.source.label)}</button><small>${howNote(e)}</small></li>`;
  function cardFor(n){
    if(n.type==='key'){ const bl=BANDS.find(b=>b[0]===n.band)[1], dl=decode(n);
      return `<p class="k">${esc(n.kind)}${n.band==='period'?' · '+bl:''}</p><h3>${esc(n.label)}</h3>
      <p class="by">${[n.by,n.year&&('key of '+n.year),n.found&&((n.band==='scholar'?'published ':'found ')+n.found)].filter(Boolean).map(esc).join(' · ')}${n.srcs.length?'<br>Held or published by '+n.srcs.map(esc).join(', '):''}</p>
      ${n.image?`<figure data-credit="${esc(n.image.credit)}"><a href="${esc(n.image.page)}.html"><img src="${esc(n.image.src)}" alt="${esc(n.image.caption||n.label)}" loading="lazy"></a><figcaption>${esc((n.image.caption||'').slice(0,160))}${(n.image.caption||'').length>160?'…':''} <span class="credit">Image: ${esc(n.image.credit)}</span></figcaption></figure>`:''}
      <p>${esc(n.note)}</p>
      ${n.reads.length?`<h4>Used on ${n.letters} letter${n.letters>1?'s':''}</h4><ul>${n.reads.map(tli).join('')}</ul>`:''}
      ${n.tried.length?`<h4>Tried, did not fit</h4><ul>${n.tried.map(tli).join('')}</ul>`:''}
      <div class="acts"><button type="button" class="kw-chip" data-copy>Copy link</button>${dl?`<a class="kw-chip" href="${dl}" rel="noopener">DECODE record &#8599;</a>`:''}</div>`; }
    if(n.type==='t') return `<p class="k">Letter · ${esc(n.stt)}${n.date!=null?' · '+yr(n.date):''}</p><h3><a href="${n.slug}.html">${esc(n.label)}</a></h3>
      ${n.reads.length?`<h4>Keys used</h4><ul>${n.reads.map(kli).join('')}</ul>`:''}${n.tried.length?`<h4>Tried, did not fit</h4><ul>${n.tried.map(kli).join('')}</ul>`:''}
      <div class="acts"><a class="kw-chip" href="${n.slug}.html">Open the write-up &rarr;</a></div>`;
    const ks=links.filter(l=>l.source===n).map(l=>l.target);
    return `<p class="k">Source</p><h3>${esc(n.label)}</h3><ul>${ks.map(k=>`<li><button type="button" class="kn" data-key="${esc(k.id)}">${esc(k.label)}</button><small>${k.letters} letter${k.letters===1?'':'s'}</small></li>`).join('')}</ul>`;
  }
  let pinned=null, returnFocus=null;
  function pin(n,{zoomTo=false,push=true,focusCard=false}={}){
    const active=document.activeElement, wasOpen=!side.hidden;
    if(n&&!wasOpen) returnFocus=active===document.body?null:active;
    pinned=n||null;
    if(n&&n.type==='key'&&n.tonly) setTried();
    nd.classed('pin',d=>d===pinned); marks.classed('pin',p=>p.key===pinned||p.letter===pinned); focus(pinned);
    if(!n){
      side.hidden=true;
      side.classList.remove('open','tall');
      grab.setAttribute('aria-pressed','false');
      if(wasOpen&&side.contains(active)) (returnFocus?.getClientRects().length?returnFocus:fb).focus({preventScroll:true});
      if(push&&byId[location.hash.slice(1)]) history.replaceState(null,'',location.pathname+location.search);
      return;
    }
    const focusSelection=focusCard||side.contains(active)||(!sheet()&&active.closest('.kw-discover'));
    card.innerHTML=cardFor(n); side.hidden=false; side.classList.add('open'); side.scrollTop=0;
    if(focusSelection) close.focus({preventScroll:true});
    if(push&&n.type==='key') history.replaceState(null,'','#'+n.id);
    else if(push&&byId[location.hash.slice(1)]) history.replaceState(null,'',location.pathname+location.search);
    // under a bottom sheet, bring the web (or the strip) into the space above it before fitting
    if(sheet()&&!isFull()&&(n.ing||n.strip)){ const el=n.ing?root:stripBox, r=el.getBoundingClientRect(), room=innerHeight-side.offsetHeight;
      if(n.ing){ if(Math.abs(r.top-64)>30) scrollBy({top:r.top-64,behavior:'instant'}); zoomTo=true; }
      else if(r.bottom>room-8||r.top<64) scrollBy({top:r.bottom-room+16,behavior:'instant'}); }
    if(zoomTo&&n.ing) fit(around(n),600,narrow?2.6:4);
  }
  function around(n){ return [n,...nb(n).filter(l=>l.e!=='src'||n.type==='src').map(l=>l.source===n?l.target:l.source).filter(m=>m.ing&&!hidden(m))]; }
  nd.on('pointerenter',(e,n)=>{ if(!pinned&&e.pointerType!=='touch') focus(n); }).on('pointerleave',()=>{ if(!pinned) focus(null); })
    .on('focus',(e,n)=>{ if(!pinned) focus(n); }).on('blur',()=>{ if(!pinned) focus(null); })
    .on('click',(e,n)=>{ e.stopPropagation(); pin(pinned===n?null:n); })
    .on('keydown',(e,n)=>{ if(e.key==='Enter'||e.key===' '){ e.preventDefault(); pin(n,{focusCard:true}); } });
  // a tap beside a node takes the nearest one within a fingertip
  svg.on('click',e=>{ if(e.defaultPrevented) return; let hit=null;
    if(coarse){ const [mx,my]=d3.pointer(e,view.node()), m=svg.node().getScreenCTM(); let bd=(26/((m?m.a:1)*d3.zoomTransform(svg.node()).k))**2;
      nodes.forEach(n=>{ if(!n.ing||hidden(n)) return; const d=(n.x-mx)**2+(n.y-my)**2; if(d<bd){ bd=d; hit=n; } }); }
    if(hit&&hit!==pinned) pin(hit); else if(pinned) pin(null); });
  grab.addEventListener('click',()=>grab.setAttribute('aria-pressed',side.classList.toggle('tall')));
  document.addEventListener('click',e=>{
    const b=e.target.closest('[data-key]');
    if(b){
      const n=byId[b.dataset.key];
      if(!n) return;
      e.preventDefault();
      if(b.dataset.tried) setTried();
      pin(n,{zoomTo:true,focusCard:e.detail===0});
      if(!sheet()&&!isFull()) (n.strip?stripBox:root).scrollIntoView({block:'nearest'});
      return;
    }
    if(e.target.closest('[data-copy]')){
      const url=new URL(location.href); url.hash=pinned.id;
      (navigator.clipboard?navigator.clipboard.writeText(url.href):Promise.reject())
        .then(()=>{ e.target.textContent='Link copied'; },()=>prompt('Link to this key',url.href));
    }
  });
  close.addEventListener('click',()=>pin(null));
  document.addEventListener('keydown',e=>{ if(e.key!=='Escape'||document.querySelector('#search:not([hidden])')) return; if(pinned) pin(null); else if(isFull()) setFull(false); });

  // places to start: the key that did the most work, a key rebuilt and reused, a famous table, the letter that ruled out the most keys
  const most=d3.greatest(nodes.filter(n=>n.type==='t'),n=>n.tried.length);
  const START=[
    ['k-lasry-gl',"Lasry's French keys",n=>`Used on ${n.letters} letters`],
    ['k-balbases','The Balbases key','Rebuilt from ten letters'],
    ['k-grandchiffre1812-shd','The Grand Chiffre','The Great Paris Cipher of 1812'],
    [most?.id,'Keys that failed',n=>`${n.tried.length} ruled out on one letter`,true]
  ];
  document.getElementById('kwstart').innerHTML=START.filter(([id])=>byId[id]).map(([id,title,subtitle,tried])=>
    `<button type="button" data-key="${esc(id)}"${tried?' data-tried="1"':''}>${esc(title)}
      <small>${esc(typeof subtitle==='function'?subtitle(byId[id]):subtitle)}</small><span class="kw-arrow" aria-hidden="true">&rarr;</span></button>`
  ).join('');

  // keys tried and ruled out, grouped by letter in date order; twelve until asked for all, or while a search or filter is on
  document.getElementById('kwtriedn').textContent=(K.tried||[]).length;
  let showAll=false;
  document.getElementById('triedlist').insertAdjacentHTML('afterend','<button type="button" class="kw-chip" id="triedmore" hidden></button>');
  const more=document.getElementById('triedmore'); more.addEventListener('click',()=>{ showAll=true; renderTried(); });
  function renderTried(){
    const ts=nodes.filter(n=>n.type==='t'&&n.tried.some(e=>keyOn(e.source))).sort((a,b)=>(a.date??0)-(b.date??0));
    const filtered=st.q||st.src||st.bands.size<BANDS.length, list=showAll||filtered?ts:ts.slice(0,12);
    more.hidden=list.length===ts.length; more.textContent=`Show all ${ts.length} letters`;
    document.getElementById('triedlist').innerHTML=list.map(t=>`<li><div class="tgt"><a href="${t.slug}.html">${esc(t.label)}</a><small>${t.date!=null?yr(t.date)+' · ':''}${esc(t.stt)}</small></div>
      <ul>${t.tried.filter(e=>keyOn(e.source)).map(e=>`<li><button type="button" class="kn" data-key="${esc(e.source.id)}">${esc(e.source.label)}</button>${e.note?' — '+esc(e.note):''}</li>`).join('')}</ul></li>`).join('')
      ||'<li class="kw-help">No ruled-out key matches.</li>';
  }

  const fromHash=()=>{
    let h;
    try { h=decodeURIComponent(location.hash.slice(1)); } catch { return; }
    if(h==='tried'||h==='about'){ document.getElementById(h).open=true; return; }
    if(h.startsWith('q=')){ q.value=h.slice(2); st.q=h.slice(2).toLowerCase(); apply(); }
    else if(byId[h]){ if(!sheet()){ const el=byId[h].strip?stripBox:root; window.scrollTo({top:el.getBoundingClientRect().top+scrollY-90,behavior:'instant'}); } pin(byId[h],{zoomTo:true,push:false}); } };
  window.addEventListener('hashchange',fromHash);
  place(false); renderStrip(); draw(); measure(); apply();
  if(document.fonts&&document.fonts.ready) document.fonts.ready.then(()=>{ measure(); labels(); });
  let stripW=stripBox.clientWidth;
  new ResizeObserver(()=>{ if(stripBox.clientWidth!==stripW){ stripW=stripBox.clientWidth; renderStrip(); apply(); } }).observe(stripBox);
  setTimeout(fromHash,80);   // after the layout settles, or the scroll to the web lands short
})();
