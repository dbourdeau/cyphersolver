import {$,all,make,collection,here,esc,choices,cards,json,motion,engraving} from './common.js'

function chapters(){
  const headings=all('main>h2')
  if(!headings.length)return
  const nav=make('nav','x-chapters','<progress max="1" value="0" aria-label="Reading progress"></progress><span class="x-cap">Chapters</span><select aria-label="Jump to chapter"></select><output></output>')
  const list=$('select',nav)
  headings.forEach((e,i)=>{
    if(!e.id)e.id='section-'+(i+1)
    const name=e.cloneNode(true)
    all('.hlink',name).forEach(a=>a.remove())
    list.add(new Option(name.textContent.trim(),e.id))
  })
  list.onchange=()=>$('#'+CSS.escape(list.value)).scrollIntoView({behavior:motion?'smooth':'instant'})
  const update=()=>{
    const pct=Math.min(1,Math.max(0,scrollY/Math.max(1,document.documentElement.scrollHeight-innerHeight)))
    $('progress',nav).value=pct
    $('output',nav).textContent=Math.round(pct*100)+'%'
    if(document.activeElement!==list)list.selectedIndex=Math.max(0,headings.findLastIndex(h=>h.getBoundingClientRect().top<innerHeight*.36))
  }
  $('main').prepend(nav)
  addEventListener('scroll',update,{passive:true})
  update()
}

