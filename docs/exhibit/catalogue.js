import {$,all,esc,make,modal,choices,engraving} from './common.js'

const image=e=>e.g?`<img loading="lazy" alt="" src="${esc(e.g[0])}">`:engraving(String(e.id))
const title=e=>`<span class="x-cap">№ ${e.id}  ·  ${esc(e.yl||e.y||'Undated')}</span><strong>${esc(e.t)}</strong>`
const rating=e=>e.df?`<span class="x-difficulty">Difficulty <span class="x-scale">${Array.from({length:5},(_,i)=>`<i class="${i<e.df?'on':''}"></i>`).join('')}</span> ${e.df}/5</span>`:''
export function workspace(){
  const data=window.CATDATA
  const index=new Map(data.entries.map(e=>[String(e.id),e]))
  const table=$('#tw'), rows=$('#cat tbody'), bar=$('#cbar')
  if(!rows||!bar)return
  const sheet=modal('Cipher preview','x-drawer')
  function inspect(e,random=false){
    $('article',sheet)?.remove()
    sheet.classList.toggle('x-dealt',random)
    const page=make('article','',`<div class="x-cover">${image(e)}</div>
      ${random?'<div class="x-cap">Your draw · available online</div>':''}${title(e)}
      ${rating(e)}<p>${esc(e.w)}</p>
      <span class="x-cap">Source</span><p>${esc(e.s)}</p>
      ${e.c && data.cls[e.c]?`<span class="x-cap">Class ${esc(e.c)}</span><p>${esc(data.cls[e.c])}</p>`:''}
      <a class="x-button x-primary" href="${esc(e.h||'solve/'+e.id+'.html')}">Open case file →</a>`)
    if(random){
      const again=make('button','x-button','Draw another')
      again.onclick=deal
      page.append(again)
    }
    sheet.append(page)
    if(!sheet.open)sheet.showModal()
    sheet.scrollTop=0
  }
  function deal(){
    const available=data.entries.filter(e=>e.f.status==='new'&&e.f.access.some(a=>['online','workable'].includes(a)))
    if(available.length)inspect(available[Math.floor(Math.random()*available.length)],true)
  }
  $('#deal')?.addEventListener('click',ev=>{ev.preventDefault();ev.stopImmediatePropagation();deal()},true)
  const gallery=make('div','x-grid')
  const toolbar=make('div','x-toolbar')
  const map=$('.amap-wrap')
  const placeholder=document.createComment('archive locations')
  map?.before(placeholder)
  const sidebar=make('button','x-button x-filters','☷  Filters')
  sidebar.setAttribute('aria-expanded','false')
  sidebar.onclick=()=>sidebar.setAttribute('aria-expanded',bar.classList.toggle('x-sidebar'))
  const buttons=choices(['Table','Gallery','Map'],(_,i)=>{
    if(i===2 && map){
      gallery.after(map)
      map.classList.add('x-map')
      dispatchEvent(new Event('resize'))
    }else if(map){
      placeholder.after(map)
      map.classList.remove('x-map')
    }
    render()
  },'Catalogue view')
  const draw=make('button','x-button','Deal me a cipher')
  draw.onclick=deal
  toolbar.append(buttons,sidebar,draw)
  $('#tl').before(toolbar)
  table.before(gallery)
  const more=$('#more')
  const results=make('div','x-results')
  bar.after(results)
  results.append(gallery,table,more)
  const observer=new IntersectionObserver(entries=>{
    for(const {target,isIntersecting} of entries)if(isIntersecting){
      const e=index.get(target.dataset.key)
      target.innerHTML=`<div class="x-cover">${image(e)}</div>${title(e)}${rating(e)}`
      observer.unobserve(target)
    }
  },{rootMargin:'500px'})
  function render(){
    observer.disconnect()
    const mode=$('[aria-pressed=true]',buttons).textContent
    const gone=table.hidden
    buttons.hidden=gone
    if(gone && mode==='Map'){buttons.firstChild.click();return}
    const items=all('tr[data-id]',rows)
    table.classList.toggle('x-off',mode!=='Table'&&!!items.length)
    gallery.hidden=gone||mode!=='Gallery'||!items.length
    more.classList.toggle('x-off',mode==='Map')
    gallery.replaceChildren()
    for(const tr of items){
      const e=index.get(tr.dataset.id)
      if(!e)continue
      if(!$('.x-quick',tr)){
        const preview=make('button','x-quick','Preview ↗')
        preview.setAttribute('aria-label','Preview cipher '+e.id)
        preview.onclick=ev=>{ev.stopPropagation();inspect(e)}
        $('.item',tr)?.append(preview)
      }
      if(!gallery.hidden){
        const btn=make('button','x-tile')
        btn.dataset.key=e.id
        btn.setAttribute('aria-label',e.t)
        btn.onclick=()=>inspect(e)
        gallery.append(btn)
        observer.observe(btn)
      }
    }
  }
  new MutationObserver(render).observe(rows,{childList:true})
  new MutationObserver(render).observe(table,{attributes:true,attributeFilter:['hidden']})
  render()
}
