import {$,all,make,choices,slug,esc,collection,picture,engraving,motion} from './common.js'

export async function gallery(){
  const data=await collection(), list=$('#pages .wi')
  if(!list)return
  const rows=all('li[data-src=page]',list)
  if(!rows.length)return
  const selected=rows.find(r=>$('a',r)?.getAttribute('href')==='toledo1565.html')||rows.find(r=>data.art[slug($('a',r).href)])
  if(selected){
    const a=$('a',selected)
    const spot=make('a','x-feature',`${picture(data,slug(a.href))}<div><span class="x-cap">Featured discovery · ${esc($('.yr',a)?.textContent)}</span>
      <strong>${esc($('.t',a)?.textContent)}</strong><p>${esc($('.b',a)?.textContent)}</p><span>Read the letter →</span></div>`)
    spot.href=a.href
    $('.cfilters').before(spot)
  }
  const groups=new Map()
  const watch=new IntersectionObserver(entries=>{
    for(const {target,isIntersecting} of entries)if(isIntersecting){
      const key=slug($('a',target).href)
      const media=make('div','x-cover',picture(data,key))
      $('a',target).prepend(media)
      watch.unobserve(target)
    }
  },{rootMargin:'600px'})
  rows.forEach(row=>{
    const p=data.pages[slug($('a',row).href)]
    const label=p?.y?Math.floor(p.y/100)+'00s':'Undated'
    if(!groups.has(label)){
      const div=make('li','x-divider')
      row.before(div)
      groups.set(label,{div,items:[]})
    }
    groups.get(label).items.push(row)
    watch.observe(row)
  })
  function refresh(){
    for(const [label,{div,items}] of groups){
      const visible=items.filter(el=>!el.hidden)
      if(div.hidden!==!visible.length)div.hidden=!visible.length
      div.innerHTML=`${label} <span class="x-cap">${visible.length} ${visible.length===1?'record':'records'}</span>`
    }
    const feature=$('.x-feature')
    if(feature)feature.hidden=selected.hidden||!!$('#wq').value
  }
  new MutationObserver(refresh).observe(list,{attributes:true,subtree:true,attributeFilter:['hidden']})
  const tool=make('div','x-toolbar','<span class="x-cap">Exhibition view</span>')
  tool.append(choices(['Gallery','Compact'],(_,i)=>list.classList.toggle('x-gallery',!i),'Write-up layout'))
  $('.cfilters').after(tool)
  list.classList.add('x-gallery','x-index')
  refresh()
}

export async function home(){
  const data=await collection()
  const featured=$('.cards.featured')
  featured?.classList.add('x-editorial')
  const cover=$('.x-editorial .card:first-child img.thumb')
  if(cover)cover.sizes='(min-width:950px) 88vw, 95vw'
  for(const a of all('.featured a.card'))if(!$('img',a))a.prepend(make('span','x-cover',picture(data,slug(a.href))))
  for(const row of all('.findings li')){
    const a=$('a',row)
    if(!$('.fth',row)&&a)row.prepend(make('span','fth x-mini',picture(data,slug(a.href))))
  }
  const board=$('.homeboard .lboard')
  if(board){
    const podium=make('div','x-podium')
    all('tbody tr',board).slice(0,3).forEach((tr,i)=>{
      const a=$('.who a',tr)
      if(!a)return
      podium.insertAdjacentHTML('beforeend',`<a href="${esc(a.href)}"><small class="x-cap">Rank 0${i+1}</small>${esc(a.textContent)}<b>${esc(tr.cells[2].textContent)} targets</b></a>`)
    })
    board.parentNode.before(podium)
  }
  $('footer')?.prepend(make('div','x-colophon',engraving('Cyphersolver')))
  if(motion && 'IntersectionObserver' in window){
    const appear=new IntersectionObserver(rows=>{
      for(const row of rows)if(row.isIntersecting){
        row.target.animate([{opacity:.4,transform:'translateY(15px)'},{opacity:1,transform:'none'}],{duration:620,easing:'ease-out'})
        appear.unobserve(row.target)
      }
    })
    all('main>h2,main>section,.featured .card').forEach(e=>appear.observe(e))
  }
}
