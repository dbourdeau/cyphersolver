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
  const place=profile?$('.prank')||$('.pid'):$('.hero')
  if(place){
    const emblem=make('div','x-medal',engraving('ledger'))
    emblem.setAttribute('aria-hidden','true')
    place.prepend(emblem)
    medal(emblem).catch(console.warn)
  }
  const group=make('section','x-network',`<div class="x-cap">Shared write-ups</div><select aria-label="Contributor"></select><div class="x-orbit"></div><div class="x-links"></div>`)
  const select=$('select',group), orbit=$('.x-orbit',group), links=$('.x-links',group)
  const people=Object.entries(data.names).sort((a,b)=>a[1].localeCompare(b[1]))
  for(const [id,name] of people)select.add(new Option(name,id))
  select.value=profile?here.split('/')[1]:'dudout'
  if(!select.value)select.selectedIndex=0
  const initial=select.value
  function redraw(){
    const id=select.value
    const works=Object.entries(data.pages).filter(([,p])=>p.by?.includes(id))
    const credits=new Map()
    for(const entry of works)for(const person of entry[1].by){
      if(person===id||!data.names[person])continue
      if(!credits.has(person))credits.set(person,[])
      credits.get(person).push(entry)
    }
    const top=[...credits].sort((a,b)=>b[1].length-a[1].length).slice(0,8)
    orbit.replaceChildren()
    const choose=(key,items)=>{
      const sorted=items.slice().sort((a,b)=>(a[1].y||0)-(b[1].y||0))
      links.innerHTML=`<a href="people/${esc(key)}.html">${esc(data.names[key])} ↗</a><small>${items.length} ${key===id?'credited':'shared'} write-ups · by document date</small><div>${sorted.map(([k,p])=>`<a href="${esc(k)}.html"><b>${p.y||'—'}</b> ${esc(p.title)}</a>`).join('')}</div>`
    }
    const points=[]
    ;[[id,works],...top].forEach(([key,items],i)=>{
      const a=(i-1)*2*Math.PI/top.length
      const x=i?50+37*Math.cos(a):50,y=i?50+39*Math.sin(a):50
      const btn=make('button','',esc(data.names[key]))
      btn.setAttribute('aria-label',data.names[key])
      btn.title=data.names[key]
      btn.dataset.short=data.names[key].split(/\s+/).map(n=>n[0]).slice(0,3).join('')
      btn.style.cssText=`left:${x}%;top:${y}%`
      btn.onclick=()=>{
        all('button',orbit).forEach(b=>b.setAttribute('aria-pressed',b===btn))
        choose(key,items)
      }
      orbit.append(btn)
      if(!i)btn.click()
      else points.push(`<path d="M50 50L${x} ${y}" vector-effect="non-scaling-stroke" stroke-width="${1+Math.log(items.length)}"/>`)
    })
    orbit.insertAdjacentHTML('afterbegin',`<svg aria-hidden="true" viewBox="0 0 100 100" preserveAspectRatio="none">${points.join('')}</svg>`)
  }
  select.onchange=redraw
  redraw()
  if(profile){
    if(!Object.values(data.pages).some(p=>p.by?.includes(initial)))return
    $('#work')?.after(group)
  }else $('#who')?.before(group)
}
