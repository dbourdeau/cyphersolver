import * as THREE from 'three';
import inlay from './zahiriyya/niche-inlay.json' with { type: 'json' };
import wallCarvings from './zahiriyya/wall-carving.json' with { type: 'json' };
import nicheVolumes from './zahiriyya/niche-volumes.json' with { type: 'json' };
import volumes from './zahiriyya/volumes.json' with { type: 'json' };
import crestOutline from './zahiriyya/crest.json' with { type: 'json' };

// Coordinates are in leaf heights. Figure 5 (1046 × 756) gives the two
// horizontal vanishing directions, but no absolute architectural scale.
export function furnishLibrary(world, renderer, anisotropy) {
  const scene=new THREE.Group();
  scene.position.set(7.1,-4.15,-20.4);
  world.add(scene);
  const manager=new THREE.LoadingManager();
  const loader=new THREE.TextureLoader(manager).setPath(new URL('./zahiriyya/', import.meta.url).href);
  function texture(file) {
    const map = loader.load(file + '.jpg');
    map.colorSpace = THREE.SRGBColorSpace;
    map.anisotropy = anisotropy;
    return map;
  }
  const wood = new THREE.MeshStandardMaterial({color:0x776451,roughness:.71});
  const dark = new THREE.MeshStandardMaterial({color:0x302c29,roughness:.85});
  const mineral=texture('mineral');
  const marble = new THREE.MeshStandardMaterial({map:mineral,color:0xc2b5a1,roughness:.64});
  const edge = new THREE.MeshStandardMaterial({color:0x80664f,roughness:.74});
  const probeType=renderer.extensions.has('EXT_color_buffer_float')?THREE.HalfFloatType:THREE.UnsignedByteType;
  const reflection=new THREE.WebGLCubeRenderTarget(256,{type:probeType,generateMipmaps:true,minFilter:THREE.LinearMipmapLinearFilter});
  const glass=new THREE.ShaderMaterial({
    transparent:true,depthWrite:false,
    uniforms:{roomReflection:{value:reflection.texture}, scatterGain:{value:1}, roomInverse:{value:new THREE.Matrix4()},
      daylightPosition:{value:new THREE.Vector3()}, roomBasis:{value:new THREE.Matrix3()}, probeCenter:{value:new THREE.Vector3()}},
    vertexShader:`varying vec3 sight; varying vec3 normalWorld; varying vec2 paneUV;
      void main(){vec4 p=modelMatrix*vec4(position,1.); sight=p.xyz-cameraPosition;paneUV=uv;
      normalWorld=normalize(mat3(modelMatrix)*normal);gl_Position=projectionMatrix*viewMatrix*p;}`,
    fragmentShader:`uniform samplerCube roomReflection;uniform float scatterGain;uniform mat4 roomInverse;uniform mat3 roomBasis;
      uniform vec3 probeCenter;uniform vec3 daylightPosition;varying vec2 paneUV;varying vec3 sight;varying vec3 normalWorld;
      void main(){vec3 v=normalize(sight),n=normalize(normalWorld);
      float incidence=max(.12,abs(dot(v,n)));
      float reflectance=.16+.79*pow(1.-incidence,4.);
      vec3 worldPoint=sight+cameraPosition;
      vec3 tangent=normalize(vec3(n.z,0.,-n.x)+vec3(.0001,0.,0.));
      float u=dot(tangent,worldPoint),h=worldPoint.y;
      float ripple=.016*sin(7.4*u+1.6*sin(.91*h))+.004*sin(22.6*u-.9*h);
      vec3 warped=normalize(n+tangent*ripple+vec3(0.,.009*sin(3.1*h+.75*u),0.));
      vec3 point=(roomInverse*vec4(sight+cameraPosition,1.)).xyz;
      vec3 ray=mat3(roomInverse)*reflect(v,warped);
      vec3 farPlane=mix(vec3(-28.,0.,-1.),vec3(28.,29.,52.),step(vec3(0.),ray));
      vec3 distanceToWall=(farPlane-point)/(ray+vec3(.00001));
      float t=min(distanceToWall.x,min(distanceToWall.y,distanceToWall.z));
      vec3 lookup=roomBasis*(point+max(t,0.)*ray-probeCenter);
      vec3 light=textureCube(roomReflection,lookup).rgb;
      vec2 border=min(paneUV,1.-paneUV);
      float rim=1.-smoothstep(.01,.15,min(border.x,border.y));
      float dust=.041+.032*rim+.009*sin(4.3*u+1.6*sin(2.6*h));
      vec3 toWindow=daylightPosition-worldPoint;
      float irradiance=min(7.,430./max(dot(toWindow,toWindow),1.))*abs(dot(n,normalize(toWindow)));
      float opacity=1.-(1.-reflectance)*exp(-(.105+dust)/incidence);
      vec3 scatter=vec3(.50,.48,.43)*dust*irradiance*scatterGain;
      gl_FragColor=vec4((reflectance*light+scatter)/opacity,opacity);
      #include <tonemapping_fragment>
      #include <colorspace_fragment>
      }`
  });
  const nicheReflection=new THREE.WebGLCubeRenderTarget(256,{type:probeType,generateMipmaps:true,minFilter:THREE.LinearMipmapLinearFilter});
  const nicheGlass=glass.clone();
  nicheGlass.uniforms.roomReflection.value=nicheReflection.texture;
  nicheGlass.uniforms.scatterGain.value=.36;
  const boxGeo = new THREE.BoxGeometry();
  function box(parent,mat,x,y,z,w,h,d) {
    const mesh=new THREE.Mesh(boxGeo,mat);
    mesh.position.set(x,y,z); mesh.scale.set(w,h,d); parent.add(mesh); return mesh;
  }
  function frame(x,z,yaw) {
    const g=new THREE.Group();g.position.set(x,0,z);g.rotation.y=yaw;scene.add(g);return g;
  }
  const cabinet=frame(5.40978,8.83043,-1.01852);
  const rear=frame(-19.92839,-20.23226,.55227);
  // Only the inside face of this tall aisle post falls in the plate.
  const aislePost=mount(rear,-5.59,8.90);
  box(aislePost,wood,0,13.57,0,1.03,27.14,.94);
  for(const [y,h,w] of [[.15,.30,1.24],[.37,.14,1.12],[3.25,.11,1.06],[15.05,.08,1.05]])
    box(aislePost,edge,0,y,0,w,h,w*.94);
  const upholsteryMat=new THREE.MeshStandardMaterial({color:0x47433d,roughness:.95});
  // The two dark upholstered chair backs have timber arms and a rolled crest.
  for(const [x,angle] of [[7.63,-.15],[10.27,.25]]){
    const chair=mount(rear,x,1.17,angle);
    box(chair,wood,0,1.80,1.07,2.41,.27,2.04);
    box(chair,upholsteryMat,0,2.00,1.03,2.34,.32,2.00);
    for(const side of [-1,1]){
      box(chair,wood,side*1.04,2.25,.16,.17,4.48,.19);
      box(chair,wood,side*1.04,.98,1.93,.17,1.96,.19);
      const arm=new THREE.CatmullRomCurve3([[.22,3.24],[.68,3.12],[1.38,2.81],[1.86,2.87],[1.97,2.39],[1.93,1.81]]
        .map(([z,y])=>new THREE.Vector3(side*1.09,y,z)));
      chair.add(new THREE.Mesh(new THREE.TubeGeometry(arm,20,.105,8,false),wood));
    }
    const back=new THREE.Shape();
    back.moveTo(-1.04,2.19);back.lineTo(-1.13,4.30);
    back.bezierCurveTo(-.95,4.65,.98,4.67,1.13,4.35);back.lineTo(1.04,2.19);back.closePath();
    const pad=new THREE.Mesh(new THREE.ExtrudeGeometry(back,{depth:.18,bevelEnabled:true,bevelThickness:.05,bevelSize:.06,bevelSegments:2}),upholsteryMat);
    chair.add(pad);
    for(const dx of [-.65,-.30,.03,.36,.69])box(chair,wood,dx,3.37,.183,.033,1.90,.035);
  }
  // Side rooms are outside the photograph. Carry the long cabinet's joinery
  // and the rear wall's marble and mosaic courses around the enclosure.
  // A low passage opens beside the arched niche. Keep the thickness of
  // its stone reveals visible from the chairs and down the aisle.
  for(const [left,right] of [[-28,7.32],[13.45,28]])
    box(rear,marble,(left+right)/2,14.5,-1.3,right-left,29,.7);
  box(rear,marble,10.385,20.97,-1.3,6.13,16.06,.7);
  const passage=mount(rear,10.385,-1.45);
  for(const side of [-1,1])box(passage,marble,side*3.12,6.46,-2.05,.46,12.94,4.8);
  box(passage,dark,0,6.46,-4.45,6.08,12.94,.22);
  box(passage,marble,0,13.1,-2.05,6.55,.48,4.8);
  const hanging=new THREE.PlaneGeometry(2.98,4.81,28,25);
  const folds=hanging.attributes.position;
  for(let i=0;i<folds.count;i++){
    const x=folds.getX(i),y=folds.getY(i);
    const sag=(2.405-y)/4.81;
    folds.setXYZ(i,x+.07*sag*Math.sin(x*3.1),y+sag*(.24*x+.12*x*x),
      .09*Math.sin(x*7.3+.58*sag)+.042*Math.sin(x*13.2-1.9*sag)+.21*sag*sag);
  }
  hanging.computeVertexNormals();
  const curtain=new THREE.Mesh(hanging,new THREE.MeshStandardMaterial({map:mineral,color:0x696258,roughness:.99,side:THREE.DoubleSide}));
  curtain.position.set(8.98,9.42,-.66);rear.add(curtain);
  box(rear,wood,8.98,11.98,-.66,3.26,.16,.22);
  box(passage,marble,1.65,6.74,-1.66,2.52,.65,.4);
  box(passage,marble,.71,3.46,-1.66,.58,6.57,.4);
  const pale=new THREE.MeshStandardMaterial({map:mineral,color:0xd2bd9c,roughness:.83});
  const basalt=new THREE.MeshStandardMaterial({map:mineral,color:0x574c42,roughness:.82});
  const shellWall=(x,z,angle,width)=>{
    const g=new THREE.Group();g.position.set(x,0,z);g.rotation.y=angle;rear.add(g);
    box(g,pale,0,14.5,-.42,width,29,.8);
    for(const [y,h,mat] of [[.4,.8,basalt],[2.7,.18,marble],[8.8,.27,basalt],[9.2,.37,marble],[17,.31,basalt],[23.7,.26,marble],[26.3,.25,wood]]) {
      box(g,mat,0,y,.02,width,h,.17);
    }
    for(const y of [22.5,22.74,25.88,26.17])
      box(g,y<23?basalt:marble,0,y,.09,width,.13,.28);
    return g;
  };
  const west=shellWall(-28,25,Math.PI/2,54);
  const east=shellWall(28,25,-Math.PI/2,54);
  const south=shellWall(0,52,Math.PI,56);
  const ceilingPlaster=new THREE.MeshStandardMaterial({map:mineral,color:0xdad4c8,emissive:0xa69e92,roughness:.97});
  box(rear,ceilingPlaster,0,29,25,57,.6,55);
  for(let z=8;z<53;z+=4.9) {
    box(rear,edge,0,28.4,z,56,.76,.52);
    for(const x of [-26.8,26.8])box(rear,wood,x,27.85,z,2.4,.45,.65);
  }
  for(let x=-24;x<=24;x+=4)box(rear,dark,x,28.9,25,.18,.28,54);
  const matting=texture('floor-weave');
  matting.wrapS=matting.wrapT=THREE.RepeatWrapping;matting.repeat.set(15,14);
  const floorMat=new THREE.MeshStandardMaterial({map:matting,color:0xb1a8a0,roughness:1});
  box(rear,floorMat,0,-.087,25,65,.17,60).receiveShadow=true;

  const carpet=new THREE.MeshStandardMaterial({map:texture('carpet'),roughness:1});
  // Position the runner by intersecting its four photographed corners with
  // the floor. Its repeated woven niches follow the direction of the warp.
  const rugPoints=[[24,583],[264,551],[350,610],[22,673]];
  const rg=new THREE.BufferGeometry();
  rg.setAttribute('position',new THREE.Float32BufferAttribute(rugPoints.flatMap(([u,v])=>{
    const z=7.87*860/(v-415);return [(u-523)*z/860,.03,23.6-z];
  }),3));
  rg.setAttribute('uv',new THREE.Float32BufferAttribute([0,1,1,1,1,0,0,0],2));
  rg.setIndex([0,2,1,0,3,2]);rg.computeVertexNormals();
  const runner=carpet.clone();runner.map=texture('prayer-runner');runner.side=THREE.DoubleSide;
  const rug=new THREE.Mesh(rg,runner);rug.receiveShadow=true;scene.add(rug);
  const deskRug=box(world,carpet,0,-4.113,0,12,.045,9);
  deskRug.rotation.y=rear.rotation.y;
  // Group the thousands of stationary boards, volumes and hardware by
  // material, so orbiting the library does not add a draw call per book.
  const grain=texture('walnut');
  const timber=new THREE.MeshStandardMaterial({map:grain,roughness:.66});
  const polished=timber.clone();
  // Cabinet walnut is burnished on its projecting rails and softer on the
  // unfinished interior. Keep this finish independent of the writing desk.
  polished.color.setRGB(.652,.933,1.291);
  polished.roughness=.59;
  polished.emissive.setHex(0x343431);
  const footMat=polished.clone();footMat.color.multiplyScalar(.52);
  // The base posts have broad flat faces, with a narrow chamfer at
  // each corner that catches the light under the projecting sill.
  const shaftOutline=new THREE.Shape(), corner=.10, radius=.50;
  [[-radius+corner,-radius],[radius-corner,-radius],[radius,-radius+corner],
    [radius,radius-corner],[radius-corner,radius],[-radius+corner,radius],
    [-radius,radius-corner],[-radius,-radius+corner]].forEach(([x,y],i)=>shaftOutline[i?'lineTo':'moveTo'](x,y));
  shaftOutline.closePath();
  const shaft=new THREE.ExtrudeGeometry(shaftOutline,{depth:3.0,bevelEnabled:true,bevelThickness:.05,bevelSize:.035,bevelSegments:2});
  shaft.rotateX(-Math.PI/2);
  const leather=new THREE.MeshStandardMaterial({roughness:.78});
  leather.color.setScalar(1.206);
  const pageEdge=new THREE.MeshStandardMaterial({map:texture('stack-paper'),roughness:.92});
  pageEdge.color.setScalar(1.116);
  const brass=new THREE.MeshStandardMaterial({color:0xb59559,metalness:.37,roughness:.52});
  // Sample the material in room units, so wear and mottling stay attached
  // to the joinery, floor and stone from every direction.
  function agedSurface(material,strength,scale){
    material.onBeforeCompile=shader=>{
      shader.vertexShader='varying vec3 finishPosition;\n'+shader.vertexShader.replace('#include <project_vertex>',`
        vec4 finishPoint=vec4(transformed,1.0);
        #ifdef USE_INSTANCING
          finishPoint=instanceMatrix*finishPoint;
        #endif
        finishPosition=(modelMatrix*finishPoint).xyz;
        #include <project_vertex>`);
      shader.fragmentShader=`varying vec3 finishPosition;
        float finishHash(vec3 p){
          p=fract(p*vec3(.1031,.11369,.13787));
          p+=dot(p,p.yxz+19.19);
          return fract((p.x+p.y)*p.z);
        }
        float finishNoise(vec3 p){
          vec3 c=floor(p),f=fract(p); f=f*f*(3.-2.*f);
          vec2 j=vec2(0.,1.);
          return mix(mix(mix(finishHash(c+j.xxx),finishHash(c+j.yxx),f.x),
                         mix(finishHash(c+j.xyx),finishHash(c+j.yyx),f.x),f.y),
                     mix(mix(finishHash(c+j.xxy),finishHash(c+j.yxy),f.x),
                         mix(finishHash(c+j.xyy),finishHash(c+j.yyy),f.x),f.y),f.z);
        }
      `+shader.fragmentShader.replace('#include <color_fragment>',`
        #include <color_fragment>
        vec3 p=finishPosition*${scale.toFixed(3)};
        float patina=.54*finishNoise(p)+.29*finishNoise(3.8*p)+.17*finishNoise(11.7*p);
        diffuseColor.rgb*=1.+(patina-.50)*${strength.toFixed(3)};
      `);
    };
    material.customProgramCacheKey=()=>`aged-${strength}-${scale}`;
  }
  agedSurface(polished,1.36,1.4); agedSurface(footMat,1.39,1.6);
  agedSurface(floorMat,.30,1.05); agedSurface(marble,.70,1.9); agedSurface(pale,.9,1.8);
  agedSurface(leather,.92,5.4); agedSurface(pageEdge,.86,7.2);
  const batches=new Map(), pose=new THREE.Object3D(), transform=new THREE.Matrix4();
  let currentCase=null;
  let seed=1899;
  function random(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;}
  function part(parent,mat,color,x,y,z,w,h,d,angle=0){
    pose.position.set(x,y,z);pose.rotation.set(0,angle,0);pose.scale.set(w,h,d);pose.updateMatrix();
    parent.updateWorldMatrix(true,false);
    transform.multiplyMatrices(parent.matrixWorld,pose.matrix);
    // Keep each cabinet cullable when its aisle is behind the visitor.
    const zone=currentCase || parent;
    if(!batches.has(zone))batches.set(zone,new Map());
    const materials=batches.get(zone);
    if(!materials.has(mat))materials.set(mat,[]);
    materials.get(mat).push([transform.clone(),new THREE.Color(color)]);
  }
  function mount(parent,x,z,angle=0) {
    const g=new THREE.Group();g.position.set(x,0,z);g.rotation.y=angle;parent.add(g);return g;
  }
  // Some covered volumes have taken a set over an uneven pile. The page
  // block and both boards follow one continuous bent section.
  function bowedBoard(parent,material,tone,w,h,d,base,rise){
    const section=new THREE.Shape();
    const height=x=>base+rise*(1-Math.pow(Math.abs(x-.64)/(x<.64?.64:.36),1.18));
    for(let i=0;i<=12;i++){
      const x=i/12;section[i?'lineTo':'moveTo']((x-.5)*w,height(x));
    }
    for(let i=12;i>=0;i--){const x=i/12;section.lineTo((x-.5)*w,height(x)+h);}
    section.closePath();
    const geo=new THREE.ExtrudeGeometry(section,{depth:d,bevelEnabled:false});
    geo.translate(0,0,-d/2);
    const finish=material.clone();finish.color.multiply(tone);
    const piece=new THREE.Mesh(geo,finish);parent.add(piece);
  }
  const palette=[0x625044,0x483d34,0x48473d,0x635248,0x574c43,0x736352];
  // One joinery pattern for the recorded island and every inferred cabinet.
  // X follows the cornice. Z=0 is the outside of the glazed doors.
  const panes=[], flapBatches=[];
  // The plate cuts off the far end post. Carry the cabinet past the
  // last visible pile so that the post cannot occlude the photographed glass.
  const islandDepth=8.55;
  function caseFace(g,left,width,bays,depth,measured=false,island=false){
    currentCase=g;
    const flapParts=[];flapBatches.push(flapParts);
    const bay=width/bays;
    const rail=(x,y,z,w,h,d,tone=0xb89e88)=>part(g,polished,tone,x,y,z,w,h,d);
    const mid=left+width/2;
    rail(mid,11.66,-depth,island?width-2*Math.min(depth,1.80):width,15.55,.17,0x705943);
    rail(mid,1.85,-depth+.08,width,3.4,.23,0x928e86);
    for(const [y,h,over] of [[.15,.28,.1],[3.45,.14,.22],[3.65,.24,.34],[3.87,.16,.20],[4.05,.19,.12],[10.62,.28,.14],[10.83,.085,.19],[17.08,.16,.10],[18.93,.12,.12],[19.10,.18,.21],[19.30,.13,.32]])
      if(!island || y>4.1)rail(mid,y,-depth/2+.04,width+over,h,depth+over);
    for(const [y,z,h,d,tone] of [[3.42,.105,.11,.24,0xb3a697],[3.57,.16,.13,.21,0xc9bfae],
      [3.70,.198,.09,.16,0xb8aa9a],[3.78,.223,.055,.095,0xd8c9b7],[3.89,.17,.09,.14,0xc6b7a7],
      [4.01,.13,.06,.14,0xcec2b0]]) if(!island)rail(mid,y,z,width+.24,h,d,tone);
    for(let i=0;i<=bays;i++){
      const x=left+i*bay;
      // Both faces of a freestanding case meet at one turned corner foot.
      if(!island || i<bays){
        const foot=mount(g,x+(island && i>0?-.35:0),island?.045:-.12);
        const pillar=new THREE.Mesh(shaft,footMat);
        pillar.position.y=island?.57:.31;pillar.scale.set(1,island?.89:1,island?1.13:1.24);foot.add(pillar);
        for(const [y,h,w] of [[.14,.17,1.13],[.27,.09,1.04],[3.31,.20,1.06],[3.43,.08,1.13]])
          part(foot,polished,0xb2a89a,0,island && y<1?y+.26:y,0,w,h,w*1.23);
      }
      if(!island || (i>0 && i<bays)) rail(x,11.62,-depth/2,.22,15.25,depth);
      if(island && (i===0 || i===bays))continue;
      rail(x,11.62,.04,.36,15.25,.19);
      for(const y of [4.19,10.57,18.91])
        rail(x,y,.15,.58,.22,.20,0xd2bc9f);
      for(const dx of [-.115,.115])rail(x+dx,11.62,.135,.036,15.19,.045,0xd0b8a0);
    }
    const endDoor=bays===1;
    const w=bay/2;
    // Widths of the glass, measured between the inner edges of the stiles.
    const lights=endDoor ? [[1.24,3.80],[4.37,7.16]] :
      [[-20.55,-17.96],[-17.46,-14.98],[-13.66,-11.12],[-10.64,-8.05],[-6.67,-4.10],[-3.59,-.96]];
    const refWidth=endDoor?7.3:21.7,datum=endDoor?0:-21.7;
    const clearances=Array.from({length:2*bays},(_,i)=>{
      if(endDoor && island)return i===0?[left+1.24,left+3.80]:[left+4.37,left+width-.85];
      const idx=Math.floor((i+.5)*lights.length/(2*bays));
      return lights[idx].map(v=>left+(i+(v-datum)*lights.length/refWidth-idx)*w);
    });
    for(let i=0;i<2*bays;i++){
      const x=left+(i+.5)*w;
      const [clearLeft,clearRight]=clearances[i];
      const clearWidth=clearRight-clearLeft,center=(clearRight+clearLeft)/2;
      const outerLeft=i===0?left:(clearances[i-1][1]+clearLeft)/2+.009;
      const outerRight=i===2*bays-1?left+width:(clearRight+clearances[i+1][0])/2-.009;
      for(const [lo,hi,split] of [[4.12,10.45,endDoor?7.23:7.36],[10.83,17.02,endDoor?13.87:13.73]]){
        for(const [a,b,lip] of [[outerLeft,clearLeft,clearLeft],[clearRight,outerRight,clearRight]]){
          if(b>a)rail((a+b)/2,(lo+hi)/2,-.012,b-a,hi-lo,.19);
          rail(lip,(lo+hi)/2,.055,.063,hi-lo-.07,.066,0xc6b7a4);
        }
        for(const y of [lo+.10,split,hi-.10]){
          rail(center,y,.006,clearWidth+.08,.16,.20);
          rail(center,y-.083,.066,clearWidth+.04,.037,.045,0xcdb396);
        }
        for(const [bottom,top] of [[lo+.18,split-.11],[split+.11,hi-.18]]){
          const pane=box(g,glass,center,(bottom+top)/2,-.085,clearWidth+.05,top-bottom,.018);
          panes.push(pane);
        }
        for(const hinge of [lo+.52,hi-.52])part(g,brass,0xb49a77,x-w/2+.13,hinge,.114,.076,.23,.04);
        part(g,brass,0xbba07a,x+w/2-.26,split-.30,.134,.077,.14,.055);
      }
      rail(x,18.01,-.12,w-.18,1.64,.23);
      rail(x,18.01,.012,w-.54,1.17,.12,0x997d62);
      part(g,leather,0x7e786b,x,18.01,.087,w*.43,.68,.024);
      part(g,pageEdge,0xf8f2e2,x,18.01,.107,w*.39,.62,.016);
    }
    {
      const narrow=bays===1;
      const contents=volumes[narrow?'end':'front'];
      const refWidth=narrow?7.30:21.7;
      const refLeft=narrow?0:-21.7;
      const ratio=narrow && island?1:width/refWidth;
      for(const level of contents.levels)
        rail(mid,level-.055,-depth/2-.20,width-.45,.11,depth-.53,0xa89375);
      for(const [refX,base,refW,h,tilt,recordedValue,binding] of contents.books){
        const cx=left+(refX-refLeft)*ratio;
        const w=refW*ratio;
        const value=measured?recordedValue:75+((Math.round(refX*29+base*7)+4000)%90);
        const depthOfBook=Math.min(depth-.52,w*(1.47+.35*random()));
        const faceZ=-.32+(random()-.5)*.078;
        const volume=mount(g,cx,faceZ-depthOfBook/2,(random()-.5)*.084);
        volume.position.y=base+h/2;
        volume.rotation.z=tilt;
        const cover=palette[Math.floor(random()*palette.length)];
        const board=Math.min(.026,h*.095);
        const tone=THREE.MathUtils.clamp((value-29)/157,.05,.99);
        const paper=new THREE.Color().setRGB(tone,tone*.95,tone*.87,THREE.SRGBColorSpace);
        if(typeof binding==='number'){
          const coverTone=new THREE.Color(cover);
          bowedBoard(volume,pageEdge,paper,w,h-2*board,depthOfBook,-h/2+board,binding);
          for(const edge of [-h/2,h/2-board])
            bowedBoard(volume,leather,coverTone,w+.035,board,depthOfBook+.04,edge,binding);
          continue;
        }
        part(volume,pageEdge,paper,0,0,0,w,h-2*board,depthOfBook);
        if(binding==='spine'){
          const bindingTone=paper.clone().multiplyScalar(.70);
          part(volume,leather,bindingTone,0,0,depthOfBook/2,w+.017,h,.053);
          for(const dx of [-.34,.34])
            part(volume,leather,bindingTone,dx*w,0,depthOfBook/2+.033,.022,h*.94,.018);
        }
        const spineSide=bays===1?-1:1;
        const spineLeather=new THREE.Color(cover).multiplyScalar(.60);
        part(volume,leather,spineLeather,spineSide*w/2,0,0,.027,h,depthOfBook+.022);
        for(const side of [-1,1])
          part(volume,leather,cover,0,side*(h-board)/2,0,w+.023,board,depthOfBook+.035);
        // A wrapper overlaps the fore-edge on some bundles. The triangular
        // tongue has its own thickness and turns with the volume in any view.
        if(random()<.76 && binding!=='spine'){
          const flapTone=paper.clone().multiplyScalar(.20+random()*.19);
          const flapWidth=w*(.18+.20*random());
          pose.position.set((random()-.5)*w*.34,h*.48,depthOfBook/2+.015);
          pose.rotation.set(0,0,(random()-.5)*.19);
          pose.scale.set(flapWidth,h*(.49+.30*random()),.013);
          pose.updateMatrix();volume.updateWorldMatrix(true,false);
          flapParts.push([new THREE.Matrix4().multiplyMatrices(volume.matrixWorld,pose.matrix),flapTone]);
        }
        g.remove(volume);
      }
    }
    if(measured){
      const tagMat=new THREE.MeshStandardMaterial({color:0xcfc9b4,roughness:.83});
      const tag=new THREE.Mesh(new THREE.CylinderGeometry(.17,.17,.017,12),tagMat);
      tag.rotation.x=Math.PI/2;tag.position.set(bays===1?2.68:-3.28,4.76,.16);
      g.add(tag);
    }
    if(!island) for(const x of [left,left+width])rail(x,11.58,-depth/2,.17,15.1,depth);
    currentCase=null;
  }
  // The island stands on a continuous deck. Its projecting sill wraps
  // round the end post, with the same profile on all four elevations.
  const sillWood=polished.clone();sillWood.vertexColors=true;
  agedSurface(sillWood,1.13,1.72);
  function islandMoulding(profile){
    const positions=[],colors=[],uv=[],indices=[];
    const corners=[[0,0,0],[-21.7,0,1],[-21.7,-islandDepth,2],[0,-islandDepth,3]];
    function rim(offset){
      // With the corners at the structural posts, offset is the true
      // overhang along both cabinet axes, including at the rounded returns.
      const ring=[];
      for(const [x,z,quarter] of corners){
        for(let j=0;j<=8;j++){
          const a=(quarter+j/8)*Math.PI/2;
          ring.push([x+offset*Math.cos(a),z+offset*Math.sin(a)]);
        }
      }
      return ring;
    }
    for(let n=0;n<profile.length-1;n++){
      const [base,lo,shade]=profile[n], [top,hi]=profile[n+1];
      const low=rim(lo),high=rim(hi),first=positions.length/3;
      for(let i=0;i<=low.length;i++){
        const j=i%low.length;
        positions.push(low[j][0],base,low[j][1],high[j][0],top,high[j][1]);
        colors.push(shade,shade,shade,shade,shade,shade);
        uv.push(i/low.length,0,i/low.length,1);
        if(i<low.length){
          const k=first+2*i;
          indices.push(k,k+1,k+2,k+2,k+1,k+3);
        }
      }
    }
    for(const [y,offset,shade,winding] of [[...profile[0],-1],[...profile.at(-1),1]]){
      const pts=rim(offset),center=positions.length/3;
      positions.push(-10.85,y,-islandDepth/2);uv.push(.5,.5);colors.push(shade,shade,shade);
      pts.forEach(([x,z],i)=>{
        positions.push(x,y,z);colors.push(shade,shade,shade);
        uv.push((x+21.7+offset)/(21.7+2*offset),(z+islandDepth+offset)/(islandDepth+2*offset));
        const a=center+1+i,b=center+1+(i+1)%pts.length;
        indices.push(center,winding>0?b:a,winding>0?a:b);
      });
    }
    const geo=new THREE.BufferGeometry();
    geo.setAttribute('position',new THREE.Float32BufferAttribute(positions,3));
    geo.setAttribute('uv',new THREE.Float32BufferAttribute(uv,2));
    geo.setAttribute('color',new THREE.Float32BufferAttribute(colors,3));
    geo.setIndex(indices);geo.computeVertexNormals();
    cabinet.add(new THREE.Mesh(geo,sillWood));
  }
  islandMoulding([[.015,1.04,.46],[.19,1.04,.60],[.245,1.02,.81],[.31,.96,.92]]);
  islandMoulding([[3.34,.50,.66],[3.40,.52,.67],[3.43,.66,.78],[3.50,.70,.82],
    [3.54,.80,1.05],[3.60,.83,1.04],[3.64,.78,.80],[3.68,.75,1.0],
    [3.78,.68,1.12],[3.88,.64,1.06],[3.94,.68,1.10],[4.00,.68,1.0],
    [4.04,.56,.89],[4.10,.55,1.08],[4.14,.46,1.02]]);
  // The glass doors close against a common solid post. Its curved return
  // connects the two stiles that meet above each moulded corner.
  const cornerSection=new THREE.Shape();
  cornerSection.moveTo(-.94,-.95);cornerSection.lineTo(.42,-.95);
  cornerSection.lineTo(.42,-.16);cornerSection.quadraticCurveTo(.42,.40,-.16,.40);
  cornerSection.lineTo(-.94,.40);cornerSection.closePath();
  const postGeo=new THREE.ExtrudeGeometry(cornerSection,{depth:1,bevelEnabled:false,curveSegments:14});
  postGeo.rotateX(-Math.PI/2);
  const postPosition=postGeo.attributes.position,postUV=postGeo.attributes.uv;
  for(let i=0;i<postPosition.count;i++)
    postUV.setXY(i,postPosition.getY(i),.50+.27*(postPosition.getX(i)+postPosition.getZ(i)));

  const cornerTimber=polished.clone();
  cornerTimber.color.multiplyScalar(.34);agedSurface(cornerTimber,1.12,1.49);
  for(const [x,z,sx,sz] of [[0,0,1,1],[-21.7,0,-1,1],[0,-islandDepth,1,-1],[-21.7,-islandDepth,-1,-1]]){
    const pillar=mount(cabinet,x,z);
    pillar.scale.set(sx,1,-sz);
    const post=new THREE.Mesh(postGeo,cornerTimber);
    post.position.y=4.11;post.scale.y=15.16;pillar.add(post);
    for(const [y,h,scale] of [[4.12,.10,1.10],[4.22,.074,1.04],[10.59,.15,1.045],[19.05,.16,1.06]]){
      const collar=new THREE.Mesh(postGeo,cornerTimber);
      collar.position.y=y;collar.scale.set(scale,h,scale);pillar.add(collar);
    }
    for(const [a,b] of [[-.83,-.408],[-.64,-.408],[-.55,-.408],[-.22,-.408],[.428,.35],[.428,.73],[.428,.83]]){
      const bead=new THREE.Mesh(new THREE.CylinderGeometry(.029,.029,15.0,8),cornerTimber);
      bead.position.set(a,11.77,b);pillar.add(bead);
    }
  }
  caseFace(cabinet,-21.7,21.7,3,2.93,true,true);
  caseFace(mount(cabinet,0,0,Math.PI/2),0,islandDepth,1,2.1,true,true);
  caseFace(mount(cabinet,0,-islandDepth,Math.PI),0,21.7,3,2.93,false,true);
  caseFace(mount(cabinet,-21.7,-islandDepth,-Math.PI/2),0,islandDepth,1,2.1,false,true);
  box(cabinet,timber,-10.85,19.32,-islandDepth/2,21.85,.22,islandDepth+.1);
  for(const side of [west,east])for(const x of [-13,11])
    caseFace(mount(side,x,2.35),-9.5,19,3,2.18);
  for(const x of [-16,16])caseFace(mount(south,x,2.35),-8.5,17,3,2.18);
  caseFace(mount(rear,-17,2.35),-7.8,15.6,2,2.18);
  caseFace(mount(rear,20,2.35),-6.9,13.8,2,2.18);
  // Build the striped voussoirs and recessed lunette as separately lit solids.
  function relief(parent,shape,mat,z,depth) {
    const geo=new THREE.ExtrudeGeometry(shape,{depth,bevelEnabled:false,curveSegments:16});
    const m=new THREE.Mesh(geo,mat);m.position.z=z;parent.add(m);return m;
  }
  // Surveyed joints of the pointed arch in the wall plane. Each pair
  // terminates at a different depth along the outer and inner curves.
  const outerJoints=[[-5.198,16.818],[-5.198,17.704],[-5.176,18.4],[-5.134,19.37],[-5.05,20.256],[-4.923,21.269],[-4.502,22.218],[-3.743,23.041],[-3.047,23.695],[-2.161,24.264],[-1.255,24.707],[-0.285,25.066],[0.98,25.066],[1.993,24.728],[2.899,24.306],[3.827,23.758],[4.502,23.041],[5.176,22.26],[5.682,21.374],[6.189,20.425],[6.505,19.539],[6.695,18.59],[6.842,17.704],[6.884,16.966]];
  const innerJoints=[[-4.375,16.839],[-4.228,17.683],[-4.143,18.4],[-4.017,19.138],[-3.848,19.898],[-3.511,20.615],[-3.068,21.248],[-2.583,21.796],[-1.971,22.26],[-1.36,22.619],[-0.601,22.935],[0.095,23.188],[0.58,23.188],[1.381,22.893],[2.035,22.577],[2.688,22.197],[3.216,21.691],[3.7,21.163],[4.164,20.573],[4.481,19.855],[4.691,19.075],[4.839,18.295],[4.881,17.683],[4.881,16.966]];
  const archCurve=points=>new THREE.SplineCurve(points.map(([x,y])=>new THREE.Vector2(x,y)));
  const outerCurve=archCurve(outerJoints),innerCurve=archCurve(innerJoints);
  function ringSegment(inside,outside,start,end,steps){
    const loop=[];
    for(let j=0;j<=steps;j++)loop.push(inside.getPoint(start+(end-start)*j/steps));
    for(let j=steps;j>=0;j--)loop.push(outside.getPoint(start+(end-start)*j/steps));
    return new THREE.Shape(loop);
  }
  const archDark=new THREE.MeshStandardMaterial({map:mineral,color:0x908b83,roughness:.79});
  const archLight=new THREE.MeshStandardMaterial({map:mineral,color:0xe5dfd3,roughness:.81});
  agedSurface(archDark,1.08,3.9);agedSurface(archLight,.86,3.0);
  const nStones=outerJoints.length-1;
  for(let j=0;j<nStones;j++){
    const voussoir=ringSegment(innerCurve,outerCurve,(j+.008)/nStones,(j+.992)/nStones,5);
    relief(rear,voussoir,j%2?archDark:archLight,-.58,.87);
  }
  const enlarge=(sx,sy)=>archCurve(outerJoints.map(([x,y])=>[.34+(x-.34)*sx,16.85+(y-16.85)*sy]));
  const outerBead=enlarge(1.014,1.025),outerBand=enlarge(1.12,1.134);
  const archRim=new THREE.MeshStandardMaterial({map:mineral,color:0xc0b5a6,roughness:.76});
  agedSurface(archRim,1.18,3.0);
  relief(rear,ringSegment(outerCurve,outerBead,0,1,98),archLight,-.60,.93);
  relief(rear,ringSegment(outerBead,outerBand,0,1,98),archRim,-.66,.92);
  const nicheField=new THREE.Shape(innerCurve.getPoints(110));
  nicheField.closePath();
  relief(rear,nicheField,new THREE.MeshStandardMaterial({color:0x414438,roughness:.78}),-.77,.13);
  for(const sign of [-1,1]) for(let i=0;i<9;i++)
    box(rear,marble,sign*5.63,(i+.5)*16.57/9,-.11,1.28,16.57/9-.025,1.02);
  const inset=mount(rear,0,-.1);
  // Three full-height lights with five close-set shelves in the smaller case.
  part(inset,timber,0x736454,0,10.22,-.64,9.7,12.36,.15);
  const insetFlaps=[];flapBatches.push(insetFlaps);
  for(const x of [-4.81,-1.60,1.60,4.81]){
    part(inset,timber,0xa09787,x,10.23,.01,.34,12.42,.24);
    for(const side of [-1,1])part(inset,timber,0xc5b9a3,x+side*.16,10.23,.11,.043,12.38,.075);
  }
  for(let k=0;k<5;k++){
    const y=4.06+2.46*k;
    part(inset,timber,0xaf9985,0,y,-.23,9.78,k===3?.30:.17,1.12);
    for(let j=0;j<3;j++){
      const x=(j-1)*3.21;
      panes.push(box(inset,nicheGlass,x,y+1.24,.002,2.98,2.24,.017));
      const divided=j===0 && k<3;
      if(divided)part(inset,timber,0xb8a493,x+.35,y+1.24,.02,.10,2.33,.15);
      const widths=divided?[1.65,.79]:[1.22,1.34];
      const centers=divided?[-.56,.92]:[-.72,.73];
      for(let stack=0;stack<2;stack++){
        let base=y+.12;
        const count=divided && stack===1 ? 11 : 6+(j+k+stack)%3;
        const h=(1.79+.35*random())/count;
        for(let n=0;n<count;n++){
          const value=nicheVolumes[k][j][Math.min(6,Math.floor(n*7/count))];
          const w=widths[stack]*(.83+.17*random());
          const xx=x+centers[stack]+(random()-.5)*.14+.083*Math.sin(n*.72+j+k);
          const tone=new THREE.Color().setRGB(value/222,value/226,value/239,THREE.SRGBColorSpace);
          part(inset,pageEdge,tone,xx,base+h/2,-.43,w,h-.026,.65);
          part(inset,leather,palette[(n+j+stack)%palette.length],xx,base+h,-.43,w+.035,.029,.69);
          if((n+k+stack)%4!==0){
            const offset=(stack===0?-.20:.14)+.07*Math.sin(n*.68);
            pose.position.set(xx+w*offset,base+h-.013,-.086);
            pose.rotation.set(0,0,.12*Math.sin(n+j));
            pose.scale.set(w*.27,h*.82,.012);
            pose.updateMatrix();inset.updateWorldMatrix(true,false);
            insetFlaps.push([new THREE.Matrix4().multiplyMatrices(inset.matrixWorld,pose.matrix),tone.clone().multiplyScalar(.25)]);
          }
          base+=h;
        }
      }
      if((j===2 || j===1 && k%2===0) && (j+k)%3!==2)
        part(inset,pageEdge,0xe6d8be,x+.12,y+1.28,.035,.23,.19,.018);
    }
  }
  part(inset,timber,0x9f8875,0,16.49,-.18,9.8,.24,1.02);
  // The divan follows the shallow hollow between the raised end cushions.
  const cushionMat=new THREE.MeshStandardMaterial({color:0xb4a696,roughness:.98});
  function upholstery(base,thickness,centerDip,depth,mat) {
    const profile=new THREE.Shape();
    profile.moveTo(-4.50,base+.30);
    profile.bezierCurveTo(-3.55,base-.03,-1.45,base-centerDip,0,base-centerDip);
    profile.bezierCurveTo(1.72,base-centerDip,3.82,base+.04,4.55,base+.37);
    profile.lineTo(4.55,base+thickness+.30);
    profile.bezierCurveTo(2.40,base+thickness-.08,-2.15,base+thickness-centerDip,-4.50,base+thickness+.20);
    profile.closePath();
    const mesh=new THREE.Mesh(new THREE.ExtrudeGeometry(profile,{depth,bevelEnabled:true,bevelSize:.09,bevelThickness:.09,bevelSegments:4,curveSegments:20}),mat);
    mesh.position.set(-.03,.38,-.18);mesh.scale.x=1.12;rear.add(mesh);
  }
  upholstery(.10,1.06,.31,1.38,dark);
  upholstery(.20,.14,.24,1.53,wood);
  upholstery(.40,.62,.31,1.58,cushionMat);
  upholstery(1.12,.22,.31,1.60,wood);
  upholstery(1.48,.47,.34,1.52,cushionMat);
  upholstery(2.11,.69,.25,.70,cushionMat);
  for(const sx of [-5.04,5.04]){
    const arm=new THREE.Mesh(new THREE.CapsuleGeometry(.33,1.09,5,12),cushionMat);
    arm.rotation.x=Math.PI/2;arm.position.set(sx,2.81,.60);rear.add(arm);
  }
  for(const x of [-4.34,4.34])for(const z of [.02,1.05])box(rear,wood,x,.65,z,.24,1.28,.24);

  // Polychrome wall panels and repeating foliate inlay. The ornament is
  // built from raised leaves, borders and winding stems around the room.
  const goldStone=new THREE.MeshStandardMaterial({color:0xb3a78a,roughness:.76});
  const porphyry=new THREE.MeshStandardMaterial({color:0x83665b,roughness:.8});
  const greenStone=new THREE.MeshStandardMaterial({color:0x8f927f,roughness:.82});
  const carvedWalnut=new THREE.MeshStandardMaterial({map:grain,color:0x938b7c,roughness:.59});
  agedSurface(carvedWalnut,1.14,2.78);
  function wallCourse(parent,width,offset=0,upperOnly=false){
    for(const [y,h,mat] of [[15.8,.24,basalt],[16.1,.19,pale],[18.5,.25,marble],
      [21.7,.18,basalt],[22.1,.28,pale],[24.7,.16,goldStone],[27.3,.18,goldStone],[27.68,.28,pale]])
      if(!upperOnly || y>25)box(parent,mat,offset,y,.04,width,h,.18);
    const friezeBase=22.46,friezeTop=27.68;
    box(parent,greenStone,offset,(friezeBase+friezeTop)/2,parent===rear?-.86:.04,width,friezeTop-friezeBase,.12);
    const relief=ornamentMesh(inlay[1],.032,goldStone);
    const tiles=Math.round(width/5.95);
    const step=width/tiles;
    for(let n=0;n<tiles;n++){
      const segment=relief.clone();
      segment.scale.set(step/5.95,(friezeTop-friezeBase)/2.829,1);
      segment.position.set(offset-width/2+n*step-3.6*segment.scale.x,friezeBase-24.812*segment.scale.y,parent===rear?-.78:.145);
      parent.add(segment);
    }
  }
  for(const g of [west,east,south])wallCourse(g,g===south?56:54);
  wallCourse(rear,56,0,true);
  for(const sign of [-1,1]){
    for(const [y,h,mat] of [[1,.24,basalt],[5.64,.3,pale],[9.32,.52,basalt],[9.86,.22,pale],[10.35,.64,marble],[10.95,.22,basalt],[15.06,.14,pale],[17.75,.13,marble],[18.23,.92,basalt],[18.78,.10,marble],[19.34,1.01,pale],[20.68,1.61,marble],[21.98,.88,pale],[22.44,.12,marble]]){
      if(sign>0 && y<12.94){
        for(const [left,right] of [[6.36,7.32],[13.45,28.04]])
          box(rear,mat,(left+right)/2,y,-.37,right-left,h,.96);
      }else box(rear,mat,sign*17.2,y,-.37,21.68,h,.96);
    }
  }
  // Rectified contours of surviving motifs, extruded as colored stone inlay.
  // Keep their surface fixed in the recess when viewed from the side.
  function ornamentMesh(contours,depth,material){
    const shapes=contours.map(points=>{
      const shape=new THREE.Shape();
      points.forEach(([x,y],i)=>shape[i?'lineTo':'moveTo'](x,y));
      shape.closePath();return shape;
    });
    return new THREE.Mesh(new THREE.ExtrudeGeometry(shapes,{depth,bevelEnabled:false}),material);
  }
  const arabesque=ornamentMesh(inlay[0],.025,new THREE.MeshStandardMaterial({color:0x79796d,roughness:.85}));
  arabesque.position.z=-.59;rear.add(arabesque);
  const incised=new THREE.MeshStandardMaterial({color:0x867d6a,roughness:.87});
  const piercedBorder=ornamentMesh(wallCarvings[0],.016,incised);
  const carvedPanel=ornamentMesh(wallCarvings[1],.023,incised);
  for(const sign of [-1,1]){
    const panel=mount(rear,0,0);panel.scale.x=sign;
    box(panel,marble,6.66,16.42,-.22,1.03,2.54,.74);
    box(panel,basalt,7.55,16.42,-.26,.81,2.51,.79);
    const detail=carvedPanel.clone();detail.position.z=.16;panel.add(detail);
    for(let i=0;i<4;i++){
      const border=piercedBorder.clone();border.position.set(i*5.14,0,.13);panel.add(border);
      const x=11.83+i*5.14;
      for(const [w,h,z,mat] of [[5.12,2.53,-.37,basalt],[4.81,2.21,-.27,marble],
          [4.32,1.73,-.17,porphyry],[3.94,1.36,-.09,marble]])
        box(panel,mat,x,16.42,z,w,h,.20);
    }
  }
  for(const [y,h,mat] of [[12.88,.40,marble],[13.24,.42,basalt],[13.83,.53,marble],[14.38,.43,basalt]])
    box(rear,mat,10.5,y,-.30,7.76,h,.92);
  // Fan-shaped carved crest silhouetted above the photographed far end.
  const crest=new THREE.Shape();crest.moveTo(crestOutline[0][0],19.25);
  for(const [x,y] of crestOutline)crest.lineTo(x,Math.max(y,19.28));
  crest.lineTo(crestOutline.at(-1)[0],19.25);crest.closePath();relief(cabinet,crest,carvedWalnut,-.24,.22);
  // The crest has opposed scrolls with undercut lobes. Trace the curled
  // ribs on both sides of the board so their relief survives an orbit.
  const scrolls=[
    [[8,167],[32,148],[55,140],[73,148],[66,157],[53,154]],
    [[21,171],[63,162],[86,152],[101,130],[106,109],[94,100]],
    [[133,169],[145,145],[140,125],[122,104],[113,83],[125,66],[149,69],[161,87],[151,102],[138,96]],
    [[175,161],[185,139],[180,115],[164,98],[153,76],[159,59],[174,58]],
    [[223,160],[208,133],[202,105],[188,83],[177,52],[169,35]],
    [[233,158],[245,138],[243,117],[228,103],[216,79],[219,60]],
    [[279,162],[270,138],[277,116],[298,110],[312,96],[308,82],[294,79],[285,89],[290,97]],
    [[319,166],[329,149],[329,129],[344,113],[348,92],[339,79]],
    [[349,169],[371,153],[386,151],[402,158],[418,157]],
    [[394,165],[423,145],[449,134],[463,139],[460,149],[450,150]],
    [[454,163],[482,146],[499,136],[524,145],[547,157]]
  ];
  for(const points of scrolls){
    for(const side of [-1,1]){
      const line=new THREE.CatmullRomCurve3(points.map(([px,py],i)=>new THREE.Vector3(
        -22.85+px/65,22.55-py/65,-.13+side*(.128+.029*Math.sin(i*.88)))));
      const rib=new THREE.Mesh(new THREE.TubeGeometry(line,Math.max(16,points.length*5),.068,7,false),carvedWalnut);
      cabinet.add(rib);
    }
  }
  // The shelving stops at regularly spaced stone piers. High openings let
  // light reach the aisle above the cabinet cornices.
  const daylight=new THREE.MeshBasicMaterial({color:0xe4ceb0});
  for(const side of [west,east]){
    for(const x of [-18,0,18]){
      part(side,marble,0xe2cdb1,x,21.38,.10,5.0,5.40,.33);
      part(side,wood,0xb29678,x,21.38,.32,4.62,5.03,.16);
      part(side,daylight,0xffffff,x,21.38,.43,4.35,4.78,.06);
      for(let i=-4;i<=4;i++)part(side,timber,0xc4a57d,x+i*.46,21.38,.50,.065,4.8,.1);
      for(let i=-4;i<=4;i++)part(side,timber,0xc4a57d,x,21.38+i*.52,.51,4.36,.07,.1);
      part(side,marble,0xe2cdb1,x,18.71,.32,5.26,.24,.83);
    }
    for(const x of [-26,-8,11,26]){
      part(side,marble,0xddc8ad,x,12,.10,.72,24,.51);
      for(const y of [1.3,16.85,23.75])part(side,marble,0xe4d1b8,x,y,.21,1.04,.31,.65);
    }
  }
  const nicheLight=new THREE.SpotLight(0xf9f2e3,520,32,1.04,.95,2);
  nicheLight.position.set(-3.5,11.7,8.7);nicheLight.target.position.set(-.3,11.4,0);
  rear.add(nicheLight,nicheLight.target);
  const skylight=new THREE.PointLight(0xf3e8cc,570,80,2);
  skylight.position.set(-17,20,16);rear.add(skylight);
  const cabinetLight=new THREE.SpotLight(0xfff6e9,795,55,1.19,.76,2);
  cabinetLight.position.set(-.86,13.33,15.10);
  cabinetLight.target.position.set(3.7,8.3,7.0);
  scene.add(cabinetLight,cabinetLight.target);
  // The room and its furniture are stationary. Capture their mutual shadows
  // once, keeping the book's moving leaf shadow independent.
  cabinetLight.castShadow=true;
  cabinetLight.shadow.mapSize.set(1024,1024);
  cabinetLight.shadow.camera.near=.8;
  cabinetLight.shadow.camera.far=55;
  cabinetLight.shadow.normalBias=.027;
  cabinetLight.shadow.bias=-.0003;
  cabinetLight.shadow.autoUpdate=false;
  cabinetLight.shadow.needsUpdate=true;
  const endFill=new THREE.PointLight(0xe6ebef,448,37,2);
  endFill.position.set(13.2,12.2,17.9);scene.add(endFill);
  const bounce=new THREE.PointLight(0xffe6c6,115,52,2);
  bounce.position.set(-10,15,31);rear.add(bounce);
  // An inferred double door in the reverse wall, with recessed timber
  // panels, a stone surround and a pierced upper light.
  for(const sign of [-1,1]){
    part(south,timber,0xb8a088,sign*1.58,4.85,.22,3.12,9.7,.36);
    for(const y of [2.2,6.6]) {
      part(south,timber,0xd8bb94,sign*1.58,y,.47,2.64,3.75,.18);
      part(south,timber,0xad8d6c,sign*1.58,y,.60,2.23,3.28,.12);
    }
    part(south,brass,0xe8d29c,sign*.35,4.55,.66,.17,.42,.12);
    part(south,marble,0xf0dfc8,sign*3.48,6,.15,.58,12,.76);
  }
  part(south,marble,0xe3cfb7,0,12.1,.18,7.6,.65,.86);
  const lightPane=new THREE.MeshBasicMaterial({color:0xf2dfb7});
  part(south,lightPane,0xffffff,0,10.85,.14,6.36,2.1,.14);
  for(let i=-7;i<=7;i++)part(south,timber,0x998369,i*.42,10.85,.33,.065,2.14,.1);
  for(let j=0;j<4;j++)part(south,timber,0x998369,0,10.1+j*.5,.34,6.4,.06,.11);

  // Narrow sidelights flank the far door. Daylight reflected in the
  // niche glazing points down this aisle, just beside the freestanding case.
  const windowLight=new THREE.MeshBasicMaterial({color:new THREE.Color(4.8,4.65,4.22)});
  for(const side of [-1,1]){
    const x=side*6.36;
    part(south,marble,0xd4c9b7,x,8.38,.18,2.83,9.22,.54);
    part(south,timber,0xc2ab93,x,8.38,.51,2.50,8.84,.25);
    part(south,windowLight,0xffffff,x,8.38,.68,2.26,8.62,.065);
    for(const dx of [-.68,0,.68])part(south,wood,0x766e5e,x+dx,8.38,.75,.075,8.62,.11);
    for(let y=4.45;y<12.7;y+=1.02)part(south,wood,0x99836b,x,y,.75,2.28,.075,.1);
  }
  // The book and shadow camera use y=0 for the contact plane. Lower the
  // room around it and bring the desktop to that same plane.
  const desk=new THREE.Group();world.add(desk);
  box(desk,timber,0,-.095,0,5.75,.18,3.55).receiveShadow=true;
  box(desk,edge,0,-.22,0,5.58,.08,3.39);
  for(const side of [-1,1]){
    box(desk,timber,0,-.48,side*1.47,5.12,.5,.14);
    box(desk,timber,side*2.52,-.48,0,.14,.5,3.0);
    box(desk,timber,side*2.52,-3.24,0,.14,.20,2.91);
    for(const z of [-1.47,1.47]){
      box(desk,timber,side*2.52,-2.16,z,.24,3.95,.24);
      box(desk,edge,side*2.52,-.96,z,.30,.16,.30);
    }
  }
  // Flush inlay follows the tabletop perimeter; the center receives the manuscript.
  for(const inset of [.11,.15]) for(const side of [-1,1]){
    box(desk,edge,0,-.0017,side*(1.775-inset),5.75-2*inset,.002,.012);
    box(desk,edge,side*(2.875-inset),-.0017,0,.012,.002,3.55-2*inset);
  }
  // The end grain of a gathered text block swells between its boards.
  // A shallow polygonal section rounds the projecting shoulders in silhouette.
  const bookSection=new THREE.Shape();
  const shoulders=[[-.48,-.41],[-.41,-.48],[.27,-.49],[.47,-.44],[.50,-.25],
    [.49,.30],[.42,.43],[.14,.50],[-.30,.47],[-.47,.41],[-.50,.21],[-.50,-.26]];
  shoulders.forEach(([x,y],i)=>bookSection[i?'lineTo':'moveTo'](x,y));bookSection.closePath();
  const blockGeo=new THREE.ExtrudeGeometry(bookSection,{depth:1,bevelEnabled:false});
  blockGeo.translate(0,0,-.5);
  for(const materials of batches.values())for(const [material,items] of materials){
    const mesh=new THREE.InstancedMesh(material===pageEdge?blockGeo:boxGeo,material,items.length);
    items.forEach(([matrix,color],i)=>{mesh.setMatrixAt(i,matrix);mesh.setColorAt(i,color);});
    mesh.castShadow=true;mesh.receiveShadow=true;world.add(mesh);
  }
  scene.traverse(mesh=>{
    if(mesh.isMesh && mesh.material.isMeshStandardMaterial){
      mesh.castShadow=true;mesh.receiveShadow=true;
    }
  });
  const tongue=new THREE.Shape();
  tongue.moveTo(-.5,0);tongue.lineTo(.5,0);tongue.lineTo(.14,-.83);
  tongue.quadraticCurveTo(-.07,-1.07,-.28,-.78);tongue.closePath();
  const flapShape=new THREE.ExtrudeGeometry(tongue,{depth:1,bevelEnabled:false});
  for(const items of flapBatches){
    const flapMesh=new THREE.InstancedMesh(flapShape,leather,items.length);
    items.forEach(([matrix,color],i)=>{flapMesh.setMatrixAt(i,matrix);flapMesh.setColorAt(i,color);});
    world.add(flapMesh);
  }
  // The two glazing locations each capture their own reflected room once.
  manager.onLoad=()=>{
    rear.updateWorldMatrix(true,false);
    for(const pane of panes)pane.visible=false;
    function capture(group,point,target,material){
      const probe=new THREE.CubeCamera(.18,115,target);
      group.localToWorld(probe.position.copy(point));
      (material===nicheGlass?nicheLight:cabinetLight).getWorldPosition(material.uniforms.daylightPosition.value);
      material.uniforms.roomInverse.value.copy(rear.matrixWorld).invert();
      material.uniforms.roomBasis.value.setFromMatrix4(rear.matrixWorld);
      material.uniforms.probeCenter.value.copy(probe.position).applyMatrix4(material.uniforms.roomInverse.value);
      probe.update(renderer,world);
    }
    capture(cabinet,new THREE.Vector3(-10,11,2),reflection,glass);
    capture(inset,new THREE.Vector3(0,9,.8),nicheReflection,nicheGlass);
    // The varnished stiles pick up the same broad window reflections as the
    // adjacent panes. Prefilter the captured room once for the worn finish.
    const filter=new THREE.PMREMGenerator(renderer);
    const reflectedRoom=filter.fromCubemap(reflection.texture);
    for(const surface of [polished,footMat,carvedWalnut,sillWood,cornerTimber]){
      surface.envMap=reflectedRoom.texture;surface.envMapIntensity=.44;
      surface.needsUpdate=true;
    }
    filter.dispose();
    for(const pane of panes)pane.visible=true;
  };
}
