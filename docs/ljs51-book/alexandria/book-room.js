// Adapted from Alexandria Mouseion by Ethan Mollick (MIT). See LICENSE.
import * as THREE from 'three';
import { buildInteriors } from './interiors.js';

// The upstream Book Room, isolated from its courtyard and city.
export function createBookRoom() {
  const scene = new THREE.Scene();
  scene.background = new THREE.Color('#bed8df');
  const colliders = [];
  const batches = new Map();
  const geometries = new Map();
  const materials = new Map();
  const temporary = new THREE.Object3D();
  const frameStack = [new THREE.Matrix4()];
  const up = new THREE.Vector3(0, 1, 0);
  let randomState = 812507;
  const random = () => { randomState = (Math.imul(randomState, 1664525) + 1013904223) >>> 0; return randomState / 4294967296; };
  const between = (a, b) => a + random() * (b - a);
  const TAU = Math.PI * 2;
  function canvasTexture(size, draw) {
    const canvas = document.createElement('canvas');
    canvas.width = canvas.height = size;
    draw(canvas.getContext('2d'), size);
    const texture = new THREE.CanvasTexture(canvas);
    texture.colorSpace = THREE.SRGBColorSpace;
    texture.wrapS = texture.wrapT = THREE.RepeatWrapping;
    texture.anisotropy = 8;
    return texture;
  }
  const stoneTexture = canvasTexture(512, (ctx, n) => {
    ctx.fillStyle = '#e2d3b9'; ctx.fillRect(0, 0, n, n);
    for (let i = 0; i < 28000; i++) {
      const tone = random() > 0.5 ? 255 : 89;
      ctx.fillStyle = `rgba(${tone},${tone - 7},${tone - 18},${between(.015, .095)})`;
      ctx.fillRect(random() * n, random() * n, between(.2, 2.1), between(.2, 1.5));
    }
    for (let i = 0; i < 60; i++) {
      ctx.strokeStyle = `rgba(120,103,75,${between(.01, .038)})`;
      ctx.lineWidth = between(.4, 1.6); ctx.beginPath();
      const x = random() * n, y = random() * n;
      ctx.moveTo(x, y); ctx.bezierCurveTo(x + 24, y + 3, x + 37, y - 12, x + 100, y + 1); ctx.stroke();
    }
  });
  const plasterTexture = canvasTexture(256, (ctx, n) => {
    ctx.fillStyle = '#ede5d2'; ctx.fillRect(0, 0, n, n);
    for (let i = 0; i < 16000; i++) {
      ctx.fillStyle = random() > .6 ? 'rgba(147,123,87,.045)' : 'rgba(255,254,237,.07)';
      ctx.fillRect(random() * n, random() * n, between(.2, 2.2), between(.2, 2.2));
    }
  });
  const woodTexture = canvasTexture(512, (ctx, n) => {
    ctx.fillStyle = '#a5825c'; ctx.fillRect(0, 0, n, n);
    for (let i = 0; i < 640; i++) {
      ctx.strokeStyle = `rgba(${random() > .45 ? '37,22,12' : '187,145,90'},${between(.015, .16)})`;
      ctx.lineWidth = between(.3, 2.3); ctx.beginPath();
      const x = random() * n;
      ctx.moveTo(x, 0); ctx.bezierCurveTo(x + between(-18, 18), n / 3, x + between(-10, 10), n * .7, x + between(-6, 6), n); ctx.stroke();
    }
    for (const x of [0, 127, 255, 383, 510]) {
      ctx.fillStyle = 'rgba(28,18,9,.15)'; ctx.fillRect(x, 0, 2, n);
    }
  });
  const terraTexture = canvasTexture(256, (ctx, n) => {
    ctx.fillStyle = '#b97550'; ctx.fillRect(0, 0, n, n);
    for (let i = 0; i < 14000; i++) {
      ctx.fillStyle = random() > .5 ? 'rgba(234,172,117,.08)' : 'rgba(58,29,20,.045)';
      ctx.fillRect(random() * n, random() * n, between(.3, 2), between(.4, 2));
    }
  });
  const papyrusTexture = canvasTexture(512, (ctx, n) => {
    ctx.fillStyle = '#e7c995'; ctx.fillRect(0, 0, n, n);
    for (let i = 0; i < 1300; i++) {
      ctx.strokeStyle = `rgba(128,94,46,${between(.01, .105)})`;
      ctx.lineWidth = between(.2, 1.2); const y = random() * n;
      ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(n, y + between(-2, 2)); ctx.stroke();
    }
    for (let i = 0; i < 400; i++) {
      ctx.fillStyle = 'rgba(249,227,175,.13)'; ctx.fillRect(random() * n, 0, between(.4, 1.1), n);
    }
  });
  const writtenPapyrus = canvasTexture(512, (ctx, n) => {
    ctx.drawImage(papyrusTexture.image, 0, 0);
    ctx.fillStyle = '#493625'; ctx.font = '15px Georgia, serif';
    const lines = [
      'ΜΗΝΙΝΑΕΙΔΕΘΕΑΠΗΛΗΙΑΔΕΩ', 'ΑΧΙΛΗΟΣΟΥΛΟΜΕΝΗΝΗΜΥΡΙ',
      'ΑΧΑΙΟΙΣΑΛΓΕΕΘΗΚΕΠΟΛΛΑΣ', 'ΔΙΦΘΙΜΟΥΣΨΥΧΑΣΑΙΔΙΠΡΟΙΑΨΕΝ',
      'ΗΡΩΩΝΑΥΤΟΥΣΔΕΕΛΩΡΙΑΤΕΥΧΕ', 'ΚΥΝΕΣΣΙΝΟΙΩΝΟΙΣΙΤΕΠΑΣΙ',
    ];
    for (let col = 0; col < 2; col++) for (let row = 0; row < 18; row++) {
      ctx.globalAlpha = between(.65, .89);
      ctx.fillText(lines[row % lines.length], 25 + col * 247, 44 + row * 23, 210);
    }
    ctx.globalAlpha = 1;
  });
  const rollEndTexture = canvasTexture(128, (ctx, n) => {
    ctx.fillStyle = '#e3c48e'; ctx.fillRect(0, 0, n, n);
    ctx.strokeStyle = 'rgba(89,60,27,.48)'; ctx.lineWidth = 1.15; ctx.beginPath();
    for (let a = 0; a < TAU * 9; a += .06) {
      const r = 3 + a / (TAU * 9) * 58;
      const x = 64 + Math.cos(a) * r, y = 64 + Math.sin(a) * r;
      if (!a) ctx.moveTo(x, y); else ctx.lineTo(x, y);
    }
    ctx.stroke(); ctx.fillStyle = '#75603e'; ctx.beginPath(); ctx.arc(64, 64, 2.8, 0, TAU); ctx.fill();
  });
  const fabricTexture = canvasTexture(128, (ctx, n) => {
    ctx.fillStyle = '#eee4cb'; ctx.fillRect(0, 0, n, n);
    for (let i = 0; i < n; i += 3) {
      ctx.fillStyle = 'rgba(84,62,36,.10)'; ctx.fillRect(i, 0, .6, n); ctx.fillRect(0, i, n, .6);
      ctx.fillStyle = 'rgba(255,255,239,.22)'; ctx.fillRect(i + 1, 0, .7, n);
    }
  });
  const contactTexture = canvasTexture(128, (ctx) => {
    const gradient = ctx.createRadialGradient(64, 64, 0, 64, 64, 63);
    gradient.addColorStop(0, 'rgba(27,20,12,.44)'); gradient.addColorStop(.4, 'rgba(27,20,12,.28)'); gradient.addColorStop(1, 'rgba(27,20,12,0)');
    ctx.fillStyle = gradient; ctx.fillRect(0, 0, 128, 128);
  });
  const mosaicTexture = canvasTexture(512, (ctx, n) => {
    ctx.fillStyle = '#d0c3a6'; ctx.fillRect(0, 0, n, n);
    const cell = 8;
    for (let y = 0; y < n; y += cell) for (let x = 0; x < n; x += cell) {
      const edge = Math.min(x, y, n - cell - x, n - cell - y);
      const dx = x - n / 2, dy = y - n / 2, d = Math.hypot(dx, dy);
      let shade = '#d6c8ab';
      if (edge < 16 || edge > 36 && edge < 46) shade = '#77644e';
      if (edge > 18 && edge < 32 && (Math.floor(x / 24) + Math.floor(y / 24)) % 2 === 0) shade = '#9c6348';
      if (d > 119 && d < 136 || d > 35 && d < 48) shade = '#9c6348';
      if (d < 121 && d > 48 && Math.sin(Math.atan2(dy, dx) * 8 + d * .018) > .70) shade = '#536d66';
      ctx.fillStyle = shade; ctx.globalAlpha = between(.78, 1);
      ctx.fillRect(x + .5, y + .5, cell - 1.2, cell - 1.2);
    }
    ctx.globalAlpha = 1;
  });

  function material(name, color, map, properties = {}) {
    const mat = new THREE.MeshStandardMaterial({color, map: map || null, roughness: .88, ...properties});
    materials.set(name, mat); return mat;
  }
  material('stone', '#f5ebd6', stoneTexture, {roughness:.91,bumpMap:stoneTexture,bumpScale:.025});
  material('paving', '#eee4d2', stoneTexture, {roughness:.96,bumpMap:stoneTexture,bumpScale:.018});
  material('plaster', '#fff7e3', plasterTexture, {roughness:.96,bumpMap:plasterTexture,bumpScale:.015});
  material('ochre', '#c49a68', plasterTexture);
  material('rust', '#b4694a', plasterTexture);
  material('blue', '#67847a', plasterTexture);
  material('terra', '#e0a783', terraTexture);
  material('terraDark', '#a96d4b', terraTexture);
  material('wood', '#f0dfbf', woodTexture, {roughness:.82,bumpMap:woodTexture,bumpScale:.012});
  material('darkWood', '#c6ae8d', woodTexture, {roughness:.87,bumpMap:woodTexture,bumpScale:.010});
  material('papyrus', '#fff0cb', papyrusTexture);
  material('inkPapyrus', '#fff2d4', writtenPapyrus, {side:THREE.DoubleSide});
  material('rollEnd', '#ffebc2', rollEndTexture);
  material('bronze', '#7b6743', null, {metalness:.58, roughness:.49});
  material('linen', '#efe0ba', fabricTexture, {side:THREE.DoubleSide});
  material('linenRust', '#b85f42', fabricTexture);
  material('mat', '#b9a171', fabricTexture);
  material('mosaic', '#ffffff', mosaicTexture, {roughness:.92});
  material('black', '#352b21', null, {roughness:.72});
  materials.set('contact', new THREE.MeshBasicMaterial({map:contactTexture, transparent:true, depthWrite:false, opacity:.65, side:THREE.DoubleSide}));
  geometries.set('box', new THREE.BoxGeometry(1, 1, 1));
  geometries.set('plane', new THREE.PlaneGeometry(1, 1));
  geometries.set('cylinder', new THREE.CylinderGeometry(1, 1, 1, 12));
  geometries.set('cone', new THREE.CylinderGeometry(.72, 1, 1, 12));
  geometries.set('circle', new THREE.CircleGeometry(1, 20));
  geometries.set('torus', new THREE.TorusGeometry(1, .04, 6, 24));
  geometries.set('handle', new THREE.TorusGeometry(1, .14, 6, 16, Math.PI * 1.55));
  geometries.set('amphora', new THREE.LatheGeometry([
    new THREE.Vector2(.11, 0), new THREE.Vector2(.14, .06), new THREE.Vector2(.17, .16),
    new THREE.Vector2(.32, .38), new THREE.Vector2(.38, .64), new THREE.Vector2(.34, .82),
    new THREE.Vector2(.19, .97), new THREE.Vector2(.13, 1.04), new THREE.Vector2(.13, 1.19),
    new THREE.Vector2(.17, 1.21), new THREE.Vector2(.17, 1.25), new THREE.Vector2(.12, 1.25),
    new THREE.Vector2(.105, 1.16)
  ], 24));

  function place(geo, mat, x, y, z, sx = 1, sy = 1, sz = 1, rx = 0, ry = 0, rz = 0, tint) {
    const key = `${geo}|${mat}`;
    if (!batches.has(key)) batches.set(key, {geo, mat, items:[]});
    temporary.position.set(x, y, z); temporary.rotation.set(rx, ry, rz); temporary.scale.set(sx, sy, sz); temporary.updateMatrix();
    const matrix = temporary.matrix.clone().premultiply(frameStack[frameStack.length - 1]);
    batches.get(key).items.push({matrix, tint:tint==null?undefined:tint.isColor?tint:new THREE.Color(tint)});
  }
  const box = (mat, x, y, z, w, h, d, ry = 0, tint) => place('box', mat, x, y, z, w, h, d, 0, ry, 0, tint);
  function within(x, y, z, yaw, draw) {
    const transform = new THREE.Matrix4().makeRotationY(yaw); transform.setPosition(x, y, z);
    frameStack.push(frameStack[frameStack.length - 1].clone().multiply(transform)); draw(); frameStack.pop();
  }
  function rod(mat, a, b, radius, geometry = 'cylinder') {
    const aa = new THREE.Vector3(...a), bb = new THREE.Vector3(...b), direction = bb.clone().sub(aa);
    temporary.position.copy(aa.add(bb).multiplyScalar(.5)); temporary.quaternion.setFromUnitVectors(up, direction.clone().normalize());
    temporary.scale.set(radius, direction.length(), radius); temporary.updateMatrix();
    const key = `${geometry}|${mat}`;
    if (!batches.has(key)) batches.set(key, {geo:geometry, mat, items:[]});
    batches.get(key).items.push({matrix:temporary.matrix.clone().premultiply(frameStack[frameStack.length - 1])});
  }
  function collider(x, z, w, d, height = 6.2, furniture = false) {
    colliders.push({minX:x-w/2, maxX:x+w/2, minZ:z-d/2, maxZ:z+d/2, height, ...(furniture ? {furniture:true} : {})});
  }
  function contact(x, z, w, d) { place('plane', 'contact', x, .018, z, w, d, 1, -Math.PI/2); }
  function floor(x, z, w, d, tileW = 2.25, tileD = 1.5, mat = 'paving') {
    const cols = Math.ceil(w / tileW), rows = Math.ceil(d / tileD), tw = w / cols, td = d / rows;
    for (let iz = 0; iz < rows; iz++) for (let ix = 0; ix < cols; ix++) {
      const value = between(.94, 1.045), tint = new THREE.Color(value, value * .997, value * .987);
      box(mat, x - w/2 + (ix+.5)*tw, -.032, z-d/2+(iz+.5)*td, tw-.021, .07, td-.021, 0, tint);
    }
  }
  function wallSegment(axis, fixed, start, end, bottom, top, paint = 'rust', collision = true) {
    const length = end-start; if (length < .01 || top-bottom < .01) return;
    const x = axis === 'x' ? fixed : (start+end)/2;
    const z = axis === 'x' ? (start+end)/2 : fixed;
    const w = axis === 'x' ? .52 : length, d = axis === 'x' ? length : .52;
    box('plaster', x, (bottom+top)/2, z, w, top-bottom, d);
    if (bottom < 1.2 && top > .13) {
      const low = Math.max(bottom, .13), high = Math.min(top, 1.13);
      if (high > low) box(paint, x, (low+high)/2, z, w+.021, high-low, d+.021);
    }
    if (bottom < .14) box('stone', x, .08, z, w+.065, .16, d+.065);
    if (bottom < 1.16 && top > 1.18) box('ochre', x, 1.18, z, w+.03, .085, d+.03);
    if (collision && bottom < 1.75) collider(x, z, w, d, top);
  }
  const architecturalWalls=[];
  function wall(axis, fixed, start, end, openings = [], paint = 'rust', height = 6.2) {
    architecturalWalls.push({axis,fixed,start,end,height,thickness:.52,
      trim:{jambWidth:.20,lintelOverhang:.275,lintelTop:.23,sillOverhang:.175,sillDrop:.065},
      openings:openings.map(opening=>({center:opening.center,width:opening.width,bottom:opening.bottom||0,height:opening.height||3.5}))});
    let cursor = start;
    for (const opening of [...openings].sort((a,b) => a.center-b.center)) {
      const left = opening.center-opening.width/2, right = opening.center+opening.width/2;
      wallSegment(axis, fixed, cursor, left, 0, height, paint);
      const bottom = opening.bottom || 0, top = bottom + (opening.height || 3.5);
      wallSegment(axis, fixed, left, right, 0, bottom, paint);
      wallSegment(axis, fixed, left, right, top, height, paint, false);
      const x = axis === 'x' ? fixed : opening.center, z = axis === 'x' ? opening.center : fixed;
      within(x, 0, z, axis === 'x' ? Math.PI/2 : 0, () => {
        box('stone', -opening.width/2-.10, (bottom+top)/2, 0, .20, top-bottom, .68);
        box('stone', opening.width/2+.10, (bottom+top)/2, 0, .20, top-bottom, .68);
        box('stone', 0, top+.11, 0, opening.width+.55, .24, .73);
        if (bottom > 0) {
          box('stone', 0, bottom, 0, opening.width+.35, .13, .83);
          for (let v = -opening.width/2+.18; v < opening.width/2; v += .28) box('wood', v, (top+bottom)/2, 0, .035, top-bottom-.05, .035);
          for (const f of [.27,.74]) box('wood',0,bottom+(top-bottom)*f,0,opening.width,.034,.037);
        }
      });
      cursor = right;
    }
    wallSegment(axis, fixed, cursor, end, 0, height, paint);
    box('stone', axis === 'x' ? fixed : (start+end)/2, height-.04, axis === 'x' ? (start+end)/2 : fixed,
      axis === 'x' ? .65 : end-start+.12, .19, axis === 'x' ? end-start+.12 : .65);
  }

  function pedimentGeometry(name, width, rise) {
    if (!geometries.has(name)) {
      const geometry = new THREE.BufferGeometry();
      geometry.setAttribute('position',new THREE.Float32BufferAttribute([-width/2,0,0,width/2,0,0,0,rise,0, -width/2,0,-.22,0,rise,-.22,width/2,0,-.22],3));
      geometry.setAttribute('uv',new THREE.Float32BufferAttribute([0,0,1,0,.5,1,0,0,.5,1,1,0],2));
      geometry.computeVertexNormals(); geometries.set(name,geometry);
    }
  }
  function roof(x, z, width, depth, eave = 6.5, rise = 1.8, yaw = 0, name = 'roof') {
    const slope = Math.atan2(rise,width/2), side = Math.hypot(width/2,rise);
    const gableName = `${name}-${width}-${rise}`; pedimentGeometry(gableName,width,rise);
    within(x, 0, z, yaw, () => {
      for (const sign of [-1,1]) {
        place('box','wood',sign*width/4,eave+rise/2-.17,0,side+.23,.13,depth+.3,0,0,-sign*slope);
        place('box','terra',sign*width/4,eave+rise/2,0,side+.36,.18,depth+.7,0,0,-sign*slope);
        for (let zz = -depth/2-.24; zz <= depth/2+.3; zz += .62) {
          rod('terraDark',[sign*(width/2+.10),eave+.10,zz],[0,eave+rise+.12,zz],.061,'cylinder');
        }
        rod('stone',[sign*(width/2+.13),eave-.05,-depth/2-.38],[0,eave+rise-.05,-depth/2-.38],.09);
        rod('stone',[sign*(width/2+.13),eave-.05,depth/2+.38],[0,eave+rise-.05,depth/2+.38],.09);
      }
      rod('terraDark',[0,eave+rise+.13,-depth/2-.40],[0,eave+rise+.13,depth/2+.40],.125);
      place(gableName,'plaster',0,eave,-depth/2+.02);
      place(gableName,'plaster',0,eave,depth/2-.02,1,1,1,0,Math.PI);
      for(const end of [-1,1])box('plaster',0,eave-.20,end*(depth/2-.14),width-.30,.42,.32);
      for (let zz = -depth/2+.4; zz < depth/2; zz += 2.6) box('darkWood',0,eave-.30,zz,width,.21,.18);
    });
  }
  function mat(x,z,w,d,colour='mat',yaw=0) {
    within(x,0,z,yaw,() => {
      box(colour,0,.027,0,w,.035,d);
      box('linenRust',0,.05,-d/2+.09,w-.10,.008,.045);
      box('linenRust',0,.05,d/2-.09,w-.10,.008,.045);
      for(let xx=-w/2+.08;xx<w/2;xx+=.11) {
        box('linen',xx,.032,-d/2-.035,.018,.018,.09);
        box('linen',xx,.032,d/2+.035,.018,.018,.09);
      }
    });
  }
  function amphora(x,y,z,size=1,colour='terraDark') {
    within(x,y,z,between(-.25,.25),() => {
      place('amphora',colour,0,0,0,size,size,size);
      for(const s of [-1,1]) place('handle',colour,s*.245*size,.995*size,0,.16*size,.225*size,.16*size,0,0,s<0?Math.PI*.35:-Math.PI*.15);
      place('circle','black',0,1.18*size,0,.105*size,.105*size,1,-Math.PI/2);
    });
  }
  function rolledPapyrus(x,y,z,radius=.085,length=.45,yaw=0,tag=false) {
    // Ordinary Greek literary rolls were commonly around 20–30 cm high;
    // a few larger rolls are retained, without making every sheet monumental.
    length *= .64;
    within(x,y,z,yaw,() => {
      place('cylinder','papyrus',0,0,0,radius,length,radius,Math.PI/2,0,0,new THREE.Color(between(.88,1),between(.90,1),between(.86,.98)));
      place('circle','rollEnd',0,0,length/2+.002,radius,radius,1);
      place('circle','rollEnd',0,0,-length/2-.002,radius,radius,1,0,Math.PI);
      if(tag) {
        place('torus','linen',0,0,.02,radius*1.01,radius*1.01,radius*1.01);
        box('papyrus',radius*.48,-radius*.75,length/2+.016,.048,.13,.011,.12);
      }
    });
  }
  function openRoll(x,y,z,yaw=0,scale=1) {
    within(x,y,z,yaw,() => {
      place('plane','inkPapyrus',0,.011,0,.82*scale,.34*scale,1,-Math.PI/2);
      rolledPapyrus(-.44*scale,.046*scale,0,.048*scale,.54*scale,0,false);
      box('papyrus',.418*scale,.03*scale,0,.023*scale,.038*scale,.34*scale);
    });
  }
  function cupboard(x,z,yaw=0,width=2.8,height=2.45,rows=5) {
    const depth=.73;
    within(x,0,z,yaw,() => {
      contact(0,0,width*1.7,1.9);
      box('darkWood',0,height/2,-depth/2,width,height,.09);
      for(const s of [-1,1]) {
        box('wood',s*(width/2-.07),height/2,0,.13,height+.06,depth);
        box('bronze',s*(width/2-.07),.20,depth/2+.012,.085,.085,.02);
      }
      box('wood',0,height+.04,.01,width+.14,.14,depth+.13);
      box('wood',0,.15,0,width,.19,depth);
      for(let r=0;r<=rows;r++) {
        const yy=.27+r*(height-.31)/rows;
        box('wood',0,yy,0,width-.2,.07,depth);
        if(r===rows)continue;
        for(let div=1;div<4;div++) box('wood',-width/2+div*width/4,yy+(height-.31)/rows/2,0,.048,(height-.31)/rows,depth-.03);
        for(let k=0;k<4;k++) {
          const start=-width/2+(k+.5)*width/4;
          const count=Math.floor(between(2,4));
          for(let n=0;n<count;n++) {
            const rr=between(.062,.087);
            rolledPapyrus(start+(n-(count-1)/2)*.17,yy+.08+rr,.15+between(-.025,.035),rr,between(.42,.56),between(-.035,.035),random()>.66);
          }
          if(random()>.4) rolledPapyrus(start+between(-.09,.09),yy+.265,.14,.065,.46,0,false);
        }
      }
      // A single closed lower storage panel; the exposed rolls are not modern spines.
      box('wood',0,.175,.41,width-.27,.19,.045);
    });
    const side=Math.abs(Math.sin(yaw))>.5;
    collider(x,z,side?depth:width,side?width:depth,height,true);
  }
  function stool(x,z,yaw=0) {
    within(x,0,z,yaw,() => {
      box('wood',0,.45,0,.55,.10,.45);
      for(const xx of [-.2,.2]) for(const zz of [-.15,.15]) box('wood',xx,.225,zz,.058,.44,.058);
      box('darkWood',0,.18,0,.44,.052,.06);
    });
    collider(x,z,.57,.49,.5,true);
  }
  function table(x,z,yaw=0,width=2.4,depth=1.25,height=.88,writing=true) {
    within(x,0,z,yaw,() => {
      contact(0,0,width*1.4,depth*1.8);
      box('wood',0,height,0,width,.12,depth);
      box('darkWood',0,height-.16,0,width-.12,.18,depth-.12);
      for(const xx of [-width/2+.18,width/2-.18]) for(const zz of [-depth/2+.15,depth/2-.15]) {
        place('cone','wood',xx,height/2-.08,zz,.062,height-.12,.062);
      }
      box('darkWood',0,.25,0,width-.2,.065,.11);
      if(writing) {
        openRoll(-.20,height+.075,-.015,-.08,1);
        rolledPapyrus(width/2-.31,height+.16,.1,.09,.53,.15,true);
        place('cylinder','black',.43,height+.12,-.32,.071,.085,.071);
        place('torus','terra',.43,height+.167,-.32,.073,.073,.073,Math.PI/2);
        rod('wood',[.28,height+.09,.31],[.66,height+.095,.18],.009);
        box('darkWood',-.79,height+.079,.31,.32,.034,.22,.08);
        box('black',-.79,height+.100,.31,.27,.008,.17,.08);
      }
    });
    const side=Math.abs(Math.sin(yaw))>.5;
    collider(x,z,side?depth:width,side?width:depth,height+.08,true);
  }

  floor(-28, 0, 14, 26);
  const sideWindows=[{center:-8,width:2.0,bottom:3.4,height:1.45},{center:0,width:2.0,bottom:3.4,height:1.45},{center:8,width:2.0,bottom:3.4,height:1.45}];
  wall('x',-21,-13,13,[{center:0,width:4.2,height:3.9}]);
  wall('x',-35,-13,13,sideWindows);
  wall('z',-13,-35,-21,[{center:-28,width:2.2,bottom:3.45,height:1.4}]);
  wall('z',13,-35,-21,[]);
  roof(-28,0,14.9,26.9,6.48,2.15,0,'bookHall');
  // Book room: human-height cupboards, tied rolls, working tables, no codices.
  for(const z of [-9,-4.5,4.5,9]) cupboard(-34.25,z,Math.PI/2,3.1,2.46,5);
  cupboard(-34.25,0,Math.PI/2,4.4,2.86,6);
  cupboard(-29.8,-12.27,0,3.4,2.52,5);cupboard(-24.8,-12.27,0,2.8,2.46,5);
  cupboard(-30,12.25,Math.PI,3.4,2.46,5);cupboard(-25,12.25,Math.PI,2.8,2.42,5);
  const readingTables = [-5.8, 5.8].map(z => {
    table(-27.3, z, 0, 3.2, 1.4);
    return new THREE.Box3().setFromCenterAndSize(
      new THREE.Vector3(-27.3, .88, z), new THREE.Vector3(3.2, .12, 1.4));
  });
  stool(-27.2,-4.55);stool(-28.2,7.1);stool(-25.8,7.1,.2);
  mat(-28.0,.2,6.5,4.4);
  box('mosaic',-28.0,.036,.2,4.0,.018,3.9);
  amphora(-22.1,0,10.5,.80);amphora(-22.3,0,-10.2,.76);
  box('wood',-31.9,.34,9.5,1.4,.63,.8);
  for(const xx of [-32.3,-31.7]) box('bronze',xx,.35,9.91,.07,.45,.026);
  rolledPapyrus(-31.9,.80,9.5,.13,.70,.17,true);
  collider(-31.9,9.5,1.4,.8,.7,true);

  // Ground visible through the openings and fill for the isolated room.
  box('paving', -28, -.10, 0, 34, .12, 40);
  scene.add(new THREE.HemisphereLight('#e5eafa', '#b58c62', 1.8));
  const daylight = new THREE.DirectionalLight('#ffefd0', 1.65);
  daylight.position.set(-9, 12, 7);
  scene.add(daylight);
  for (const z of [-7, 7]) {
    const light = new THREE.PointLight('#ffe7be', 24, 14);
    light.position.set(-28, 4.8, z);
    scene.add(light);
  }
  buildInteriors({THREE, scene, architecturalWalls, within, place, box, materials, material, canvasTexture});
  // Batch repeated scrolls and architectural details by geometry and material.
  for(const batch of batches.values()) {
    const mesh=new THREE.InstancedMesh(geometries.get(batch.geo),materials.get(batch.mat),batch.items.length);
    mesh.name=`${batch.mat}-${batch.geo}`;
    for(let i=0;i<batch.items.length;i++) {
      mesh.setMatrixAt(i,batch.items[i].matrix);
      if(batch.items[i].tint)mesh.setColorAt(i,batch.items[i].tint);
    }
    mesh.instanceMatrix.needsUpdate=true;
    if(mesh.instanceColor)mesh.instanceColor.needsUpdate=true;
    mesh.computeBoundingSphere();
    scene.add(mesh);
  }
  return { scene, colliders, readingTables };
}
