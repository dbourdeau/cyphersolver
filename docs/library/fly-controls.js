import * as THREE from 'three';

export function createFlyControls({camera, element, controls, button, hints, onEnter}) {
  const keys=new Set();
  const direction=new THREE.Vector3(),right=new THREE.Vector3(),movement=new THREE.Vector3();
  const rotation=new THREE.Euler(0,0,0,'YXZ');
  const movementKeys=new Set(['KeyW','KeyA','KeyS','KeyD','KeyQ','KeyE','KeyC','Space','ShiftLeft','ShiftRight']);
  const pointers=new Map();
  let active=false,locked=false,lastTime=0,mouseClick=false;

  function stop() {
    if(!active)return;
    active=false;keys.clear();pointers.clear();mouseClick=false;
    if(document.pointerLockElement===element)document.exitPointerLock();
    camera.getWorldDirection(direction);
    controls.target.copy(camera.position).addScaledVector(direction,3);
    controls.maxPolarAngle=Math.PI-.001;
    controls.enabled=true;
    (button.querySelector('span')||button).textContent='Fly around';button.setAttribute('aria-pressed','false');
    hints.hidden=true;element.style.cursor='';
    controls.update();
  }

  function start() {
    if(active)return;
    active=true;locked=false;keys.clear();lastTime=performance.now();
    controls.enabled=false;camera.up.set(0,1,0);
    rotation.setFromQuaternion(camera.quaternion,'YXZ');rotation.z=0;
    camera.quaternion.setFromEuler(rotation);
    (button.querySelector('span')||button).textContent='Exit fly';button.setAttribute('aria-pressed','true');
    hints.hidden=false;element.style.cursor='grab';
  }

  function lockMouse(){
    if(element.requestPointerLock){
      try{
        const request=element.requestPointerLock();
        request?.catch(()=>{element.style.cursor='grab';});
      }catch{element.style.cursor='grab';}
    }
  }

  function look(dx,dy) {
    rotation.y-=dx*.0024;
    rotation.x=THREE.MathUtils.clamp(rotation.x-dy*.0024,-Math.PI*.495,Math.PI*.495);
    camera.quaternion.setFromEuler(rotation);
  }

  function advance(distance){
    camera.getWorldDirection(direction);
    camera.position.addScaledVector(direction,distance);
  }
  button.onclick=()=>{
    if(active){stop();return;}
    onEnter();
    start();
    button.blur();
    if(matchMedia('(pointer:fine)').matches)lockMouse();
  };
  addEventListener('keydown',event=>{
    if(!active)return;
    if(event.code==='Escape'){stop();return;}
    if(event.ctrlKey || event.altKey || event.metaKey || event.target.isContentEditable ||
       event.target.closest?.('input,textarea,select'))return;
    if(event.code==='Space' && event.target.closest?.('button,a,summary'))return;
    if(movementKeys.has(event.code)){keys.add(event.code);event.preventDefault();}
  });
  addEventListener('keyup',event=>keys.delete(event.code));
  addEventListener('blur',()=>{keys.clear();pointers.clear();mouseClick=false;});
  document.addEventListener('visibilitychange',()=>{if(document.hidden)keys.clear();});
  document.addEventListener('pointerlockchange',()=>{
    const wasLocked=locked;
    locked=document.pointerLockElement===element;
    if(active && wasLocked && !locked)stop();
  });
  document.addEventListener('mousemove',event=>{
    if(active && document.pointerLockElement===element)look(event.movementX,event.movementY);
  });
  function pinchDistance(){
    const [a,b]=pointers.values();
    return Math.hypot(a.x-b.x,a.y-b.y);
  }
  element.addEventListener('pointerdown',event=>{
    if(!active || document.pointerLockElement===element || event.button!==0)return;
    pointers.set(event.pointerId,{x:event.clientX,y:event.clientY});
    mouseClick=event.pointerType==='mouse';
    element.setPointerCapture(event.pointerId);element.style.cursor='grabbing';
    event.preventDefault();
  });
  element.addEventListener('pointermove',event=>{
    const point=pointers.get(event.pointerId);
    if(!active || !point)return;
    const previous=pointers.size===2?pinchDistance():0;
    const dx=event.clientX-point.x,dy=event.clientY-point.y;
    point.x=event.clientX;point.y=event.clientY;
    if(dx || dy)mouseClick=false;
    if(previous)advance((pinchDistance()-previous)*.02);
    else if(pointers.size===1)look(dx,dy);
  });
  function release(event) {
    if(!pointers.delete(event.pointerId))return;
    element.style.cursor=active?(pointers.size?'grabbing':'grab'):'';
    if(active && mouseClick && event.type==='pointerup')lockMouse();
    mouseClick=false;
  }
  element.addEventListener('pointerup',release);
  element.addEventListener('lostpointercapture',release);
  element.addEventListener('pointercancel',release);
  element.addEventListener('wheel',event=>{
    if(!active || event.ctrlKey)return;
    const unit=event.deltaMode===1?16:event.deltaMode===2?element.clientHeight:1;
    advance(THREE.MathUtils.clamp(-event.deltaY*unit*.012,-3,3));
    event.preventDefault();
  },{passive:false});
  element.addEventListener('contextmenu',event=>{if(active)event.preventDefault();});
  return {
    get active(){return active;},
    start,stop,advance,
    update(now){
      const dt=Math.min(Math.max((now-lastTime)/1000,0),.05);lastTime=now;
      if(!active || !keys.size)return;
      camera.getWorldDirection(direction);right.crossVectors(direction,camera.up).normalize();
      movement.set(0,0,0);
      movement.addScaledVector(direction,Number(keys.has('KeyW'))-Number(keys.has('KeyS')));
      movement.addScaledVector(right,Number(keys.has('KeyD'))-Number(keys.has('KeyA')));
      movement.y+=Number(keys.has('KeyE')||keys.has('Space'))-Number(keys.has('KeyQ')||keys.has('KeyC'));
      const speed=keys.has('ShiftLeft')||keys.has('ShiftRight')?27:9;
      if(movement.lengthSq())camera.position.addScaledVector(movement.normalize(),speed*dt);
    }
  };
}
