// Both Blender dials share the same alphabet, interaction and spring logic.
// Only the classic dial uses the canvas inlay below.
(() => {
  const dial = document.querySelector('.dial');
  const face = dial.querySelector('canvas');
  const wheel = dial.querySelector('.wheel');
  const fragment = document.querySelector('.fragment');
  const output = fragment.querySelector('output');
  const key = fragment.querySelector('.reading-key');
  const hint = fragment.querySelector('.hint');
  let instruction = hint.textContent;
  let example = {shift:1, clue:'Q', match:'P', translation:'By the sun and moon, by the stars.'};
  let engine, release=0, running=false;
  const pause = dial.querySelector('.pause-dial');
  const reduced = matchMedia('(prefers-reduced-motion: reduce)');
  // MS 10a 132, f. 76r.06–07 (targets/philadelphia10a132/aligned.tsv).
  // No J, V or W. Outer = plaintext, inner = ciphertext.
  let alphabet = 'ABCDEFGHIKLMNOPQRSTUXYZ';
  let ciphertext = output.textContent;
  const tau = Math.PI * 2;
  let count = alphabet.length, pitch = tau / count;
  const wrap = i => (i % count + count) % count;
  const rings = [0,1].map(() => ({angle:0, stop:0, velocity:0}));
  let frame = 0, drag, hover = -1, shown = -1, solved = false;
  let paused = reduced.matches, visible = true;
  let elapsed = 0, last = 0, assembly = 0, flash = 0, unlocked = 0;
  let duration = 2.8;
  let tiltX = 0, tiltY = 0, aimX = 0, aimY = 0;

  function engrave() {
    const map = document.createElement('canvas');
    map.width = map.height = 2048;
    const c = map.getContext('2d');
    c.translate(1024,1024);
    c.scale(1.024,1.024);
    c.textAlign = 'center';
    c.textBaseline = 'middle';
    function line(r1, r2, width, color) {
      c.beginPath(); c.moveTo(0,-r1); c.lineTo(0,-r2);
      c.strokeStyle = color; c.lineWidth = width; c.stroke();
    }
    function circle(r, color, width = 0, x = 0, y = 0) {
      c.beginPath(); c.arc(x,y,r,0,tau);
      if (width) { c.strokeStyle = color; c.lineWidth = width; c.stroke(); }
      else { c.fillStyle = color; c.fill(); }
    }
    circle(1000,'white');
    circle(954,'black');
    circle(932,'white');
    circle(735,'black');
    circle(570,'white');
    circle(506,'black');
    circle(460,'white');
    circle(430,'black');
    for (let i=0; i<count*10; i++) {
      line(951,i%10===0 ? 931 : i%5===0 ? 935 : 941, i%5 ? 2 : 4,'white');
      line(594,i%10===0 ? 610 : 604,2,'#ddd');
      c.rotate(pitch/10);
    }
    for (let i=0; i<count; i++) {
      c.font = 'bold 96px "Times New Roman",serif';
      c.fillStyle = '#050505'; c.fillText(alphabet[i],0,-848);
      c.font = '78px "Times New Roman",serif';
      c.fillStyle = 'white'; c.fillText(alphabet[i],0,-662);
      c.font = 'bold 33px Georgia,serif';
      c.fillStyle = '#111'; c.fillText(String(i).padStart(2,'0'),0,-533);
      if (alphabet[i]==='P' || alphabet[i]==='Q') {
        const outer=alphabet[i]==='P';
        c.save(); c.translate(0,outer ? -802 : -719); c.rotate(Math.PI/4);
        c.fillStyle=outer ? 'black' : 'white'; c.fillRect(-8,-8,16,16);
        c.restore();
      }
      circle(5,'#373737',0,0,-981);
      c.rotate(pitch/2);
      line(797,910,3,'#333'); line(606,730,2,'#aaa');
      circle(5,'black',0,0,-534); circle(5,'white',0,0,-670);
      circle(8,'#333',0,0,-981); circle(5,'#fff',0,-1,-982);
      c.rotate(pitch/2);
    }
    for (const r of [399,385,365,286,268,175,163]) circle(r,'#bbb',2);
    for (let i=0; i<128; i++) {
      line(400,i%4===0 ? 423 : 410,2,'#ddd');
      c.rotate(tau/128);
    }
    // Guilloche around the compass, with eight little satellite stars.
    for (let i=0; i<48; i++) {
      c.beginPath(); c.ellipse(0,-259,48,103,.42,0,tau);
      c.strokeStyle='#aaa'; c.lineWidth=1.7; c.stroke(); c.rotate(tau/48);
    }
    c.rotate(tau/16);
    for (let i=0; i<8; i++) {
      circle(31,'black',0,0,-309);
      circle(29,'white',2,0,-309);
      c.save(); c.translate(0,-309);
      for(let j=0; j<8; j++) { line(0,j%2 ? 12 : 23,3,'white'); c.rotate(tau/8); }
      c.restore(); c.rotate(tau/8);
    }
    return map;
  }

  const vertex = `#version 300 es
  layout(location=0) in vec4 data;
  uniform vec3 camera;
  uniform vec2 pose[5];
  out vec3 pos;
  out vec2 uv;
  flat out float material;
  flat out int layer;
  mat2 turn(float a) { return mat2(cos(a),sin(a),-sin(a),cos(a)); }
  void main(){
    pos=data.xyz/30000.;
    uv=pos.xy*.5+.5;
    material=mod(data.w,8.);
    layer=int(data.w)/8;
    pos.xy=turn(pose[layer].x)*pos.xy;
    pos.z=(pos.z-.049)*1.18+pose[layer].y;
    pos.yz=turn(camera.x)*pos.yz;
    pos.xz=turn(camera.y)*pos.xz;
    gl_Position=vec4(pos.xy*camera.z,-pos.z*.32,1.-pos.z*.064);
  }`;
  const pixelShader = `#version 300 es
  precision highp float;
  in vec3 pos;
  in vec2 uv;
  flat in float material;
  flat in highp int layer;
  uniform vec4 lightState; // window drift, seating pulse, solved glow, selected layer
  uniform sampler2D engraving;
  out vec4 color;
  float hash(vec2 p) {
    vec3 a=fract(p.xyx*vec3(.1031,.1030,.0973));
    a+=dot(a,a.yzx+33.33);
    return fract((a.x+a.y)*a.z);
  }
  float noise(vec2 p){
    vec2 i=floor(p), f=fract(p);
    f=f*f*(3.-2.*f);
    return mix(mix(hash(i),hash(i+vec2(1,0)),f.x),
               mix(hash(i+vec2(0,1)),hash(i+1.),f.x),f.y);
  }
  void main(){
    vec3 n=normalize(cross(dFdx(pos),dFdy(pos)));
    vec2 p=uv*2.-1.;
    float r=length(p);
    float ink=texture(engraving,uv).r;
    float rim=texture(engraving,uv+vec2(.0009,-.0012)).r-ink;
    if(material==2.) ink=1.;
    if(material==1.) ink=.07;
    float grain=hash(floor(uv*1920.))-.5;
    float patina=noise(uv*16.)*.36+noise(uv*61.)*.34+noise(uv*200.)*.30;
    float brush=noise(vec2(1540.*r,0.))-.5;
    // Reflections from a tall warm window, a narrow strip and cool skylight.
    vec3 v=normalize(vec3(-pos.xy*.46,1.));
    vec3 ref=reflect(-v,n);
    float a=dot(ref,vec3(.83,.55,0.))+.34+lightState.x;
    float window=exp(-9.*a*a);
    float strip=exp(-180.*pow(abs(a-.25),2.));
    float sky=smoothstep(-.2,.85,ref.y);
    float glint=pow(max(dot(ref,normalize(vec3(-.65,.5,.6))),0.),12.);
    float focus=layer>0 && lightState.w==float(layer) ? 1. : 0.;
    float light=.53+.24*pos.y-.13*pos.x+.26*window+.24*strip+.24*glint;
    light+=.095*focus+.16*lightState.y;
    light+=.19*sin(8.*ref.x-3.*ref.y)+.12*cos(13.*ref.y+2.*ref.x);
    light+=grain*.14+brush*.12+(patina-.5)*.45;
    if(material==2.) light+=.13;
    if(material==3.) light=max(.67,light);
    if(material==1.) light*=.45;
    vec3 gold=mix(vec3(.33,.145,.049),vec3(.98,.739,.345),light);
    gold+=vec3(.15,.32,.5)*smoothstep(.87,1.47,light);
    gold+=vec3(.19,.26,.31)*sky;
    gold=min(gold,vec3(1.));
    if(r>.98 && pos.z<.6 && n.z<.7) gold*=.66;
    vec3 blue=vec3(.018,.042,.063)+vec3(.058,.097,.13)*(window*.68+patina-.27+sky*.5);
    if(material==0. && r>.79 && r<.913) blue*=.25;
    if(layer==3 && material!=3.) {
      if(material==0.) gold*=.49;
      else if(material==2.) gold=mix(gold,vec3(1.,.83,.5),.55);
    }
    vec3 col=mix(blue,gold,ink);
    col+=vec3(.34,.29,.18)*rim;
    float streak=exp(-650.*pow(abs(a-.15),2.));
    col+=vec3(1.,.8,.47)*streak*(.1+.25*ink+.3*focus);
    col+=vec3(.13,.36,.5)*pow(1.-abs(n.z),3.)*sky;
    if(layer==3) col+=vec3(.03,.42,.52)*lightState.z*exp(-6.*r);
    // A wave of reflected light leaves the jewel as the correct key seats.
    float front=-.25*log(max(.001,lightState.y));
    col+=vec3(.45,.84,.9)*lightState.z*exp(-105.*(r-front)*(r-front));
    if(layer==0 && r<.92) col*=.4;
    // Contact shadows at each step in the turned brass.
    if(r>.775) col*=.68+.32*smoothstep(.775,.814,r);
    if(r>.46) col*=.58+.42*smoothstep(.46,.51,r);
    if(material==4.){
      float f=dot(n,normalize(vec3(-.6,.7,.38)));
      col=mix(vec3(.45,.025,.011),vec3(.02,.67,.63),lightState.z)*(.9+.56*f+p.y*4.);
      col+=vec3(.4,.19,.09)*pow(max(0.,f),4.);
      col+=vec3(1.,.8,.5)*exp(-5000.*dot(p-vec2(-.024,.027),p-vec2(-.024,.027)));
    }
    color=vec4(col,1.);
  }`;

  async function model(map) {
    const canvas = document.createElement('canvas');
    const gl = canvas.getContext('webgl2',{alpha:true,antialias:true});
    if (!gl) return;
    const response = await fetch('hero-dial.bin?v=2');
    if (!response.ok) throw Error(response.status);
    const mesh = await response.arrayBuffer();
    const vertexCount = new DataView(mesh).getUint32(0,true);
    const indices = new Uint16Array(mesh,4+vertexCount*8);
    const program = gl.createProgram();
    for (const [type,source] of [[gl.VERTEX_SHADER,vertex],[gl.FRAGMENT_SHADER,pixelShader]]) {
      const shader = gl.createShader(type);
      gl.shaderSource(shader,source);
      gl.compileShader(shader);
      gl.attachShader(program,shader);
    }
    gl.linkProgram(program);
    if (!gl.getProgramParameter(program,gl.LINK_STATUS)) throw Error(gl.getProgramInfoLog(program));
    gl.useProgram(program);
    const camera = gl.getUniformLocation(program,'camera');
    const pose = gl.getUniformLocation(program,'pose[0]');
    const light = gl.getUniformLocation(program,'lightState');
    gl.bindBuffer(gl.ARRAY_BUFFER,gl.createBuffer());
    gl.bufferData(gl.ARRAY_BUFFER,new Int16Array(mesh,4,vertexCount*4),gl.STATIC_DRAW);
    gl.enableVertexAttribArray(0);
    gl.vertexAttribPointer(0,4,gl.SHORT,false,0,0);
    gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,gl.createBuffer());
    gl.bufferData(gl.ELEMENT_ARRAY_BUFFER,indices,gl.STATIC_DRAW);
    gl.bindTexture(gl.TEXTURE_2D,gl.createTexture());
    gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL,true);
    gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,map);
    gl.generateMipmap(gl.TEXTURE_2D);
    gl.enable(gl.DEPTH_TEST);
    canvas.setAttribute('aria-hidden','true');
    face.after(canvas);
    face.hidden = true;
    draw = () => {
      const size = Math.min(1200,Math.round(canvas.clientWidth*Math.max(1.5,devicePixelRatio)));
      if(canvas.width!==size) {
        canvas.width=canvas.height=size;
        gl.viewport(0,0,size,size);
      }
      gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);
      gl.uniform3f(camera,.34+tiltY+rise*.68,-.36+tiltX-rise*.33,.944-rise*.34);
      gl.uniform2fv(pose,parts);
      gl.uniform4f(light,.38*Math.sin(elapsed*.48)+.56*rise,flash,unlocked,(drag?.index ?? hover)+1);
      gl.drawElements(gl.TRIANGLES,indices.length,gl.UNSIGNED_SHORT,0);
    };
    canvas.addEventListener('webglcontextlost',() => {
      canvas.remove(); face.hidden=false; draw=flat; draw();
    });
    schedule();
  }

  // Also works without WebGL or with the site opened directly from disk.
  const map = engrave();
  const c = face.getContext('2d');
  function flat() {
    c.clearRect(0,0,1000,1000);
    c.save();
    c.translate(500,500); c.scale(.47,.47);
    c.rotate(-parts[2]);
    c.drawImage(map,-1000,-1000,2000,2000);
    for (const [r,angle] of [[760,parts[4]],[465,parts[6]]]) {
      c.save(); c.beginPath(); c.arc(0,0,r,0,tau); c.clip();
      c.rotate(parts[2]-angle); c.drawImage(map,-1000,-1000,2000,2000);
      c.restore();
    }
    c.restore();
    c.save(); c.translate(500,500); c.rotate(-parts[6]);
    for (let i=0;i<8;i++) {
      const length=i%2 ? 152 : 200;
      for (const side of [-1,1]) {
        c.beginPath(); c.moveTo(0,0); c.lineTo(0,-length); c.lineTo(32*side,-28);
        c.fillStyle=side<0 ? 'white' : '#888'; c.fill();
      }
      c.rotate(tau/8);
    }
    c.restore();
    c.globalCompositeOperation='multiply';
    const g=c.createLinearGradient(100,0,910,800);
    ['#975927','#ffedab','#cb9047','#fff0b3','#a86a2e'].forEach((color,i)=>g.addColorStop(i/4,color));
    c.fillStyle=g; c.beginPath(); c.arc(500,500,470,0,tau); c.fill();
    c.globalCompositeOperation='source-over';
    const gem=c.createRadialGradient(490,490,0,500,500,37);
    gem.addColorStop(0,'#ffdc98'); gem.addColorStop(.18,solved?'#2cecdf':'#b0250b'); gem.addColorStop(.8,solved?'#063d48':'#340403');
    gem.addColorStop(.85,'#f3cf82'); gem.addColorStop(1,'#503018');
    c.fillStyle=gem; c.beginPath(); c.arc(500,500,37,0,tau); c.fill();
  }
  // Each component travels down the spindle and seats in order. The camera
  // pulls out for the exploded view, then follows the garnet into the light.
  const parts = new Float32Array(10); // pairs of rotation (radians), axial offset
  let rise=0;
  function smooth(t) {
    const x=Math.min(1,Math.max(t,0));
    return x*x*(3-2*x);
  }
  function assemble() {
    const time=duration-assembly;
    const nextRise=1-smooth((time-.6)/2.2);
    if(rise!==nextRise) dial.style.setProperty('--shadow-strength',1-.72*nextRise);
    rise=nextRise;
    parts[0]=-.8*rise;
    parts[1]=-.66*rise;
    for (let i=1;i<=4;i++) {
      const t=(time-.34*(i-1)) / 1.42;
      const lift=1-smooth(t);
      const seat=t>1 ? Math.sin((t-1)*25)*Math.exp(-18*(t-1)) : 0;
      const rotation=i<=2 ? rings[i-1].angle*pitch : 0;
      parts[2*i]=rotation+(i%2 ? 1 : -1)*(lift*(3.2+i*.46)-seat*.05);
      parts[2*i+1]=parts[1]+(.48*i)*lift;
    }
  }

  // The inscription is computed from the two physical scales. Keep the
  // manuscript's literal spelling and show the translation only at its key.
  function selectPassage(record) {
    engage();
    example=record;
    alphabet=record.alphabet;
    count=alphabet.length;
    pitch=tau/count;
    ciphertext=record.cipher;
    instruction='Align inner '+record.clue+' with outer '+record.match+'.';
    dial.setAttribute('aria-label','Latin cipher wheel. '+instruction);
    const source=fragment.querySelector('a');
    source.href=record.url;
    source.title=record.credit;
    source.textContent=record.title+' ↗';
    for(const r of rings) r.angle=r.stop=r.velocity=0;
    shown=-1;
    lock(false);
    decipher();
  }
  function decipher() {
    const shift=wrap(Math.round(rings[1].angle)-Math.round(rings[0].angle));
    if (shift===shown) return;
    shown=shift;
    const read=letter=>alphabet[wrap(alphabet.indexOf(letter)-shift)];
    const next=ciphertext.replace(/[A-Z]/g,read);
    // The live region changes once. The outgoing glyphs are purely visual.
    const previous=output.firstChild?.textContent;
    output.textContent=next;
    output.classList.remove('plaintext');
    engine?.clearReading();
    if(!paused && shift===example.shift && previous!==next && engine) {
      engine.dissolve(previous,next);
    } else if(!paused && shift===example.shift && previous!==next) {
      const veil=document.createElement('span');
      veil.setAttribute('aria-hidden','true');
      veil.className='outgoing';
      veil.textContent=previous;
      output.append(veil);
      const sweep=veil.animate([{clipPath:'inset(0 0 0 0)'},{clipPath:'inset(0 0 0 100%)'}],
                               {duration:520,easing:'ease-in-out'});
      sweep.onfinish=()=>veil.remove();
    }
    if(engine && shift===example.shift) output.classList.add('plaintext');
    key.textContent=example.clue+' → '+read(example.clue)+'  ·  '+String(shift).padStart(2,'0');
    if(solved) lock(false);
  }
  function lock(on) {
    solved=on;
    if(!on) flash=0;
    fragment.classList.toggle('deciphered',on);
    hint.textContent=on ? '“'+example.translation+'”' : instruction;
    if(on && !paused) {
      flash=1;
      hint.animate([{opacity:0,transform:'translateY(3px)'},{opacity:1,transform:'translateY(0)'}],
                   {duration:460,easing:'ease-out'});
    }
  }

  // A damped spring snaps each free ring to the nearest tooth. Use a fixed
  // upper bound on the physics step even on slow GPUs.
  function settle(dt) {
    let moving=false;
    for(const [index,ring] of rings.entries()) {
      if(drag?.index===index) continue;
      for(let left=dt;left>0;left-=1/120) {
        const h=Math.min(left,1/120);
        ring.velocity+=((ring.stop-ring.angle)*900-ring.velocity*42)*h;
        ring.angle+=ring.velocity*h;
      }
      if(paused || (Math.abs(ring.angle-ring.stop)<.002 && Math.abs(ring.velocity)<.06)) {
        ring.angle=ring.stop;
        ring.velocity=0;
      } else moving=true;
    }
    decipher();
    release=drag || moving ? 1 : paused ? 0 : Math.max(0,release-dt*8);
    if(!drag && !moving && shown===example.shift && !solved) lock(true);
  }
  function engage() {
    running=true;
    assembly=0;
    // Ordinary turns only move the gears and catches. Cancel any light
    // left over from assembly or a previous solve as soon as input starts.
    flash=0;
    face.style.visibility='';
    schedule();
  }
  dial.querySelectorAll('.shift [data-ring]').forEach(button=>button.addEventListener('click',()=>{
    engage();
    engine?.returnToDial();
    rings[button.dataset.ring].stop+=Number(button.value);
  }));

  // Invert the tilt and perspective on each alphabet's plane, so picking a
  // band near the rim and dragging around the back follow the same arc.
  function pick(e) {
    const box=wheel.getBoundingClientRect();
    const x=((e.clientX-box.left)/box.width-.5)*2/.944;
    const y=(.5-(e.clientY-box.top)/box.height)*2/.944;
    if(engine) return engine.pick(x*.944,y*.944);
    if(draw===flat) return {radius:Math.hypot(x,y),angle:Math.atan2(y,x)};
    const a=.34+tiltY,b=-.36+tiltX;
    const sa=Math.sin(a),ca=Math.cos(a),sb=Math.sin(b),cb=Math.cos(b);
    const dot=-sb*ca*x-sa*y;
    const z=(.05-dot)/(ca*cb-.064*dot);
    const w=1-.064*z;
    const u=x*w*cb+z*sb, v=y*w*ca+sa*(z*cb-x*w*sb);
    return {radius:Math.hypot(u,v),angle:Math.atan2(v,u)};
  }
  wheel.addEventListener('pointerdown',e=>{
    if(engine?.orbiting || e.target.closest('button')) return;
    if (e.button!==0 || drag) return;
    engage();
    const {radius,angle}=pick(e);
    if(radius<.1 || radius>1.06) return;
    const index=radius>.77 ? 0 : 1;
    wheel.setPointerCapture(e.pointerId);
    rings[index].velocity=0;
    drag={id:e.pointerId,angle,index};
  });
  wheel.addEventListener('pointermove',e=>{
    if(engine?.orbiting) return;
    const {radius,angle}=pick(e);
    if (drag && drag.id===e.pointerId) {
      const ring=rings[drag.index],delta=angle-drag.angle;
      if(radius>.09) ring.angle+=Math.atan2(Math.sin(delta),Math.cos(delta))/pitch;
      drag.angle=angle;
      ring.stop=Math.round(ring.angle);
      schedule();
    } else if (!drag && !paused && e.pointerType==='mouse') {
      hover=radius>.77 ? 0 : 1;
      aimX=Math.cos(angle)*radius*.12; aimY=-Math.sin(angle)*radius*.12;
      schedule();
    }
  });
  wheel.addEventListener('lostpointercapture',()=>{
    drag=null;
    schedule();
  });
  wheel.addEventListener('pointerleave',()=>{ hover=-1; aimX=aimY=0; schedule(); });

  const dust=document.querySelector('.motes');
  const air=dust.getContext('2d');
  const particles=Array.from({length:110},()=>({
    x:Math.random(),y:Math.random(),speed:.009+Math.random()*.026,
    size:.35+Math.random()**4*1.85,phase:Math.random()*tau
  }));
  function atmosphere() {
    const w=dust.width,h=dust.height;
    air.clearRect(0,0,w,h);
    air.globalCompositeOperation='lighter';
    for (const p of particles) {
      const t=elapsed*p.speed, y=1-(t+p.y)%1;
      const x=p.x+Math.sin(t*8+p.phase)*.035;
      const glow=.48+.38*Math.sin(elapsed*1.32+p.phase);
      air.globalAlpha=Math.min(1,glow+.32*flash)*Math.sin(y*Math.PI);
      air.fillStyle='#ffcf7c';
      air.beginPath(); air.arc(x*w,y*h,p.size,0,tau); air.fill();
      if (p.size>1.15) {
        air.globalAlpha*=.14;
        air.beginPath(); air.arc(x*w,y*h,p.size*2.8,0,tau); air.fill();
      }
    }
  }

  let draw=flat, lastFlatFrame=false;
  function schedule() {
    if (!frame && (visible || engine?.open) && !document.hidden) frame=requestAnimationFrame(update);
  }
  function update(now) {
    frame=0;
    if ((!visible && !engine?.open) || document.hidden) return;
    const active=assembly>0 || drag || flash>.01 || rings.some(r=>r.angle!==r.stop)
      || Math.abs(aimX-tiltX)+Math.abs(aimY-tiltY)>.002;
    // Limit ambient work. Direct interaction and assembly run at display rate.
    if(!paused && !active && !engine?.manipulating && now-last<48) { schedule(); return; }
    const dt=last ? Math.min(.35,(now-last)/1000) : 0;
    last=now;
    if(!paused) elapsed+=dt;
    if(assembly>0) {
      const before=assembly;
      assembly=Math.max(0,assembly-dt);
      if(!engine) for(const at of [1.42,1.76,2.1,2.44]) {
        if(duration-before<at && duration-assembly>=at) flash=.62;
      }
    }
    settle(dt);
    const ease=paused ? 1 : 1-Math.exp(-dt*12);
    tiltX+=(aimX-tiltX)*ease; tiltY+=(aimY-tiltY)*ease;
    unlocked+=(Number(solved)-unlocked)*ease;
    flash=paused ? 0 : flash*Math.exp(-dt*8);
    if(engine) {
      engine.render({time:elapsed,dt,age:duration-assembly,paused,angles:rings.map(r=>r.angle*pitch),
        marks:[alphabet.indexOf(example.match)*pitch,alphabet.indexOf(example.clue)*pitch],
        letters:count,success:unlocked,pulse:flash,release,tiltX,tiltY});
      if(!paused) schedule();
      return;
    }
    assemble();
    if(draw!==flat || active || paused || !lastFlatFrame) draw();
    lastFlatFrame=draw===flat && !active;
    atmosphere();
    if(!paused) schedule();
  }
  // Decipher the original number groups only on entry and explicit replay.
  const letters = [...document.querySelectorAll('.wordmark .l')];
  let titleTimer;
  function decodeTitle() {
    clearTimeout(titleTimer);
    if (paused || reduced.matches) {
      letters.forEach(letter => letter.classList.remove('enc'));
      return;
    }
    let step = 0;
    function advance() {
      letters.forEach((letter,i) => {
        const remaining = 8 + i - step;
        if (remaining < 0) return;
        letter.classList.toggle('enc', remaining > 0);
        if (remaining) {
          const group = remaining < 3 || step < 4 ? letter : letters[(i+step)%letters.length];
          letter.dataset.g = group.dataset.n;
        }
      });
      if (++step < letters.length + 8) titleTimer = setTimeout(advance, 100);
    }
    advance();
  }
  function setPaused(value) {
    paused=value;
    if(paused) {
      decodeTitle();
      assembly=0; hover=-1; aimX=aimY=0;
      output.querySelector('.outgoing')?.remove();
      hint.getAnimations().forEach(animation=>animation.cancel());
    }
    pause.classList.toggle('paused',paused);
    pause.title=paused ? 'Resume motion' : 'Pause motion';
    pause.setAttribute('aria-label',pause.title);
    schedule();
  }
  pause.addEventListener('click',()=>setPaused(!paused));
  dial.querySelector('.replay-dial').addEventListener('click',()=>{
    engine?.returnToDial();
    setPaused(false);
    decodeTitle();
    assembly=duration;
    last=0;
  });
  reduced.addEventListener('change',()=>setPaused(reduced.matches));
  document.addEventListener('visibilitychange',()=>{ last=0; schedule(); });
  new IntersectionObserver(([entry])=>{
    visible=entry.isIntersecting;
    last=0;
    schedule();
  }).observe(dial);

  // A fixed astrolabe scale. Draw once per layout, centered on the moving part.
  const chart=document.querySelector('.ms-bg canvas');
  function chartScale() {
    if(engine?.open) return;
    const box=chart.getBoundingClientRect(), circle=wheel.getBoundingClientRect();
    const scale=Math.min(devicePixelRatio,2);
    dust.width=box.width;
    dust.height=box.height;
    schedule();
    chart.width=box.width*scale;
    chart.height=box.height*scale;
    const ctx=chart.getContext('2d');
    ctx.scale(scale,scale);
    let seed=9876;
    function random() {
      seed=seed*16807%2147483647;
      return seed/2147483647;
    }
    function star(x,y,r) {
      const halo=ctx.createRadialGradient(x,y,0,x,y,r*3);
      halo.addColorStop(0,'#ffc36670'); halo.addColorStop(1,'#f8b44600');
      ctx.fillStyle=halo;
      ctx.fillRect(x-r*3,y-r*3,r*6,r*6);
      ctx.beginPath();
      for(let i=0;i<8;i++){
        const d=i%2 ? r*.19 : r;
        ctx.lineTo(x+Math.cos(i*tau/8)*d,y+Math.sin(i*tau/8)*d);
      }
      ctx.fillStyle='#ffe7a9'; ctx.fill();
    }
    for(let i=0;i<box.width*box.height/610;i++){
      const x=random()*box.width,y=random()*box.height,r=random();
      ctx.fillStyle=i%3 ? '#e9b865' : '#b2e0ff';
      ctx.globalAlpha=.1+r*.62;
      if(r>.99) star(x,y,2+random()*4);
      else ctx.fillRect(x,y,.35+r*r,.35+r*r);
    }
    ctx.globalAlpha=1;
    ctx.translate(circle.x-box.x+circle.width/2,circle.y-box.y+circle.height/2);
    const unit=circle.width/1000;
    ctx.scale(unit,unit);
    function arc(r,alpha,start=0,end=tau) {
      ctx.beginPath(); ctx.arc(0,0,r,start,end);
      ctx.strokeStyle='rgba(228,187,114,'+alpha+')'; ctx.stroke();
    }
    ctx.lineWidth=1/unit*.75;
    arc(503,.58); arc(519,.37); arc(576,.35); arc(750,.21); arc(758,.22);
    ctx.setLineDash([3,10]); arc(656,.4); arc(880,.38); ctx.setLineDash([]);
    ctx.textAlign='center';ctx.font='20px Georgia,serif';
    for(let i=0;i<180;i++){
      const major=i%15===0;
      ctx.beginPath();
      ctx.moveTo(0,-519); ctx.lineTo(0,major?-541:i%5?-525:-532);
      ctx.strokeStyle=major?'#edc67fa0':'#edc67f65'; ctx.stroke();
      if(major){
        ctx.fillStyle='#f9d59d99';ctx.fillText(String(i*2).padStart(3,'0'),0,-549);
        if(i%90!==0) {
          ctx.beginPath();ctx.moveTo(0,-577);ctx.lineTo(0,-1250);
          ctx.strokeStyle='#efc17036';ctx.stroke();
          star(0,-576,10);
          arc(657,.52,-1.61,-1.53);
        }
      }
      ctx.rotate(tau/180);
    }
    for(let i=0;i<6;i++){
      ctx.rotate(tau/6);
      ctx.save();ctx.translate(0,-947);
      arc(432,.21); arc(437,.14);
      ctx.restore();
    }
    for(let i=0;i<58;i++){
      ctx.rotate(tau/58);
      ctx.fillStyle='#ffda913e';
      ctx.font='italic 27px Georgia,serif';
      ctx.fillText(String(Math.floor(random()*900+100)),0,-702);
    }
  }
  const layout=new ResizeObserver(chartScale);
  layout.observe(chart);
  layout.observe(wheel);
  const original=new URLSearchParams(location.search).get('version')==='1';
  async function start() {
    if(!original && location.protocol!=='file:' && window.WebGL2RenderingContext) {
      face.style.visibility='hidden';
      const loading=setTimeout(()=>face.style.visibility='',1200);
      try {
        const {createEngine}=await import('./engine/main.js');
        engine=await createEngine({wheel,dial,fragment,chart,dust,schedule,engage,selectPassage,chartScale});
        duration=6;
        face.hidden=true;
      } catch(error) { console.warn('Using classic dial',error); }
      clearTimeout(loading);
      face.style.visibility='';
    }
    if(!engine && location.protocol!=='file:') {
      await model(map).catch(err=>console.warn('Using flat cipher dial',err));
    }
    const compare=document.querySelector('.version-link');
    compare.href=engine ? '?version=1' : '?version=2';
    compare.textContent=engine ? 'Compare with Version 1 ↗' : 'Try the Grand Cipher Engine (WebGL 2) ↗';
    compare.hidden=false;
    last=0;
    if(!paused && !running) assembly=duration;
    schedule();
  }
  setPaused(paused);
  if (!paused) decodeTitle();
  start();
})();
