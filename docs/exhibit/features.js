import {$,all,make,esc,modal,collection,slug,here,picture,cards,picks,motion,engraving} from './common.js'

export async function cinema(){
  const theater=modal('Film theatre','x-theater')
  const data=await collection()
  for(const [i,film] of all('.filmlist .film').entries()){
    const video=$('video',film)
    if(!video)continue
    const frame=make('div','x-screen')
    video.before(frame)
    frame.append(video)
    const tools=make('div','x-filmtools',`<span class="x-cap">Film ${String(i+1).padStart(2,'0')}</span><button class="x-button">Theatre mode ↗</button>`)
    frame.after(tools)
    if(i===0&&video.poster){
      const play=make('button','x-poster',`<img alt="" src="${esc(video.poster)}"><span>▶ &nbsp; Watch the featured film</span>`)
      play.onclick=()=>$('button',tools).click()
      $('.hero').append(play)
    }
    let preview=false, delay
    function cancel(){
      clearTimeout(delay)
      if(!preview)return
      preview=false
      video.pause()
      video.currentTime=0
      video.muted=false
    }
    if(motion&&matchMedia('(hover:hover)').matches&&!navigator.connection?.saveData){
      video.onpointerenter=()=>{
        if(!video.paused||video.currentTime||video.muted)return
        delay=setTimeout(()=>{
          if(!video.paused||video.currentTime)return
          preview=true
          video.muted=true
          video.play().catch(cancel)
          delay=setTimeout(cancel,7500)
        },380)
      }
      video.onpointerleave=cancel
      video.onpointerdown=()=>{clearTimeout(delay);if(preview){preview=false;video.muted=false;video.currentTime=0}}
      video.onvolumechange=()=>{if(!video.muted)preview=false}
    }
    $('button',tools).onclick=()=>{
      cancel()
      const t=video.currentTime, muted=video.muted
      video.pause()
      const player=video.cloneNode(true)
      player.muted=muted
      theater.append(player)
      theater.onclose=()=>{
        player.pause()
        if(player.currentTime)video.currentTime=player.currentTime
        player.remove()
      }
      theater.showModal()
      player.currentTime=t
      player.play().catch(()=>{})
    }
    const link=$('.flinks a',film)
    if(link){
      const k=slug(link.href)
      if(data.art[k])link.prepend(make('span','x-thumb',picture(data,k)))
    }
  }
}

export async function support(){
  const data=await collection()
  const pages=Object.values(data.pages)
  const stats=make('div','x-stats')
  for(const [n,label] of [[data.writeups||pages.length,'Write-ups'],[Object.keys(data.names).length,'Contributors'],[new Set(pages.flatMap(p=>p.places||[])).size,'Places in the atlas']]){
    stats.append(make('div','',`<strong>${n.toLocaleString('en-US')}</strong>${label}`))
  }
  if ($('.hero-fund')) {
    $('#attempts').before(stats)
    $('main').append(cards(data,picks,'Explore the work'))
    return
  }
  $('.hero').append(stats)
  const stack=make('div','x-folios')
  stack.setAttribute('aria-hidden','true')
  for(const k of ['armstrong','siena12','toledo1565'])if(data.art[k])stack.insertAdjacentHTML('beforeend',picture(data,k))
  $('.hero').append(stack)
  const levels=$('#logo + p')
  if(levels){
    const tiers=make('div','x-tiers')
    for(const b of all('b',levels)){
      const price=b.nextSibling?.textContent.split(/[·.]/)[0].trim()
      if(!price)continue
      const link=make('a','',`${engraving(b.textContent)}<span class="x-cap">${esc(b.textContent)}</span><strong>${esc(price)}</strong>See benefits ↗`)
      link.href='sponsors.html#tiers'
      tiers.append(link)
    }
    if(tiers.children.length===4){
      levels.before(tiers)
      const last=$('b:last-of-type',levels).nextSibling
      last.textContent=last.textContent.slice(last.textContent.indexOf('.')+1)
      while(levels.firstChild!==last)levels.firstChild.remove()
    }
  }
  all('.tiercard').forEach((el,i)=>el.prepend(make('div','x-ribbon',engraving('sponsor'+i))))
  $('main').append(cards(data,picks,'Explore the work'))
}

export async function atlas(){
  const wrap=$('#map')
  const control=make('div','x-toolbar','<span class="x-cap">Correspondence · historical routes</span><button class="x-button">Full screen ↗</button>')
  wrap.prepend(control)
  const expand=$('button',control)
  function fallback(open){
    wrap.classList.toggle('x-full',open)
    expand.textContent=open?'Exit full screen ×':'Full screen ↗'
    dispatchEvent(new Event('resize'))
  }
  expand.onclick=async()=>{
    if(document.fullscreenElement)return document.exitFullscreen()
    if(wrap.classList.contains('x-full'))return fallback(false)
    try{await wrap.requestFullscreen()}catch{fallback(true)}
  }
  document.addEventListener('fullscreenchange',()=>fallback(!!document.fullscreenElement))
  document.addEventListener('keydown',e=>{
    if(e.key==='Escape' && !document.fullscreenElement&&wrap.classList.contains('x-full'))fallback(false)
  })
  const data=await collection()
  const sheet=$('#asheet')
  const map=$('#atlas')
  const floating=make('a','x-float')
  floating.hidden=true
  map.append(floating)
  let hide, last=0
  map.addEventListener('atlas-letter',({detail:k})=>{
    if(!data.art[k]||!data.pages[k]||performance.now()-last<2500)return
    last=performance.now()
    floating.href=k+'.html'
    floating.innerHTML=picture(data,k)+'<span>'+esc(data.pages[k].title)+'</span>'
    floating.hidden=false
    clearTimeout(hide)
    hide=setTimeout(()=>floating.hidden=true,3800)
  })
  const update=()=>{
    const link=$('.a-go a',sheet)
    if(!link||$('.x-letter',sheet))return
    const k=slug(link.href)
    if(!data.art[k])return
    const preview=make('a','x-letter',picture(data,k))
    preview.href=link.href
    preview.setAttribute('aria-label','Open the full study')
    $('.a-letter h3',sheet)?.after(preview)
  }
  new MutationObserver(update).observe(sheet,{childList:true,subtree:true})
  update()
}
