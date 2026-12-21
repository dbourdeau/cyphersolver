import {$,all,make,esc,collection,here,picks,picture,slug} from './common.js'

const launch=(file,fn)=>import(`./${file}.js`).then(m=>m[fn]()).catch(console.warn)
if($('.observatory')) launch('discovery','home')
else if($('#wq')) launch('discovery','gallery')
else if($('#cat') && window.CATDATA) launch('catalogue','workspace')
else if($('.agentbox') && /^(solve|further)\//.test(here)) launch('reader','dossier')
else if($('.filmlist')) launch('features','cinema')
else if(['support','sponsors'].includes(here)) launch('features','support')
else if($('.phero')||here==='contributors') launch('people','people')
else if($('#atlas')) launch('features','atlas')
else if($('.op-lead,.creveal,.ftext,.glance,.cipherstrip') && $('main')) {
  collection().then(data=>{
    if(data.pages[here]) launch('reader','article')
  }).catch(console.warn)
}

for(const menu of all('header.nav details.menu')){
  menu.addEventListener('toggle', async()=>{
    if(!menu.open || $('.x-menu',menu)) return
    const data=await collection()
    const k=picks[$('.wp',menu)?0:1]
    const panel=$('.panel',menu)
    if(panel && data.pages[k] && !$('.x-menu',menu)) panel.prepend(make('div','x-menu',
      `<a href="${k}.html">${picture(data,k)}<span><small class="x-cap">Editor's selection · ${data.pages[k].y}</small>${esc(data.pages[k].title)} ↗</span></a>`))
  })
}

const box=$('#search')
if(box && $('#sq')){
  const load=async()=>{
    const data=await collection()
    const facets=make('div','x-facets')
    const methods={na:'Not applicable',ct:'Ciphertext only',adjpt:'Adjacent plaintext',extpt:'External plaintext',extkey:'External key',known:'Known key',deciph:'Existing decipherment',notsolved:'Unsolved'}
    const getters={
      'People':(k,p)=>[...(p.people||[]),...(p.by||[]).map(id=>data.names[id])],
      'Place':(k,p)=>p.places||[],
      'Century':(k,p,e)=>{const y=p.y||Number(e?.y);return y>0?[Math.floor(y/100)+'00s']:[]},
      'Cipher':(k,p)=>[methods[p.method]||p.method,data.classes?.[k]&&'Class '+data.classes[k]],
      'Archive':k=>[data.labels[data.archives[k]]]
    }
    const filters=[]
    for(const [label,get] of Object.entries(getters)){
      const values=label==='Archive'?Object.values(data.labels):Object.entries(data.pages).flatMap(([k,p])=>get(k,p))
      if(label==='Cipher')for(const c of new Set(Object.values(data.classes||{})))values.push('Class '+c)
      const select=make('select','',`<option value="">${label}</option>`+[...new Set(values.filter(Boolean))].sort((a,b)=>a.localeCompare(b,undefined,{numeric:true})).map(s=>`<option>${esc(s)}</option>`).join(''))
      select.setAttribute('aria-label','Filter by '+label)
      select.onchange=()=>{
        const active=filters.filter(([el])=>el.value)
        box.acceptEntry=active.length?e=>{
          const k=slug(e.u)
          return active.every(([el,read])=>read(k,data.pages[k]||{},e).includes(el.value))
        }:null
        box.refreshResults()
      }
      filters.push([select,get])
      facets.append(select)
    }
    $('.sform',box).after(facets)
    box.decorateResult=(el,e)=>{
      const k=slug(e.u)
      if(data.art[k]) el.prepend(make('span','x-thumb',picture(data,k)))
    }
    box.refreshResults?.()
  }
  const watch=new MutationObserver(()=>{
    if(!box.hidden){ watch.disconnect(); load().catch(console.warn) }
  })
  watch.observe(box,{attributes:true,attributeFilter:['hidden']})
  if(!box.hidden){watch.disconnect(); load().catch(console.warn)}
}
