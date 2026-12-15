// Two different scales of motion: a distant hand-written star atlas and
// individual symbols travelling to the title and out of the inscription.
export function atmosphere(chart,dust,fragment){
  const host=chart.closest('.observatory'), wheel=host.querySelector('.wheel');
  const heading=host.querySelector('h1'), reading=fragment.querySelector('output');
  const air=dust.getContext('2d');
  const field=document.createElement('canvas');
  field.className='type-field';
  field.setAttribute('aria-hidden','true');
  host.append(field);
  const ctx=field.getContext('2d');
  const tau=2*Math.PI, clamp=x=>Math.max(0,Math.min(1,x));
  let width,height,cx,cy,radius,title=[],spark=[],burst=-10,last=0,previous=0;
  const ink=document.createElement('canvas'), brush=ink.getContext('2d');
  ink.className='ink-field';
  ink.setAttribute('aria-hidden','true');
  let seed=17;
  const rand=()=>((seed=seed*16807%2147483647)/2147483647);
  const glyphs='ΩΔϟ☉✶♄☽♃123456789ϡΦχλ♁';
  const constellations=Array.from({length:9},(_,k)=>{
    let a=k*tau/9,r=1.38+rand()*.45;
    return Array.from({length:6},()=>{
      a+=rand()*.13;
      r+=(rand()-.5)*.38;
      return [r*Math.cos(a),r*Math.sin(a),rand()];
    });
  });
  // Sample the browser's own type, so the last frame lands on the actual DOM.
  function sample(element,text,y,step,origin=host){
    const style=getComputedStyle(element);
    const box=element.getBoundingClientRect(), region=origin.getBoundingClientRect();
    const fontSize=parseFloat(style.fontSize);
    const page=document.createElement('canvas');
    page.width=box.width+10; page.height=fontSize*1.4;
    const pen=page.getContext('2d',{willReadFrequently:true});
    pen.font=style.fontStyle+' '+style.fontWeight+' '+style.fontSize+' '+style.fontFamily;
    pen.letterSpacing=style.letterSpacing;
    pen.textAlign=style.textAlign==='center'?'center':'left';
    pen.textBaseline='middle';
    pen.fillText(text,pen.textAlign==='center' ? box.width/2 : 3,page.height/2);
    const data=pen.getImageData(0,0,page.width,page.height).data,points=[];
    for(let iy=0;iy<page.height;iy+=step) for(let ix=0;ix<page.width;ix+=step){
      if(data[4*(iy*page.width+ix)+3]<120) continue;
      points.push({x:ix+box.left-region.left,y:iy+box.top-region.top+y-page.height/2,
        size:6+7*rand(),delay:rand()*.29,speed:rand(),symbol:glyphs[Math.floor(rand()*glyphs.length)]});
    }
    return points;
  }
  function resize(){
    if(!host.contains(wheel)) return;
    const area=host.getBoundingClientRect(), frame=wheel.getBoundingClientRect();
    width=area.width; height=area.height;
    cx=frame.left-area.left+frame.width/2; cy=frame.top-area.top+frame.height/2; radius=frame.width/2;
    field.width=width*1.5; field.height=height*1.5; ctx.scale(1.5,1.5);
    const step=width<760?3:4;
    const middle=parseFloat(getComputedStyle(heading).lineHeight)*.5;
    title=Array.from(heading.querySelectorAll('.wm .l')).flatMap(letter=>
      sample(letter,letter.textContent,middle,step));
  }
  new ResizeObserver(resize).observe(host);
  resize();
  function clearReading(){
    spark=[];
    ink.remove();
    reading.style.opacity='';
  }
  function dissolve(text,next){
    const middle=reading.offsetHeight/2;
    const from=sample(reading,text,middle,1,reading);
    reading.classList.add('plaintext');
    const to=sample(reading,next,middle,1,reading);
    if(!from.length || !to.length) return;
    ink.width=(reading.offsetWidth+60)*2;
    ink.height=(reading.offsetHeight+130)*2;
    ink.style.top=reading.offsetTop-100+'px';
    fragment.append(ink);
    brush.scale(2,2);
    brush.translate(30,100);
    spark=from.map((p,i)=>({...p,dest:to[Math.floor(i/from.length*to.length)]}));
    burst=last;
    reading.style.opacity='0';
  }
  function inscription({time,paused}){
    last=time;
    if(!spark.length) return;
    const age=time-burst;
    if(paused || age>=1.08){clearReading();return;}
    brush.clearRect(-30,-100,ink.width,ink.height);
    reading.style.opacity=String(clamp((age-.54)/.44));
    for(const p of spark){
      const u=clamp((age-p.delay*.62)*1.16);
      const arc=Math.sin(u*Math.PI);
      brush.globalAlpha=(1-u*u)*.94;
      brush.fillStyle=p.speed>.7?'#fff7c9':'#ffbe63';
      brush.fillRect(p.x+(p.dest.x-p.x)*u+arc*(p.speed-.5)*52,
        p.y+(p.dest.y-p.y)*u-arc*(5+p.delay*290),1.25,1.25);
    }
  }
  function reset(){
    ctx.clearRect(0,0,width,height); heading.style.opacity='';
    clearReading();
  }
  function typography(t){
    if(t>=6 && previous>=6) return;
    ctx.clearRect(0,0,width,height);
    const reveal=clamp((t-4.85)/.98);
    heading.style.opacity=t>=6?'':String(.84+.16*reveal);
    if(t>3.72 && t<6){
      ctx.textAlign='center';ctx.textBaseline='middle';ctx.font='13px Georgia,serif';
      for(const p of title){
        const f=clamp((t-3.72)/1.98-p.delay*.55),k=(1-f)**2;
        const a=p.speed*tau+t*1.5,rad=radius*(.3+p.delay*2);
        const x=p.x+(cx+Math.cos(a)*rad-p.x)*k;
        const y=p.y+(cy+Math.sin(a)*rad-p.y)*k+Math.sin(f*tau+p.speed*7)*k*height*.22;
        ctx.globalAlpha=Math.sin(Math.PI*f)**.65;
        ctx.fillStyle=p.speed>.68?'#fff3d9':'#ffc472';
        if(f<.72) ctx.fillText(p.symbol,x,y);
        else ctx.fillRect(x,y,2,2);
      }
    }
    ctx.globalAlpha=1; previous=t;
  }
  function render({age,time,paused,success,angles},pointer){
    if(paused)reset();
    else typography(age);
    const drift=paused?0:time;
    const strength=.58+.42*clamp(age/3.8);
    chart.style.transform='translate('+pointer.x*10+'px,'+pointer.y*10+'px)';
    chart.style.opacity=String(strength);
    air.save();air.clearRect(0,0,width,height);
    air.translate(cx+pointer.x*22,cy+pointer.y*22);
    air.globalCompositeOperation='lighter';
    air.lineWidth=.7;
    const glow=air.createRadialGradient(0,0,radius*.75,0,0,radius*1.47);
    glow.addColorStop(0,'#0000');
    glow.addColorStop(.3,success>.4?'#13948046':'#da873926');
    glow.addColorStop(1,'#0000');
    air.fillStyle=glow;air.fillRect(-width,-height,width*2,height*2);
    air.save();
    air.rotate(-.24);
    air.font='italic '+Math.max(16,radius*.087)+'px "Segoe Script","Brush Script MT",cursive';
    air.fillStyle='#ffe4b513';
    const lines=['Qfs tpm  fu mxobn  qfs tufmmkt','Dpon kxsp uf spub ko opnkof','Fu nf tpmxn ekmkhbu'];
    for(let i=-7;i<=6;i++) air.fillText(lines[(i+9)%3],-radius*(2.35+.22*Math.cos(i)),i*radius*.24);
    air.restore();
    air.rotate(drift*.009+angles[0]*.16);
    for(const stars of constellations){
      air.strokeStyle='rgba(255,216,153,'+(.25+success*.49)+')';
      air.beginPath();
      for(const [x,y] of stars)air.lineTo(x*radius,y*radius);
      air.stroke();
      for(const [x,y,k] of stars){
        const size=1+k*1.4+success, xx=x*radius,yy=y*radius;
        air.globalAlpha=.66+.31*Math.sin(drift+k*21);
        const star=air.createRadialGradient(xx,yy,0,xx,yy,size*6);
        star.addColorStop(0,'#fffbde');star.addColorStop(.12,'#ffcd8c');star.addColorStop(1,'#ffaa5100');
        air.fillStyle=star;air.fillRect(xx-size*6,yy-size*6,size*12,size*12);
      }
    }
    air.globalAlpha=1;
    air.rotate(-drift*.026+angles[1]*.12);
    for(let i=0;i<12;i++){
      air.rotate(tau/12);
      air.strokeStyle='#f3bc6444';air.beginPath();
      air.ellipse(0,-radius*1.21,radius*.38,radius*.14,.19,0,tau);air.stroke();
      air.fillStyle='#f1c78090';air.font='16px Georgia';air.fillText(glyphs[i],0,-1.32*radius);
    }
    air.restore();
  }
  return {render,dissolve,reset,resize,inscription,clearReading};
}