async function reader(page){
  const reveal=$('.creveal[data-src]')
  const [lines,dec]=await Promise.all([
    page.lines && json('zoom/'+page.lines).catch(()=>null),
    reveal && json(reveal.dataset.src).catch(()=>null)
  ])
  const full=all('details.ftext')
  const text=label=>full.filter(d=>$( 'summary',d)?.textContent.trim()===label && $('pre',d))
  const lead=$('.op-fig img')||$('main figure img')
  const src=lines?.image||lead?.getAttribute('src')
  const views=[]
  // the opening shows the page and the reading room lets it be studied: a third copy of it in the text gives its caption to the room
  const copy=src&&all('main figure').find(f=>all('img',f).length===1&&$('img',f).getAttribute('src')===src&&!f.closest('.creveal'))
  if(src)views.push('Original')
  if(dec?.tokens?.length||lines||text('Transcription').length)views.push('Ciphertext')
  if(dec?.tokens?.length||text('Decryption').length||lines?.lines.some(l=>l.gloss))views.push('Plaintext')
  if(text('Translation').length)views.push('Translation')
  if(views.length<2)return
  const caption=copy&&$('figcaption',copy)?.innerHTML
  if(copy){
    if(copy.id)copy.replaceWith(Object.assign(make('span'),{id:copy.id}))
    else copy.remove()
  }
  const block=make('section','x-reader',`<div class="x-rhead"><span class="x-cap">Reading room</span></div><div class="x-stage"></div>`)
  block.id='reading-room'
  const jump=make('a','x-button x-primary','Open the reading room ↓')
  jump.href='#reading-room'
  const actions=$('.hero .readjump')
  if(actions)actions.prepend(jump)
  else $('.hero h1')?.after(jump)
  const stage=$('.x-stage',block)
  let timer
  function show(mode){
    clearInterval(timer)
    stage.replaceChildren()
    let followLine
    if(mode==='Original'||(mode==='Ciphertext'&&lines)){
      const frame=make('div','x-scan',`<div><img src="${esc(src)}" alt="${esc(lead?.alt||page.title)}"></div>`)
      const board=frame.firstElementChild
      stage.append(frame)
      if(lines){
        const legend=make('div','x-lines')
        stage.append(legend)
        const choose=i=>{
          const row=lines.lines[i]
          for(const [j,b] of all('button',board).entries())b.setAttribute('aria-pressed',j===i)
          legend.innerHTML=`<span class="x-cap">Line ${i+1} / ${lines.lines.length}</span><p dir="auto">${esc(row.text)}</p>${row.gloss?`<p dir="auto">${esc(row.gloss)}</p>`:''}`
        }
        lines.lines.forEach(({x,y,w,h},i)=>{
          const b=make('button','')
          b.style.cssText=`left:${x*100}%;top:${y*100}%;width:${w*100}%;height:${h*100}%`
          b.setAttribute('aria-label','Read line '+(i+1))
          b.onclick=b.onpointerenter=b.onfocus=()=>choose(i)
          board.append(b)
        })
        choose(0)
        // Match complete, transcribed lines in sequence. Never infer a glyph
        // position by dividing a manuscript's width into equal columns.
        if(dec?.tokens?.length){
          const clean=s=>(s||'').replace(/\s/g,'')
          const offsets=[]
          let source=''
          for(const token of dec.tokens){
            offsets.push(source.length)
            source+=clean(token.g||token.p)
          }
          let cursor=0,active=-1
          const matches=lines.lines.map(row=>{
            const sample=clean(row.text).replace(/-$/,'')
            const start=sample.length>=10?source.indexOf(sample,cursor):-1
            if(start<0)return null
            cursor=start+sample.length
            return {start,end:cursor}
          })
          if(matches.some(Boolean))followLine=pos=>{
            const index=matches.findIndex(m=>m&&offsets[pos]>=m.start&&offsets[pos]<m.end)
            if(index===active)return
            active=index
            if(index>=0)choose(index)
            else{
              for(const b of all('button',board))b.setAttribute('aria-pressed','false')
              legend.textContent='The text continues beyond the highlighted excerpt.'
            }
          }
        }
      }
      if(mode==='Original'){
        if(caption)stage.append(make('small','',caption))
        return
      }
    }
    if(dec?.tokens?.length && mode!=='Translation'){
      const start=mode==='Ciphertext'?0:dec.tokens.length
      const tool=make('div','x-play',`<button type="button" class="x-button">▶ Decipher</button><input aria-label="Reveal symbols" type="range" min="0" max="${dec.tokens.length}" value="${start}"><output></output>`)
      const passage=make('div','x-transcript')
      passage.dir='auto'
      const range=$('input',tool), btn=$('button',tool)
      const spans=dec.tokens.map(t=>{
        const s=make('span')
        passage.append(s)
        s.title=[t.g,t.p].filter(Boolean).join(' → ')
        return s
      })
      // Word breaks follow cipher-reveal.js: "w" marks the first token of a word, and a clear phrase stands alone.
      const toks=dec.tokens, glyphs=toks.filter(t=>t.g)
      const phrase=t=>t.cls==='plain'&&!t.g&&[...String(t.p??'').trim()].length>1
      const marked=toks.filter(t=>t.w).length*12>=glyphs.length
      const vals=glyphs.filter(t=>t.cls!=='null'&&String(t.p??'').trim())
      const perGroup=!marked&&vals.reduce((a,t)=>a+[...String(t.p)].length,0)/Math.max(1,vals.length)>=3.5
      // Where single clear letters sit inside cipher words (g-e-h-e), clear text is part of the word and only "w" breaks.
      const mixed=toks.filter(t=>t.cls==='plain'&&!t.g&&!t.w&&/^\p{L}$/u.test(String(t.p??'').trim())).length>=3
      const gap=toks.map((t,i)=>i>0&&!/\s$/.test(String(toks[i-1].p??''))&&!/^\s/.test(String(t.p??''))&&((!mixed&&(phrase(t)||phrase(toks[i-1])))||((marked||perGroup)&&(t.w||perGroup))))
      // Signs longer than one character (IV, 10, 108) are set apart, or a run of them cannot be told apart.
      const wide=glyphs.filter(t=>[...t.g].length>1).length*5>=glyphs.length
      passage.classList.toggle('x-wide',wide)
      let last=-1
      function draw(){
        const pos=+range.value
        for(let i=Math.max(0,Math.min(pos,last));i<(last<0?spans.length:Math.max(pos,last));i++){
          const t=dec.tokens[i]
          spans[i].textContent=(gap[i]?' ':'')+(i<pos?(t.p??t.g):(t.g||t.p||''))
          spans[i].className=[t.g&&(i<pos?'x-resolved':'x-sign'),gap[i]&&'x-gap'].filter(Boolean).join(' ')
        }
        last=pos
        followLine?.(Math.max(0,pos-1))
        $('output',tool).textContent= Math.round(100*pos/spans.length)+'%'
      }
      const stop=()=>{clearInterval(timer);timer=null;btn.textContent='▶ Decipher'}
      range.oninput=()=>{stop();draw()}
      btn.onclick=()=>{
        if(timer)return stop()
        if(+range.value===spans.length)range.value=0
        btn.textContent='Ⅱ Pause'
        timer=setInterval(()=>{
          range.value=+range.value+1
          draw()
          if(+range.value===spans.length)stop()
        },Math.min(145,Math.max(32,16000/spans.length)))
      }
      stage.append(tool,passage,make('small','',esc(dec.caption||dec.title)))
      draw()
    }else if(mode==='Plaintext'&&lines?.lines.some(l=>l.gloss)){
      stage.append(make('div','x-transcript',lines.lines.map(l=>esc(l.gloss||l.text)).join('<br>')))
    }
    const docs=text(({Translation:'Translation',Plaintext:'Decryption',Ciphertext:'Transcription'})[mode])
    if(docs.length){
      const panel=make('div','x-docs')
      const select=make('select')
      select.setAttribute('aria-label','Choose source text')
      const copy=make('div','x-transcript')
      copy.dir='auto'
      docs.forEach((doc,i)=>select.add(new Option((i+1)+' · '+($('a',doc)?.textContent.trim()||mode),i)))
      select.onchange=()=>{copy.textContent=$('pre',docs[select.selectedIndex]).textContent;copy.scrollTop=0}
      if(docs.length>1)panel.append(select)
      panel.append(copy)
      select.onchange()
      if(dec && mode!=='Translation'){
        const details=make('details','','<summary>Read the full text</summary>')
        details.append(panel)
        stage.append(details)
      }else stage.append(panel)
    }
  }
  $('.x-rhead',block).append(choices(views,mode=>{timer&&clearInterval(timer);timer=null;show(mode)},'Reading layer'))
  show(views[0])
  const first=$('main>.glance')||$('main>.toc')||$('.x-chapters')
  first.after(block)
  if(location.hash==='#reading-room')block.scrollIntoView({behavior:'instant'})
}

