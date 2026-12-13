export const $ = (s, root=document)=>root.querySelector(s)
export const all = (s, root=document)=>[...root.querySelectorAll(s)]
export const make = (tag, cls='', html='')=>{
  const el=document.createElement(tag)
  el.className=cls
  el.innerHTML=html
  return el
}
export const esc = s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]))
export const motion = !matchMedia('(prefers-reduced-motion: reduce)').matches
export const slug = href=>new URL(href,document.baseURI).pathname.split('/').slice(1).join('/').replace(/\.html$/,'')
export const here = slug(location.href)
export async function json(url){
  const r=await fetch(url)
  if(!r.ok) throw Error(url)
  return r.json()
}
let index
export const collection = ()=> index??=json(new URL('collection.json',import.meta.url))
export function choices(labels, change, name){
  const bar=make('div','x-switch')
  bar.setAttribute('role','group')
  bar.setAttribute('aria-label',name)
  labels.forEach((label,i)=>{
    const btn=make('button','',esc(label))
    btn.type='button'
    btn.setAttribute('aria-pressed',i===0)
    btn.onclick=()=>{
      for(const b of bar.children) b.setAttribute('aria-pressed',b===btn)
      change(label,i)
    }
    bar.append(btn)
  })
  return bar
}
// Guilloché line engraving with a unique geometry per record. Decorative only.
export function engraving(key){
  const seed=Array.from(key).reduce((n,c)=>(31*n+c.charCodeAt(0))>>>0,17)
  const n=5+seed%12, w=(seed>>6)&7
  const path=Array.from({length:n*24+1},(_,i)=>{
    const t=i*Math.PI/(n*12), r=65+(13+w)*Math.cos(n*t)
    return (i?'L':'M')+(r*Math.cos(t)).toFixed(1)+' '+(r*Math.sin(t)).toFixed(1)
  }).join('')
  const id='gu'+seed+'-'+(++serial)
  return `<svg aria-hidden="true" class="x-etch" viewBox="0 0 360 180" preserveAspectRatio="xMidYMid slice" style="--tint:${[196,168,218,22,256][seed%5]}">
    <defs><path id="${id}" d="${path}Z"/></defs>
    <g fill="none" stroke="currentColor" stroke-width=".75" transform="translate(180 90) rotate(${seed%360})">
    ${[0,114,-114].map((x,i)=>`<g transform="translate(${x} 0)" opacity="${i?.43:1}">${Array.from({length:13},(_,j)=>`<use href="${esc(location.pathname+location.search)}#${id}" transform="rotate(${j*19/n}) scale(${1-j*.028})"/>`).join('')}<circle r="89"/><circle r="28"/><circle r="25"/></g>`).join('')}</g></svg>`
}
let serial=0
export function picture(data,key){
  return data.art[key]?`<img loading="lazy" decoding="async" alt="" src="${esc(data.art[key])}">`:engraving(key)
}
export function cards(data,keys,label='Explore further'){
  const items=keys.filter(k=>data.pages[k])
  return make('section','x-related',`<span class="x-cap">${esc(label)}</span><div>${items.map(k=>{
    const p=data.pages[k]
    return `<a href="${esc(k)}.html">${picture(data,k)}<small>${p.y||'Undated'}</small>${esc(p.title)}</a>`
  }).join('')}</div>`)
}
export const picks=['toledo1565','qaysarani1350','armstrong']
export function modal(title,cls){
  const dialog=make('dialog',cls,'<button type="button" class="x-button x-close" aria-label="Close">Close ×</button>')
  dialog.setAttribute('aria-label',title)
  document.body.append(dialog)
  $('.x-close',dialog).onclick=()=>dialog.close()
  dialog.onclick=e=>{if(e.target===dialog && e.clientX<dialog.getBoundingClientRect().left) dialog.close()}
  return dialog
}
