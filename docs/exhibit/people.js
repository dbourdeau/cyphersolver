import {$,all,make,esc,collection,here,motion,engraving} from './common.js'

async function medal(el){
  const [T,response]=await Promise.all([import('../library/vendor/three.module.min.js'),fetch(new URL('medal.bin',import.meta.url))])
  if(!response.ok)return
  const raw=new Int16Array(await response.arrayBuffer())
  const canvas=document.createElement('canvas')
  const ctx=canvas.getContext('webgl2',{antialias:true,alpha:true})
  if(!ctx)return
  const renderer=new T.WebGLRenderer({canvas,context:ctx,alpha:true,antialias:true})
  renderer.setSize(380,380,false)
  const scene=new T.Scene(), camera=new T.OrthographicCamera(-1.04,1.04,1.04,-1.04,.01,10)
  camera.position.z=4
  const group=new T.Group()
  scene.add(group)
  let offset=0
  for(const color of [0xd7a550,0x102741,0xffdd8b]){
    const geometry=new T.BufferGeometry()
    const len=raw[offset++]*9
    const xyz=Float32Array.from(raw.subarray(offset,offset+len),v=>v/10000)
    offset+=len
    geometry.setAttribute('position',new T.BufferAttribute(xyz,3))
    geometry.computeVertexNormals()
    group.add(new T.Mesh(geometry,new T.MeshPhongMaterial({color,shininess:38,specular:0xaea282,side:T.DoubleSide})))
  }
  scene.add(new T.AmbientLight(0xffebc9,.65))
  for(const [x,y,color] of [[-3,4,0xffe7bd],[4,-1,0xaccbff]]){
    const light=new T.DirectionalLight(color,2.4)
    light.position.set(x,y,4)
    scene.add(light)
  }
  function draw(x=0,y=0){
    group.rotation.set(y+.08,x-.12,-.03)
    renderer.render(scene,camera)
  }
  draw()
  el.replaceChildren(canvas)
  if(motion){
    canvas.onpointermove=e=>draw((e.offsetX/canvas.clientWidth-.5)*1.1,(e.offsetY/canvas.clientHeight-.5)*.92)
    canvas.onpointerleave=()=>draw()
  }
}

export async function people(){
  const data=await collection(), profile=here.startsWith('people/')
  const web0=$('#web')                                // a person's page carries this place when it has room for the web
  if(profile&&!web0)return
  const place=profile?null:$('.hero')
  if(place){
    const emblem=make('div','x-medal',engraving('ledger'))
    emblem.setAttribute('aria-hidden','true')
    place.prepend(emblem)
    medal(emblem).catch(console.warn)
  }
  const group=make('section','x-network',`<div class="x-webhead"><div><div class="x-cap">Shared write-ups</div><p class="x-webstat"></p></div><select aria-label="Contributor"></select></div><div class="x-web"></div><div class="x-links" aria-live="polite"></div>`)
  const select=$('select',group)
  const people=Object.entries(data.names).sort((a,b)=>a[1].localeCompare(b[1]))
  for(const [id,name] of people)select.add(new Option(name,id))
  select.value=profile?here.split('/')[1]:'dudout'
  if(!select.value)select.selectedIndex=0
  const initial=select.value
  const web=constellation(data,group,select)
  if(profile){
    if(webOf(data,initial).total<3)return             // one or two collaborators are not a constellation
    web0.replaceWith(group)
  }else $('#who')?.before(group)
  web.start()
}

/* ---- the constellation: a contributor at the centre, everyone who shares a write-up with them around, nearer and
   brighter the more they share; faint threads join collaborators who also share write-ups with each other.
   Hover a star to light its ties, click it for the shared write-ups, "Centre the web" to walk the network. */
const SVGNS='http://www.w3.org/2000/svg', MAX=18
const METHOD={ct:'Ciphertext-only break',extpt:'Key from external plaintext',adjpt:'Key from adjacent plaintext',extkey:'External key matched',
  known:'Known key applied',deciph:'Existing decipherment',notsolved:'Not solved',na:'Not applicable',other:'Not yet classified'}