export async function article(){
  const data=await collection(), p=data.pages[here], hero=$('.hero')
  if(!p||!hero)return
  document.body.classList.add('x-article')
  const map=$('.mapsnip')
  if(map){
    const btn=make('button','x-button','Inspect route ↗')
    btn.setAttribute('aria-expanded','false')
    btn.onclick=()=>{
      const open=map.classList.toggle('x-open')
      btn.setAttribute('aria-expanded',open)
      btn.textContent=open?'Reduce map ↙':'Inspect route ↗'
    }
    map.prepend(btn)
  }
  chapters()
  const scores=Object.entries(data.pages).filter(([k])=>k!==here).map(([k,v])=>{
    const overlap=field=>(v[field]||[]).filter(x=>p[field]?.includes(x)).length
    const score=overlap('people')*10+overlap('places')*5+Number(!!p.method&&v.method===p.method)*3+Math.max(0,2-Math.abs((p.y||0)-(v.y||0))/25)
    return [k,score]
  }).filter(([,s])=>s>0).sort((a,b)=>b[1]-a[1])
  if(scores.length)$('main').append(cards(data,scores.slice(0,3).map(([k])=>k),'Related discoveries'))
  await reader(p)
}

export async function dossier(){
  const main=$('main'), agent=$('.agentbox')
  const heading=all('main>h2').find(h=>h.compareDocumentPosition(agent)&Node.DOCUMENT_POSITION_FOLLOWING && /agent/i.test(h.textContent))
  if(!heading||agent.parentElement!==main)return
  document.body.classList.add('x-case')
  const prompt=make('details','x-brief','<summary>Start working on this cipher <small>Agent instructions &amp; source links</small></summary>')
  heading.before(prompt)
  while(prompt.nextElementSibling && prompt.nextElementSibling!==agent)prompt.append(prompt.nextElementSibling)
  prompt.append(agent)
  const scores=all('main dl.facts dt').filter(n=>/of 5/.test(n.nextElementSibling?.textContent))
  scores.forEach(dt=>{
    const value=dt.nextElementSibling
    const number=Number(value.textContent.match(/(\d)\s+of 5/)?.[1])
    if(number)value.prepend(make('span','x-scale',Array.from({length:5},(_,i)=>`<i class="${i<number?'on':''}"></i>`).join('')))
  })
  const facts=$('.hero .facts')
  if(facts){
    const wrap=make('details','x-facts','<summary>Document details &amp; provenance</summary>')
    facts.before(wrap)
    wrap.append(facts)
  }
  for(const p of all('main>p'))if(/^(Check first|Outcome so far|Status and prior art)/i.test(p.textContent.trim()))p.classList.add('x-evidence')
  const data=await collection()
  $('.hero h1')?.before(make('div','x-caseart',data.art[here]?`<img alt="" src="${esc(data.art[here])}">`:engraving(here)))
  if(location.hash==='#agent')prompt.open=true
}
