import {movement} from './movement.js';
import {atmosphere} from './sky.js';

// Literal transcriptions. The second set is the exercise filed beside R4284,
// not the numbered diplomatic letter. Omit the scribe's separating dots.
const penn={alphabet:'ABCDEFGHIKLMNOPQRSTUXYZ', shift:1,url:'philadelphia10a132.html#cipher'};
const stockholm={alphabet:'ABCDEFGHIKLMNOPQRSTUWXYZ',shift:14,url:'riksarkivet4284.html#letter',
  credit:'Riksarkivet, Stockholm · DECODE R4284, second leaf · Brandon Murphy'};
const readings=[
  {...penn,title:'A Latin love spell · c. 1550',credit:'College of Physicians of Philadelphia, MS 10a 132, f. 76r, lines 6–7',
   cipher:'QFS TPM FU MXOBN QFS TUFMMKT',clue:'Q',match:'P',translation:'By the sun and moon, by the stars.'},
  {...penn,title:'The binding · c. 1550',credit:'College of Physicians of Philadelphia, MS 10a 132, f. 76v, line 9',
   cipher:'FU NF TPMXN EKMKHBU',clue:'F',match:'E',translation:'And let that person love only me.'},
  {...stockholm,title:'Stockholm · Trial hand I',cipher:'TUUKHDGTB HPCWKYCYH',clue:'T',match:'E',translation:'A shedder of blood.'},
  {...stockholm,title:'Stockholm · Trial hand II',cipher:'ETHITB EPIGYT',clue:'E',match:'P',translation:'A scourge of the homeland.'},
  {...stockholm,title:'Stockholm · Trial hand III',cipher:'EGTITG CPIKGPATB',clue:'G',match:'R',translation:'Beyond the natural.'},
  {...stockholm,title:'Stockholm · Trial hand IV',cipher:'SYHIKGQPIDGTB GTAYWYDCYH',clue:'S',match:'D',translation:'A disturber of religion.'}
];
const pieces=[
  ['Case','The fluted barrel holds the spindle and four catches.'],
  ['Star plate','Twelve points mark the moving sky behind the gears.'],
  ['Gear train','A 72-tooth crown drives four pinions and a 36-tooth sun gear.'],
  ['Outer alphabet','The engraved brass ring carries the plaintext letters.'],
  ['Inner alphabet','Read the ciphertext on the dark enamel ring.'],
  ['Compass rose','Folded metal points turn above the open gear train.'],
  ['Jewel','The central stone lights emerald when the alphabets align.']
];