const MORDER=Object.keys(METHOD)
const hashOf=s=>Array.from(s).reduce((n,c)=>(31*n+c.charCodeAt(0))>>>0,7)
const rng=seed=>{let x=seed||1;return()=>(x=(Math.imul(x,1664525)+1013904223)>>>0)/4294967296}
const initials=n=>n.replace(/\(.*?\)/g,'').split(/[\s-]+/).filter(w=>/^\p{L}/u.test(w)).map(w=>w[0]).slice(0,2).join('').toUpperCase()||n.slice(0,2)
const mk=m=>METHOD[m]?m:'other'

function webOf(data,id){
  const works=Object.entries(data.pages).filter(([,p])=>p.by?.includes(id))
  const shared=new Map()
  for(const e of works)for(const q of e[1].by){
    if(q===id||!data.names[q])continue
    if(!shared.has(q))shared.set(q,[])
    shared.get(q).push(e)
  }
  const top=[...shared].sort((a,b)=>b[1].length-a[1].length||data.names[a[0]].localeCompare(data.names[b[0]])).slice(0,MAX)
  const ids=new Set(top.map(t=>t[0])), cross=new Map()
  for(const [,p] of works){
    const qs=p.by.filter(q=>ids.has(q))
    for(let i=0;i<qs.length;i++)for(let j=i+1;j<qs.length;j++){
      const k=[qs[i],qs[j]].sort().join('|'); cross.set(k,(cross.get(k)||0)+1)
    }
  }
  return {works,top,cross,total:shared.size}
}

// strongest ties nearest the centre on a golden-angle spiral, then label boxes pushed apart and kept in the frame
function layout(W,H,top,names,rand){
  const cx=W/2, cy=H/2, max=top[0]?.[1].length||1, small=W<440
  const rx=W/2-(small?34:62), ry=H/2-(small?34:44)
  const nodes=top.map(([key,items],i)=>{
    const f=Math.log(1+items.length)/Math.log(1+max), d=.46+.54*(1-f)+rand()*.05
    const a=-Math.PI/2+i*2.39996+rand()*.25
    const r=(small?7:9)+(small?9:15)*Math.sqrt(items.length/max)
    const lw=small?0:Math.min(150,names[key].length*6.6)
    return {key,items,f,r,x:cx+rx*d*Math.cos(a),y:cy+ry*d*Math.sin(a),tx:d,ta:a,w:Math.max(2*r,lw)+12,h:2*r+(small?6:24)}
  })
  const centre={x:cx,y:cy,w:small?70:150,h:small?70:92}
  for(let it=0;it<260;it++){
    for(const n of nodes){            // spring back towards the target ellipse
      const tx=cx+rx*n.tx*Math.cos(n.ta), ty=cy+ry*n.tx*Math.sin(n.ta)
      n.x+=(tx-n.x)*.04; n.y+=(ty-n.y)*.04
    }
    const all=[centre,...nodes]
    for(let i=0;i<all.length;i++)for(let j=i+1;j<all.length;j++){
      const a=all[i], b=all[j], dx=b.x-a.x, ox=(a.w+b.w)/2-Math.abs(dx), oy=(a.h+b.h)/2-Math.abs(b.y-a.y)
      if(ox>0&&oy>0){
        const push=ox/(a.w+b.w)<oy/(a.h+b.h)
        const s=push?Math.sign(dx||rand()-.5)*ox/2:Math.sign((b.y-a.y)||rand()-.5)*oy/2
        if(a===centre){push?b.x+=2*s:b.y+=2*s}
        else{if(push){a.x-=s;b.x+=s}else{a.y-=s;b.y+=s}}
      }
    }
    for(const n of nodes){
      n.x=Math.max(n.w/2+4,Math.min(W-n.w/2-4,n.x))
      n.y=Math.max(n.r+6,Math.min(H-n.h+n.r-4,n.y))
    }
  }
  return nodes
}

function el(tag,attrs={},parent){
  const e=document.createElementNS(SVGNS,tag)
  for(const k in attrs)e.setAttribute(k,attrs[k])
  parent?.append(e)
  return e
}

const settle=svg=>setTimeout(()=>svg.classList.add('done'),motion?2600:0)

function constellation(data,group,select){
  const box=$('.x-web',group), links=$('.x-links',group), stat=$('.x-webstat',group)
  let id=select.value, picked=null, armed=false, lastW=0
  const names=data.names
  function panel(key,items,web){
    picked=key
    all('.x-node',box).forEach(n=>n.setAttribute('aria-pressed',n.dataset.k===key))
    const centre=key===id, sorted=items.slice().sort((a,b)=>(a[1].y||9999)-(b[1].y||9999))
    const mc={}; for(const [,p] of items)mc[mk(p.method)]=(mc[mk(p.method)]||0)+1
    const ys=sorted.map(([,p])=>p.y).filter(y=>typeof y==='number')
    const lo=ys.length?Math.floor(Math.min(...ys)/50)*50:0, hi=ys.length?Math.max(lo+50,Math.ceil(Math.max(...ys)/50)*50):1
    const X=y=>6+288*(y-lo)/(hi-lo)
    const stack={}
    const dots=sorted.filter(([,p])=>typeof p.y==='number').map(([k,p])=>{
      const b=Math.round(X(p.y)/5.6); const n=stack[b]=(stack[b]||0)+1
      return `<a href="${esc(k)}.html"><circle class="m-${mk(p.method)}" cx="${X(p.y).toFixed(2)}" cy="${Math.max(3,47-n*5.6).toFixed(1)}" r="2.5"><title>${esc(p.title)} · ${p.y}</title></circle></a>`
    }).join('')
    const bar=MORDER.filter(m=>mc[m]).map(m=>`<i class="m-${m}" style="flex-grow:${mc[m]}" title="${esc(METHOD[m])}: ${mc[m]}"></i>`).join('')
    const leg=MORDER.filter(m=>mc[m]).map(m=>`<span><i class="m-${m}"></i>${esc(METHOD[m])} <b>${mc[m]}</b></span>`).join('')
    const sharedTxt=centre?`${items.length} credited write-up${items.length===1?'':'s'}`:`${items.length} write-up${items.length===1?'':'s'} shared with ${esc(names[id])}`
    links.innerHTML=`<div class="x-lhead"><span class="x-mono">${esc(initials(names[key]))}</span><div><a href="people/${esc(key)}.html">${esc(names[key])} ↗</a><small>${sharedTxt}</small></div></div>
      ${centre?'':`<button type="button" class="x-recentre">Centre the web on ${esc(names[key].split(/\s+/)[0])} →</button>`}
      <div class="x-mbar">${bar}</div><div class="x-mleg">${leg}</div>
      ${ys.length>1?`<svg class="x-years" viewBox="0 0 300 54" aria-label="By document date, ${lo} to ${hi}"><line x1="2" x2="298" y1="51" y2="51"/>${dots}</svg><div class="x-yax"><span>${lo}</span><span>${hi}</span></div>`:''}
      <div class="x-list">${sorted.map(([k,p])=>`<a href="${esc(k)}.html"><i class="m-${mk(p.method)}"></i><b>${p.y||'—'}</b> ${esc(p.title)}</a>`).join('')}</div>`
    $('.x-recentre',links)?.addEventListener('click',()=>{select.value=key;id=key;draw(true)})
  }
  function draw(walk=false){
    id=select.value
    const web=webOf(data,id), {top,works,cross}=web
    const W=Math.max(300,Math.round(box.clientWidth||640)), small=W<440, H=Math.round(small?Math.max(340,W*.95):Math.min(660,Math.max(480,W*.85)))
    lastW=W
    const rand=rng(hashOf(id))
    const nodes=layout(W,H,top,names,rand), cx=W/2, cy=H/2, max=top[0]?.[1].length||1
    const strongest=top[0]
    stat.innerHTML=`<b>${web.total}</b> collaborator${web.total===1?'':'s'} · <b>${works.length}</b> write-up${works.length===1?'':'s'}`+
      (strongest?` · strongest tie <b>${esc(names[strongest[0]])}</b> (${strongest[1].length})`:'')+(web.total>MAX?` · the ${MAX} closest shown`:'')
    const svg=el('svg',{viewBox:`0 0 ${W} ${H}`,class:'x-websvg'+(armed?'':' pre'),role:'img','aria-label':`${names[id]} and the ${top.length} people they share write-ups with`})
    const uid='w'+hashOf(id+W)
    const defs=el('defs',{},svg)
    defs.innerHTML=`<radialGradient id="${uid}c"><stop offset="0" stop-color="#fff6d8"/><stop offset=".45" stop-color="var(--gold)"/><stop offset="1" stop-color="var(--gold)" stop-opacity="0"/></radialGradient>
      <radialGradient id="${uid}n"><stop offset="0" stop-color="#e8f4ff"/><stop offset=".5" stop-color="#7fb4e6"/><stop offset="1" stop-color="#7fb4e6" stop-opacity="0"/></radialGradient>
      <filter id="${uid}g" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="3.2" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>`
    // the sky
    const sky=el('g',{class:'x-sky'},svg)
    for(let i=0;i<Math.round(W*H/2600);i++)
      el('circle',{cx:(rand()*W).toFixed(1),cy:(rand()*H).toFixed(1),r:(rand()*.9+.25).toFixed(2),style:`--tw:${(2+rand()*5).toFixed(1)}s;--td:${(-rand()*6).toFixed(1)}s`},sky)
    const rings=el('g',{class:'x-rings'},svg)
    ;[.36,.62,.9].forEach((k,i)=>el('ellipse',{cx,cy,rx:(W/2-40)*k,ry:(H/2-30)*k,style:`--rs:${90+i*50}s`},rings))
    // threads between collaborators
    const at=new Map(nodes.map(n=>[n.key,n]))
    const threads=el('g',{class:'x-threads'},svg)
    for(const [k,n] of cross){
      const [a,b]=k.split('|').map(q=>at.get(q)); if(!a||!b)continue
      const mx=(a.x+b.x)/2+(cy-(a.y+b.y)/2)*.18, my=(a.y+b.y)/2+((a.x+b.x)/2-cx)*.18
      el('path',{d:`M${a.x.toFixed(1)} ${a.y.toFixed(1)}Q${mx.toFixed(1)} ${my.toFixed(1)} ${b.x.toFixed(1)} ${b.y.toFixed(1)}`,'data-a':a.key,'data-b':b.key,'stroke-width':(.5+Math.log(1+n)*.55).toFixed(2)},threads)
    }
    // ties to the centre
    const ties=el('g',{class:'x-ties'},svg)
    nodes.forEach((n,i)=>{
      const dx=n.x-cx, dy=n.y-cy, bend=(i%2?1:-1)*.14
      const d=`M${cx} ${cy}Q${(cx+dx/2-dy*bend).toFixed(1)} ${(cy+dy/2+dx*bend).toFixed(1)} ${n.x.toFixed(1)} ${n.y.toFixed(1)}`
      const w=(1+Math.log(n.items.length)*1.25).toFixed(2), g=el('g',{class:'x-tie','data-k':n.key,style:`--d:${150+i*45}ms`},ties)
      const gid=`${uid}t${i}`
      const lg=el('linearGradient',{id:gid,gradientUnits:'userSpaceOnUse',x1:cx,y1:cy,x2:n.x.toFixed(1),y2:n.y.toFixed(1)},defs)
      lg.innerHTML=`<stop offset="0" stop-color="var(--gold)" stop-opacity=".9"/><stop offset="1" stop-color="#7fb4e6" stop-opacity="${(.35+.6*n.f).toFixed(2)}"/>`
      el('path',{d,class:'x-base',stroke:`url(#${gid})`,'stroke-width':w,pathLength:1},g)
      el('path',{d,class:'x-flow','stroke-width':Math.max(1.4,w*.7).toFixed(2),pathLength:100,style:`--fs:${(9-6*n.f).toFixed(1)}s`},g)
    })
    // the stars
    const stars=el('g',{class:'x-stars'},svg)
    nodes.forEach((n,i)=>{
      const g=el('g',{class:'x-node',tabindex:0,role:'button','data-k':n.key,'aria-pressed':'false','aria-label':`${names[n.key]}: ${n.items.length} shared`,
        transform:`translate(${n.x.toFixed(1)} ${n.y.toFixed(1)})`},stars)
      const inner=el('g',{class:'x-in',style:`--fx:${(cx-n.x).toFixed(1)}px;--fy:${(cy-n.y).toFixed(1)}px;--d:${250+i*55}ms`},g)
      el('circle',{r:(n.r*2.3).toFixed(1),class:'x-halo',fill:`url(#${uid}n)`,style:`opacity:${(.25+.45*n.f).toFixed(2)}`},inner)
      el('circle',{r:(n.r+4).toFixed(1),class:'x-ring'},inner)
      el('circle',{r:n.r.toFixed(1),class:'x-core'},inner)
      const t=el('text',{class:'x-ini',dy:'.35em'},inner); t.textContent=n.r>12?initials(names[n.key]):''
      const c=el('text',{class:'x-count',x:(n.r*.8).toFixed(1),y:(-n.r*.8).toFixed(1)},inner); c.textContent=n.items.length
    })
    const labs=el('g',{class:'x-labs','aria-hidden':'true'},svg)
    if(!small)nodes.forEach((n,i)=>{
      const g=el('g',{class:'x-lab','data-k':n.key,transform:`translate(${n.x.toFixed(1)} ${n.y.toFixed(1)})`},labs)
      const inner=el('g',{class:'x-in',style:`--fx:${(cx-n.x).toFixed(1)}px;--fy:${(cy-n.y).toFixed(1)}px;--d:${250+i*55}ms`},g)
      const l=el('text',{class:'x-name',y:(n.r+15).toFixed(1)},inner); l.textContent=names[n.key]
    })
    // the centre
    const C=el('g',{class:'x-node x-centre',tabindex:0,role:'button','data-k':id,'aria-pressed':'true','aria-label':`${names[id]}: ${works.length} write-ups`,transform:`translate(${cx} ${cy})`},svg)
    const R=small?24:34
    for(let k=0;k<3;k++)el('circle',{r:R,class:'x-pulse',style:`--pd:${k*1.2}s`},C)
    el('circle',{r:R*2.4,fill:`url(#${uid}c)`,class:'x-chalo'},C)
    el('circle',{r:R,class:'x-ccore',filter:`url(#${uid}g)`},C)
    const ci=el('text',{class:'x-cini',dy:'.36em'},C); ci.textContent=initials(names[id])
    if(!small){const cn=el('text',{class:'x-cname',y:R+22},C); cn.textContent=names[id]}
    box.replaceChildren(svg)
    // interaction
    const near=k=>{const s=new Set([k]);for(const [p] of cross){const [a,b]=p.split('|');if(a===k)s.add(b);if(b===k)s.add(a)}return s}
    const light=k=>{
      svg.classList.toggle('focus',!!k)
      if(!k){all('.on',svg).forEach(x=>x.classList.remove('on','near'));all('.near',svg).forEach(x=>x.classList.remove('near'));return}
      const ns=near(k)
      all('.x-node,.x-lab',svg).forEach(x=>{x.classList.toggle('on',x.dataset.k===k||x.dataset.k===id);x.classList.toggle('near',ns.has(x.dataset.k)&&x.dataset.k!==k)})
      all('.x-tie',svg).forEach(x=>x.classList.toggle('on',x.dataset.k===k||(k===id)))
      all('.x-threads path',svg).forEach(x=>x.classList.toggle('on',x.dataset.a===k||x.dataset.b===k))
    }
    all('.x-node',svg).forEach(g=>{
      const k=g.dataset.k, items=k===id?works:at.get(k).items
      g.onmouseenter=g.onfocus=()=>light(k)
      g.onmouseleave=g.onblur=()=>light(null)
      g.onclick=()=>panel(k,items,web)
      g.ondblclick=()=>{if(k!==id){select.value=k;draw(true)}}
      g.onkeydown=e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();g.onclick()}}
    })
    panel(id,works,web)
    if(armed||walk){requestAnimationFrame(()=>svg.classList.remove('pre'));svg.classList.add('go');settle(svg)}
  }
  select.onchange=()=>draw(true)
  return {start(){
    draw()
    const go=()=>{armed=true;const s=$('svg.x-websvg',box);if(!s)return;s.classList.add('go');requestAnimationFrame(()=>s.classList.remove('pre'));settle(s)}
    if(!motion||!('IntersectionObserver' in window))go()
    else{const io=new IntersectionObserver(es=>{if(es.some(x=>x.isIntersecting)){go();io.disconnect()}},{threshold:.2});io.observe(box)}
    let t;new ResizeObserver(()=>{clearTimeout(t);t=setTimeout(()=>{if(Math.abs((box.clientWidth||0)-lastW)>40){const k=picked;draw();}},180)}).observe(box)
  }}
}