export async function createEngine({wheel,dial,fragment,chart,dust,schedule,engage,selectPassage,chartScale}) {
  const canvas=document.createElement('canvas');
  canvas.setAttribute('aria-hidden','true');
  const model=await movement(canvas);
  const sky=atmosphere(chart,dust,fragment);
  const gem=document.createElement('button');
  gem.className='inspect-gem';
  gem.type='button';
  gem.title='Inspect the Grand Cipher Engine';
  gem.setAttribute('aria-label',gem.title);
  wheel.append(canvas,gem);
  const shift=dial.querySelector('.shift');
  const inspect=document.createElement('button');
  inspect.type='button';
  inspect.className='inspect-trigger';
  inspect.title='Open the full-screen instrument';
  inspect.innerHTML='<svg viewBox="0 0 18 18" aria-hidden="true"><path d="M2 7V2h5m4 0h5v5m0 4v5h-5m-4 0H2v-5"/></svg>Inspect';
  shift.querySelector('span').replaceWith(inspect);
  const dialog=document.createElement('dialog');
  dialog.className='engine-room';
  dialog.setAttribute('aria-labelledby','room-name');
  dialog.innerHTML=`
    <div class="room-bar">
      <a href="index.html" class="cipher-brand"><span>Cyphersolver</span></a>
      <button class="exit" type="button" aria-label="Close instrument">Close <b aria-hidden="true">×</b></button>
    </div>
    <div class="workbench">
      <div class="stage"></div>
      <div class="instrument">
        <h2 id="room-name">The Grand<br><em>Cipher Engine</em></h2>
        <div class="mode">
          <button class="operate" type="button" aria-pressed="true">Turn rings</button>
          <button class="orbit" type="button" aria-pressed="false">Orbit</button>
          <button class="explode" type="button" aria-pressed="false">Dismantle</button>
        </div>
        <div class="room-settings">
          <label>Parts <select aria-label="Inspect part"><option value="-1">All components</option>
            ${pieces.map(([name],i)=>'<option value="'+i+'">'+name+'</option>').join('')}</select></label>
          <label>Spread <input type="range" aria-label="Spread parts" min="0" max="100" value="0"></label>
          <label>Zoom <input type="range" aria-label="Zoom" min="60" max="220" value="100"></label>
        </div>
        <p class="inspection-tip"></p>
        <div class="record">
          <button type="button" aria-label="Previous passage" value="-1">‹</button>
          <span></span>
          <button type="button" aria-label="Next passage" value="1">›</button>
        </div>
        <div class="reading-slot"></div>
        <div class="control-slot"></div>
      </div>
    </div>`;
  document.body.append(dialog);
  const get=s=>dialog.querySelector(s);
  const stage=get('.stage'), select=get('select');
  const [spread,zoom]=dialog.querySelectorAll('input');
  const pointer={x:0,y:0};
  let index=0, orbit=false, hold=null, yaw=0, tilt=0, spreadValue=0;
  const home=document.createComment('wheel'), caption=document.createComment('reading'), controls=document.createComment('controls');
  wheel.before(home); fragment.before(caption); shift.before(controls);
  const backdrop=document.querySelector('.observatory');
  backdrop.classList.add('engine-active');

  function modes() {
    const isolated=Number(select.value);
    get('.operate').setAttribute('aria-pressed',String(!orbit));
    get('.orbit').setAttribute('aria-pressed',String(orbit));
    get('.explode').setAttribute('aria-pressed',String(+spread.value>0));
    get('.explode').textContent=+spread.value ? 'Assemble' : 'Dismantle';
    get('.inspection-tip').textContent=isolated>=0 ? pieces[isolated][1] :
      orbit ? 'Drag to rotate the model in any direction. Use the sliders to inspect the layers.' :
        'Drag either alphabet or use the arrows below. Choose Orbit to turn the whole instrument.';
    wheel.title=orbit ? 'Drag to rotate' : 'Drag either alphabet';
    get('.record span').textContent='Passage '+String(index+1).padStart(2,'0')+' / '+String(readings.length).padStart(2,'0');
    schedule();
  }
  function returnToDial(){
    orbit=false; hold=null; yaw=tilt=0; zoom.value=100;
    spread.value=0; spreadValue=0; select.value=-1; modes();
  }
  function open(){
    if(dialog.open) return;
    engage();
    sky.reset();
    stage.append(wheel);
    get('.reading-slot').append(fragment);
    get('.control-slot').append(shift);
    wheel.tabIndex=0;
    wheel.setAttribute('aria-label','Instrument view. In orbit mode, use arrow keys to rotate.');
    dialog.showModal();
    returnToDial();
  }
  inspect.onclick=gem.onclick=open;
  get('.exit').onclick=()=>dialog.close();
  dialog.addEventListener('close',()=>{
    sky.reset();
    home.after(wheel); caption.after(fragment); controls.after(shift);
    wheel.removeAttribute('tabindex');
    wheel.removeAttribute('aria-label');
    returnToDial();
    chartScale();
    sky.resize();
    inspect.focus({preventScroll:true});
  });
  get('.operate').onclick=returnToDial;
  get('.orbit').onclick=()=>{orbit=true; modes();wheel.focus({preventScroll:true});};
  get('.explode').onclick=()=>{
    orbit=true;
    select.value=-1;
    spread.value=+spread.value ? 0 : 100;
    zoom.value=100; tilt=yaw=0; modes();
  };
  select.onchange=()=>{
    orbit=true; spread.value=0; zoom.value=100; tilt=yaw=0; modes();
  };
  spread.oninput=()=>{orbit=true;select.value=-1;modes();};
  zoom.oninput=()=>{orbit=true;modes();};
  dialog.querySelectorAll('.record button').forEach(button=>button.onclick=()=>{
    index=(index+Number(button.value)+readings.length)%readings.length;
    returnToDial();
    selectPassage(readings[index]);
  });
  wheel.addEventListener('pointerdown',e=>{
    if(!orbit || hold || e.button!==0) return;
    hold={x:e.clientX,y:e.clientY,id:e.pointerId};
    wheel.setPointerCapture(e.pointerId);
  });
  wheel.addEventListener('pointermove',e=>{
    if(!hold || hold.id!==e.pointerId) return;
    yaw+=(e.clientX-hold.x)*.012;
    tilt+=(e.clientY-hold.y)*.012;
    hold.x=e.clientX; hold.y=e.clientY; schedule();
  });
  wheel.addEventListener('lostpointercapture',()=>hold=null);
  wheel.addEventListener('keydown',e=>{
    if(!orbit || !e.key.startsWith('Arrow')) return;
    e.preventDefault();
    yaw+=e.key==='ArrowRight' ? .17 : e.key==='ArrowLeft' ? -.17 : 0;
    tilt+=e.key==='ArrowUp' ? -.17 : e.key==='ArrowDown' ? .17 : 0;
    schedule();
  });
  backdrop.addEventListener('pointermove',e=>{
    if(e.pointerType!=='mouse') return;
    const rect=backdrop.getBoundingClientRect();
    pointer.x=(e.clientX-rect.left)/rect.width-.5;
    pointer.y=(e.clientY-rect.top)/rect.height-.5;
  });
  backdrop.addEventListener('pointerleave',()=>{pointer.x=pointer.y=0;});
  new ResizeObserver(schedule).observe(wheel);
  canvas.addEventListener('webglcontextlost',()=>{
    // Offer the classic renderer if the GPU context becomes unavailable.
    if(dialog.open) dialog.close();
    const link=document.querySelector('.version-link');
    link.textContent='Graphics interrupted · Open the classic dial';
    wheel.replaceChildren(link);
  });
  return {
    get open(){return dialog.open;},
    get orbiting(){return orbit;},
    get manipulating(){return hold || spreadValue!==spread.value/100;},
    pick:model.pick, dissolve:sky.dissolve, clearReading:sky.clearReading,returnToDial,
    render(state){
      const {dt,paused,age}=state;
      const goal=spread.value/100;
      spreadValue+=(goal-spreadValue)*(paused?1:1-Math.exp(-6*dt));
      if(Math.abs(spreadValue-goal)<.0005) spreadValue=goal;
      const moving=!paused && !dialog.open;
      const p=moving ? {x:pointer.x+state.tiltX*2,y:pointer.y+state.tiltY*2} : {x:0,y:0};
      const pos=model.draw({...state,spread:spreadValue,zoom:zoom.value/100,yaw,tilt,
        isolated:Number(select.value),pointer:p});
      gem.hidden=dialog.open || age<4.25 || !pos;
      if(!gem.hidden){
        gem.style.left=(pos.x+1)*50+'%';
        gem.style.top=(1-pos.y)*50+'%';
      }
      sky.inscription(state);
      if(!dialog.open) sky.render(state,p);
    }
  };
}
