import * as THREE from 'three';
import { carveIslandCrest } from './library-crest.js';
import { leatherFinish, edgeFinish } from './materials.js';
import inlay from './zahiriyya/niche-inlay.json' with { type: 'json' };
import wallCarvings from './zahiriyya/wall-carving.json' with { type: 'json' };
import nicheVolumes from './zahiriyya/niche-volumes.json' with { type: 'json' };
import volumes from './zahiriyya/volumes.json' with { type: 'json' };
import saxonVolumes from './zahiriyya/saxon-volumes.json' with { type: 'json' };
import mihrabInlay from './zahiriyya/mihrab-inlay.json' with { type: 'json' };
import mihrabFlank from './zahiriyya/mihrab-flank.json' with { type: 'json' };

// Keep the interactive book at the origin. Translate the whole surveyed
// room and its reference cameras together to put the desk in the reading aisle.
export const libraryOffset = new THREE.Vector3(-39.860381,0,16.130981);

// Coordinates are in leaf heights. Figure 5 (1046 x 756) gives the two
// horizontal vanishing directions, but no absolute architectural scale.
export function furnishLibrary(world, renderer, anisotropy) {
  const scene=new THREE.Group();
  scene.position.set(7.1,-4.15,-20.4).add(libraryOffset);
  world.add(scene);
  const manager=new THREE.LoadingManager();
  const loader=new THREE.TextureLoader(manager);
  function texture(file) {
    const map = loader.load('zahiriyya/' + file + '.jpg');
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
  // Rectify the striped window against the sill and the start of the
  // curved hood in Saxon. The survey supplies the depth and lower sill.
  const eastWindowSpring=19.10,eastWindowRise=7.38,eastWindowOuterRise=9.28;
  const eastWindowSill=1.46,eastWindowHeight=eastWindowSpring-eastWindowSill;
  const eastWindowMid=(eastWindowSill+eastWindowSpring)/2;
  const glass=new THREE.ShaderMaterial({
    transparent:true,depthWrite:false,
    uniforms:{roomReflection:{value:reflection.texture}, scatterGain:{value:.64}, windowReflection:{value:1}, absorption:{value:.022}, normalReflection:{value:.044}, roomInverse:{value:new THREE.Matrix4()},
      daylightPosition:{value:new THREE.Vector3()}, endDaylight:{value:new THREE.Vector3()}, roomBasis:{value:new THREE.Matrix3()}, probeCenter:{value:new THREE.Vector3()}},
    vertexShader:`varying vec3 sight; varying vec3 normalWorld; varying vec2 paneUV;
      void main(){vec4 p=modelMatrix*vec4(position,1.); sight=p.xyz-cameraPosition;paneUV=uv;
      normalWorld=normalize(mat3(modelMatrix)*normal);gl_Position=projectionMatrix*viewMatrix*p;}`,
    fragmentShader:`uniform samplerCube roomReflection;uniform float scatterGain;uniform float windowReflection;uniform float absorption;uniform float normalReflection;uniform mat4 roomInverse;uniform mat3 roomBasis;
      uniform vec3 probeCenter;uniform vec3 daylightPosition;uniform vec3 endDaylight;varying vec2 paneUV;varying vec3 sight;varying vec3 normalWorld;
      void main(){vec3 v=normalize(sight),n=normalize(normalWorld);
      float incidence=max(.12,abs(dot(v,n)));
      float reflectance=normalReflection+(.95-normalReflection)*pow(1.-incidence,4.);
      vec3 worldPoint=sight+cameraPosition;
      vec3 tangent=normalize(vec3(n.z,0.,-n.x)+vec3(.0001,0.,0.));
      float u=dot(tangent,worldPoint),h=worldPoint.y;
      float ripple=.016*sin(7.4*u+1.6*sin(.91*h))+.004*sin(22.6*u-.9*h);
      vec3 warped=normalize(n+tangent*ripple+vec3(0.,.009*sin(3.1*h+.75*u),0.));
      vec3 point=(roomInverse*vec4(sight+cameraPosition,1.)).xyz;
      vec3 ray=mat3(roomInverse)*reflect(v,warped);
      vec3 farPlane=mix(vec3(-15.56,0.,-1.),vec3(44.65,79.744,64.05),step(vec3(0.),ray));
      if(ray.z>.0001){
        vec3 wallHit=point+ray*(55.35-point.z)/ray.z;
        bool withinWindow=(abs(wallHit.x+1.)<8. || abs(wallHit.x-29.2)<8.)
                          && wallHit.y>1.46 && wallHit.y<17.35;
        if(!withinWindow)farPlane.z=55.35;
      }
      vec3 distanceToWall=(farPlane-point)/(ray+vec3(.00001));
      float t=min(distanceToWall.x,min(distanceToWall.y,distanceToWall.z));
      vec3 lookup=roomBasis*(point+max(t,0.)*ray-probeCenter);
      vec3 light=textureCube(roomReflection,lookup).rgb;
      // Resolve the two tall window openings at the actual reflected ray
      // intersection. A single cubemap cannot retain their near-field
      // parallax across the cabinet's two broad end bays.
      if(ray.x>.0001){
        float windowDistance=(44.65-point.x)/ray.x;
        vec3 hit=point+windowDistance*ray;
        float opening=max(1.-smoothstep(6.00,6.12,abs(hit.z-8.91)),
                          1.-smoothstep(6.00,6.12,abs(hit.z-40.306)));
        opening*=smoothstep(1.48,1.58,hit.y)*(1.-smoothstep(${eastWindowSpring-.12},${eastWindowSpring},hit.y));
        light=mix(light,vec3(4.1,3.9,3.4),opening);
      }
      if(ray.z>.0001){
        float windowDistance=(63.37-point.z)/ray.z;
        vec3 hit=point+windowDistance*ray;
        float opening=max(1.-smoothstep(5.85,6.0,abs(hit.x+1.0)),
                          1.-smoothstep(5.85,6.0,abs(hit.x-29.2)));
        opening*=smoothstep(1.48,1.58,hit.y)*(1.-smoothstep(17.20,17.32,hit.y));
        // Reject an opening when a side wall is reached first.
        opening*=step(windowDistance,t+.3);
        // The island interrupts the view to the opposite window from
        // the recessed book cupboards. Preserve its reflected casework.
        vec3 islandLo=vec3(6.323,3.5,16.335),islandHi=vec3(21.523,19.4,38.035);
        vec3 ta=(islandLo-point)/(ray+vec3(.00001));
        vec3 tb=(islandHi-point)/(ray+vec3(.00001));
        vec3 nearHit=min(ta,tb),farHit=max(ta,tb);
        float entry=max(nearHit.x,max(nearHit.y,nearHit.z));
        float leave=min(farHit.x,min(farHit.y,farHit.z));
        if(entry>.35 && entry<leave && entry<windowDistance)opening=0.;
        vec3 sashLight=vec3(19.2,18.6,16.88)*max(1.,windowReflection);
        light=mix(light,sashLight,opening*min(1.,windowReflection));
        // The panes spread reflected daylight beyond the sharp image of
        // the sash. Integrate a soft rectangular lobe over its opening.
        vec2 blur=vec2(.19,.13)*max(windowDistance,1.);
        vec2 extent=vec2(6.,7.92);
        float dx=min(abs(hit.x+1.),abs(hit.x-29.2));
        vec2 offset=vec2(dx,abs(hit.y-9.4));
        vec2 coverage=1./(1.+exp(clamp((offset-extent)/blur,-15.,15.)))
                     -1./(1.+exp(clamp((offset+extent)/blur,-15.,15.)));
        // Control the broad halo separately from the bright image of the sash.
        if(!(entry>.35 && entry<leave && entry<windowDistance))
          light+=17.*min(1.,windowReflection)*vec3(1.,.97,.9)*coverage.x*coverage.y*max(0.,ray.z);
      }
      vec2 border=min(paneUV,1.-paneUV);
      float rim=1.-smoothstep(.01,.15,min(border.x,border.y));
      float dust=.041+.032*rim+.009*sin(4.3*u+1.6*sin(2.6*h));
      vec3 toWindow=daylightPosition-worldPoint;
      float irradiance=min(7.,430./max(dot(toWindow,toWindow),1.))*abs(dot(n,normalize(toWindow)));
      vec3 otherWindow=endDaylight-worldPoint;
      vec3 outward=faceforward(n,v,n);
      irradiance+=min(4.,280./max(dot(otherWindow,otherWindow),1.))*max(0.,dot(outward,normalize(otherWindow)));
      float opacity=1.-(1.-reflectance)*exp(-(absorption+dust)/incidence);
      vec3 scatter=vec3(.50,.48,.43)*dust*irradiance*scatterGain;
      gl_FragColor=vec4((reflectance*light+scatter)/opacity,opacity);
      #include <tonemapping_fragment>
      #include <colorspace_fragment>
      }`
  });
  const longSideGlass=glass.clone();
  longSideGlass.uniforms.roomReflection.value=reflection.texture;
  longSideGlass.uniforms.scatterGain.value=.83;
  longSideGlass.uniforms.windowReflection.value=1.14;
  const nicheReflection=new THREE.WebGLCubeRenderTarget(256,{type:probeType,generateMipmaps:true,minFilter:THREE.LinearMipmapLinearFilter});
  const nicheGlass=glass.clone();
  nicheGlass.uniforms.roomReflection.value=nicheReflection.texture;
  // The recessed panes show much weaker sash reflections than the island
  // in both photographs where the two cabinets are visible side by side.
  nicheGlass.uniforms.windowReflection.value=.28;
  nicheGlass.uniforms.normalReflection.value=.027;
  nicheGlass.uniforms.scatterGain.value=.36;
  const otherNicheReflection=new THREE.WebGLCubeRenderTarget(128,{type:probeType,generateMipmaps:true,minFilter:THREE.LinearMipmapLinearFilter});
  const otherNicheGlass=nicheGlass.clone();
  otherNicheGlass.uniforms.roomReflection.value=otherNicheReflection.texture;
  // The second cupboard sits closer to the striped window and carries
  // stronger glare in the Saxon photograph.
  otherNicheGlass.uniforms.windowReflection.value=glass.uniforms.windowReflection.value;
  otherNicheGlass.uniforms.normalReflection.value=glass.uniforms.normalReflection.value;
  const endReflection=reflection.clone();
  const endGlass=glass.clone();
  endGlass.uniforms.roomReflection.value=endReflection.texture;
  // Broad end lights show a stronger window reflection than the long side.
  endGlass.uniforms.windowReflection.value=.88;
  const rightEndGlass=endGlass.clone();
  rightEndGlass.uniforms.roomReflection.value=endReflection.texture;
  // The paired end doors have different surface wear. The Saxon door
  // transmits more of the book detail through its darker panes.
  rightEndGlass.uniforms.scatterGain.value=.17;
  rightEndGlass.uniforms.absorption.value=.036;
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
  const upholsteryMat=new THREE.MeshStandardMaterial({color:0x47433d,roughness:.95});
  // The two dark upholstered chair backs have timber arms and a rolled crest.
  for(const [x,angle] of [[7.63,-.15],[10.27,.25]]){
    const chair=mount(rear,x,1.17,angle);
    chair.scale.set(1.07,1.18,1.03);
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
    const pad=new THREE.Mesh(new THREE.ExtrudeGeometry(back,{depth:.28,bevelEnabled:true,bevelThickness:.09,bevelSize:.09,bevelSegments:4}),upholsteryMat);
    chair.add(pad);
    for(const dx of [-.72,-.48,-.24,0,.24,.48,.72])box(chair,wood,dx,3.36,.285,.026,1.91,.026);
  }
  // Side rooms are outside the photograph. Carry the long cabinet's joinery
  // and the rear wall's marble and mosaic courses around the enclosure.
  // A low passage opens beside the arched niche. Keep the thickness of
  // its stone reveals visible from the chairs and down the aisle.
  for(const [left,right] of [[-28,7.32],[13.45,44.65]])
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
    folds.setXYZ(i,x+sag*(.19+.09*Math.sin(x*3.1)),y+sag*(.43*x+.095*x*x),
      .13*Math.sin(x*7.3+.70*sag)+.052*Math.sin(x*13.2-1.9*sag)+.34*sag*sag);
  }
  hanging.computeVertexNormals();
  const curtain=new THREE.Mesh(hanging,new THREE.MeshStandardMaterial({map:mineral,color:0x696258,roughness:.99,side:THREE.DoubleSide}));
  curtain.position.set(9.18,9.53,-.61);rear.add(curtain);
  box(rear,wood,9.18,12.03,-.61,3.26,.16,.22);
  box(passage,marble,1.65,6.74,-1.66,2.52,.65,.4);
  box(passage,marble,1.65,7.08,-1.56,2.66,.14,.64);
  box(passage,marble,.71,3.46,-1.66,.58,6.57,.4);
  const pale=new THREE.MeshStandardMaterial({map:mineral,color:0xd2bd9c,roughness:.83});
  const basalt=new THREE.MeshStandardMaterial({map:mineral,color:0x574c42,roughness:.82});
  // The two inner spring points in the Saxon plate back-project to
  // z=21.83 and 27.59 in the wall plane, with mean height 12.1.
  const windowDatum=24.18-32.5;
  const mihrabCenter=24.71-32.5, mihrabRadius=2.88, spring=12.10, hoodRise=3.60;
  // Native plan distances from the niche axis to each flanking bay are
  // 77.5 and 76.5 px. Anchor the left bay to its Saxon jamb and transfer
  // that measured ratio to the other side of the corrected niche axis.
  const leftBayCenter=windowDatum-15.27;
  // The far jamb is partly visible next to the niche in the Saxon view.
  const rightBayCenter=mihrabCenter+(mihrabCenter-leftBayCenter)*76.5/77.5+.72;
  const doorCenter=7.83, doorWidth=6.90, doorHeight=13.65;
  function eastSolidSpans(left,right,y){
    const gaps=[];
    for(const [cx,rx,base,ry,bottom] of [[mihrabCenter,mihrabRadius,spring,hoodRise,0],
        [leftBayCenter,5.65*1.065,eastWindowSpring,eastWindowRise,eastWindowSill],
        [rightBayCenter,5.65*1.065,eastWindowSpring,eastWindowRise,eastWindowSill]]){
      if(y<bottom || y>=base+ry)continue;
      const half=rx*(y<=base?1:Math.sqrt(1-((y-base)/ry)**2));
      gaps.push([cx-half-.03,cx+half+.03]);
    }
    const spans=[];let cursor=left;
    for(const [lo,hi] of gaps.sort((a,b)=>a[0]-b[0])){
      if(lo>cursor)spans.push([cursor,Math.min(lo,right)]);
      cursor=Math.max(cursor,hi);
    }
    if(cursor<right)spans.push([cursor,right]);
    return spans.filter(([lo,hi])=>hi>lo && hi>left && lo<right);
  }
  const southWindowCenters=[-1,29.2],southWindowDepth=8.7;
  const sashHalf=6,roomHalf=8;
  function southPierSpans(wallCenter,width){
    const [right,left]=southWindowCenters.map(center=>wallCenter-center);
    return [[-width/2,left-roomHalf],[left+roomHalf,right-roomHalf],[right+roomHalf,width/2]];
  }
  const shellWall=(x,z,angle,width,hasMihrab=false,hasDoor=false,hasWindows=false)=>{
    const g=new THREE.Group();g.position.set(x,0,z);g.rotation.y=angle;rear.add(g);
    const cutCenter=hasDoor?doorCenter:mihrabCenter, half=hasDoor?doorWidth/2:mihrabRadius;
    const cutHeight=hasWindows?17.35:hasDoor?doorHeight:16.4;
    const spans=hasWindows ? southPierSpans(x,width) : hasMihrab || hasDoor ?
      [[-width/2,cutCenter-half],[cutCenter+half,width/2]] :
      [[-width/2,width/2]];
    if(hasMihrab){
      // Continuous masonry with actual arched voids, including both window
      // bays. A backing rectangle would obstruct their concave intrados.
      const wall=new THREE.Shape();
      wall.moveTo(-width/2,0);wall.lineTo(width/2,0);
      wall.lineTo(width/2,29);wall.lineTo(-width/2,29);wall.closePath();
      for(const [cx,rx,base,ry,bottom] of [[mihrabCenter,mihrabRadius,spring,hoodRise,0],
          [leftBayCenter,5.65*1.065,eastWindowSpring,eastWindowRise,eastWindowSill],
          [rightBayCenter,5.65*1.065,eastWindowSpring,eastWindowRise,eastWindowSill]]){
        const hole=new THREE.Path();hole.moveTo(cx-rx,bottom);hole.lineTo(cx+rx,bottom);
        hole.lineTo(cx+rx,base);
        for(let i=1;i<=64;i++){const a=i*Math.PI/64;hole.lineTo(cx+rx*Math.cos(a),base+ry*Math.sin(a));}
        hole.closePath();wall.holes.push(hole);
      }
      const masonry=new THREE.Mesh(new THREE.ExtrudeGeometry(wall,{depth:.8,bevelEnabled:false}),pale);
      masonry.position.z=-.82;g.add(masonry);
    } else {
      for(const [lo,hi] of spans)box(g,pale,(lo+hi)/2,14.5,-.42,hi-lo,29,.8);
    }
    if(hasWindows){
      for(const windowX of southWindowCenters){
        const center=x-windowX;
        // Keep the registered sash width at the back. The masonry splays
        // into the room to admit light and match the window sightline.
        const sillOutline=new THREE.Shape([
          new THREE.Vector2(-roomHalf,0),new THREE.Vector2(roomHalf,0),
          new THREE.Vector2(sashHalf,southWindowDepth),new THREE.Vector2(-sashHalf,southWindowDepth)
        ]);
        for(const [base,height,material] of [[0,1.46,marble],[17.35,11.65,pale]]){
          const stone=new THREE.Mesh(new THREE.ExtrudeGeometry(sillOutline,{depth:height,bevelEnabled:false}),material);
          stone.rotation.x=-Math.PI/2;stone.position.set(center,base,-.02);g.add(stone);
        }
        const length=Math.hypot(southWindowDepth,roomHalf-sashHalf);
        for(const side of [-1,1]){
          const jamb=box(g,marble,center+side*(roomHalf+sashHalf)/2,9.405,-southWindowDepth/2,.25,15.89,length);
          jamb.rotation.y=side*Math.atan2(roomHalf-sashHalf,southWindowDepth);
        }
      }
    }
    if(hasDoor)box(g,pale,cutCenter,(29+cutHeight)/2,-.42,2*half,29-cutHeight,.8);
    for(const [y,h,mat] of [[.4,.8,basalt],[2.7,.18,marble],[8.8,.27,basalt],[9.2,.37,marble],[17,.31,basalt],[23.7,.26,marble],[26.3,.25,wood]]) {
      for(const [lo,hi] of hasMihrab?eastSolidSpans(-width/2,width/2,y-h/2):y<cutHeight?spans:[[-width/2,width/2]])
        box(g,mat,(lo+hi)/2,y,.02,hi-lo,h,.17);
    }
    for(const y of [22.5,22.74,25.88,26.17])
      for(const [lo,hi] of hasMihrab?eastSolidSpans(-width/2,width/2,y-.065):[[-width/2,width/2]])
        box(g,y<23?basalt:marble,(lo+hi)/2,y,.09,hi-lo,.13,.28);
    return g;
  };
  // The second photograph places the camera beyond the former rear limit.
  // Its wall-floor junction also constrains the width of the window aisle.
  const west=shellWall(-15.56,32.5,Math.PI/2,69,false,true);
  const east=shellWall(44.65,32.5,-Math.PI/2,69,true);
  const south=shellWall(14.545,55.35,Math.PI,60.21,false,false,true);
  // The upper-right sight line clears the far wall above 33 leaf heights.
  const ceilingHeight=34.8;
  const highPlaster=new THREE.MeshStandardMaterial({color:0xe8e1d2,roughness:.94});
  for(const [wall,width,z,center] of [[rear,72.65,-.90,8.325],[west,69,-.05,0],[east,69,-.05,0],[south,60.21,-.05,0]]){
    box(wall,highPlaster,center,(ceilingHeight+28.37)/2,z-.25,width,ceilingHeight-28.37,.5);
  }
  const ceilingPlaster=new THREE.MeshStandardMaterial({map:mineral,color:0xdad4c8,emissive:0xa69e92,roughness:.97,side:THREE.DoubleSide});
  // Figure 15B documents two octagonal stages above the chamber.
  // The plan fixes their centre and footprint. Vertical proportions are
  // estimates from that interior view, pending a measured section.
  const domeX=14,domeZ=24.4,domeRadius=24.4;
  const soffit=new THREE.Shape();
  soffit.moveTo(-15.56,.95);soffit.lineTo(44.65,.95);
  soffit.lineTo(44.65,-55.35);soffit.lineTo(-15.56,-55.35);soffit.closePath();
  const aperture=new THREE.Path();
  for(let i=0;i<8;i++){
    const a=Math.PI/8+i*Math.PI/4;
    aperture[i?'lineTo':'moveTo'](domeX+domeRadius*Math.cos(a),-domeZ-domeRadius*Math.sin(a));
  }
  aperture.closePath();soffit.holes.push(aperture);
  const ceilingReturn=new THREE.Mesh(new THREE.ShapeGeometry(soffit),ceilingPlaster);
  ceilingReturn.rotation.x=-Math.PI/2;ceilingReturn.position.y=ceilingHeight;
  rear.add(ceilingReturn);
  const domePlaster=new THREE.MeshStandardMaterial({map:mineral,color:0xe5e1d7,roughness:.95,side:THREE.DoubleSide});
  const domeGlass=new THREE.MeshBasicMaterial({vertexColors:true,side:THREE.DoubleSide});
  function drum(radius,base,height,hasBlindFaces){
    const span=2*radius*Math.sin(Math.PI/8),apothem=radius*Math.cos(Math.PI/8);
    const openingWidth=span*.26,openingBottom=height*.22,openingHeight=height*.56;
    for(let i=0;i<8;i++){
      const a=i*Math.PI/4;
      const face=mount(rear,domeX+apothem*Math.sin(a),domeZ+apothem*Math.cos(a),a);
      const field=new THREE.Shape();
      field.moveTo(-span/2,base);field.lineTo(span/2,base);
      field.lineTo(span/2,base+height);field.lineTo(-span/2,base+height);field.closePath();
      if(!hasBlindFaces || i%2===0){
        for(const x of [-span*.20,span*.20]){
          const bottom=base+openingBottom,top=bottom+openingHeight;
          const hole=new THREE.Path();
          hole.moveTo(x-openingWidth/2,bottom);hole.lineTo(x+openingWidth/2,bottom);
          hole.lineTo(x+openingWidth/2,top-openingWidth/2);
          hole.absarc(x,top-openingWidth/2,openingWidth/2,0,Math.PI,false);
          hole.closePath();field.holes.push(hole);
          const pane=new THREE.ShapeGeometry(new THREE.Shape(hole.getPoints(28)));
          const colors=[],position=pane.attributes.position;
          const tones=[0xb9d5d8,0xc9b4a0,0xb6c3a0,0xcdbbcb];
          for(let k=0;k<position.count;k++){
            const ix=Math.floor(position.getX(k)*2.5),iy=Math.floor(position.getY(k)*2.8);
            const c=new THREE.Color(tones[((ix+iy*3)%4+4)%4]);colors.push(c.r,c.g,c.b);
          }
          pane.setAttribute('color',new THREE.Float32BufferAttribute(colors,3));
          const light=new THREE.Mesh(pane,domeGlass);light.position.z=.06;face.add(light);
          for(const dx of [-openingWidth*.25,0,openingWidth*.25])
            box(face,dark,x+dx,bottom+openingHeight*.40,.035,.036,openingHeight*.80,.038);
          for(let y=bottom+.5;y<top-openingWidth/2;y+=.57)
            box(face,dark,x,y,.035,openingWidth,.033,.038);
        }
      }else{
        // The diagonal faces carry blind arches in Figure 15B.
        const arch=new THREE.Shape(),rx=span*.39,ry=height*.58;
        const spring=base+height*.19;
        for(let k=0;k<=40;k++){
          const a=k*Math.PI/40;
          arch[k?'lineTo':'moveTo'](rx*Math.cos(a),spring+ry*Math.sin(a));
        }
        for(let k=40;k>=0;k--){
          const a=k*Math.PI/40;
          arch.lineTo((rx-.19)*Math.cos(a),spring+(ry-.19)*Math.sin(a));
        }
        arch.closePath();
        const rim=new THREE.Mesh(new THREE.ExtrudeGeometry(arch,{depth:.14,bevelEnabled:false}),domePlaster);
        rim.position.z=-.16;face.add(rim);
      }
      const wall=new THREE.Mesh(new THREE.ShapeGeometry(field),domePlaster);face.add(wall);
      for(const y of [base+.16,base+height-.16])
        box(face,domePlaster,0,y,-.13,span,.25,.32);
    }
  }
  drum(domeRadius,ceilingHeight,16,true);
  // A plaster shoulder reduces the upper stage without an open seam.
  const shoulder=new THREE.Mesh(new THREE.CylinderGeometry(20.2,domeRadius,2.6,8,1,true),domePlaster);
  shoulder.position.set(domeX,ceilingHeight+17.3,domeZ);
  shoulder.rotation.y=Math.PI/8;rear.add(shoulder);
  drum(20.2,ceilingHeight+18.6,11.8,false);
  const crown=new THREE.Shape();crown.absarc(0,0,20.2,0,Math.PI*2,false);
  const crownOpening=new THREE.Path();
  for(let i=0;i<8;i++){
    const a=Math.PI/8+i*Math.PI/4;
    crownOpening[i?'lineTo':'moveTo'](20.2*Math.cos(a),20.2*Math.sin(a));
  }
  crownOpening.closePath();crown.holes.push(crownOpening);
  const cornice=new THREE.Mesh(new THREE.ShapeGeometry(crown),domePlaster);
  cornice.rotation.x=-Math.PI/2;cornice.position.set(domeX,ceilingHeight+30.4,domeZ);rear.add(cornice);
  const cap=new THREE.Mesh(new THREE.SphereGeometry(20.2,48,24,0,Math.PI*2,0,Math.PI/2),domePlaster);
  cap.scale.y=.72;cap.position.set(domeX,ceilingHeight+30.4,domeZ);rear.add(cap);
  // Aggregate the daylight admitted by the upper windows. Its height
  // keeps most of that illumination inside the drum and dome.
  const roofDaylight=new THREE.PointLight(0xf0eee6,2600,70,2);
  roofDaylight.position.set(domeX,ceilingHeight+25,domeZ);rear.add(roofDaylight);
  const matting=texture('floor-weave');
  matting.wrapS=matting.wrapT=THREE.RepeatWrapping;matting.repeat.set(15*81.65/65,14*75/60);
  const floorMat=new THREE.MeshStandardMaterial({map:matting,color:0xb1a8a0,roughness:1});
  box(rear,floorMat,8.325,-.087,32.5,81.65,.17,75).receiveShadow=true;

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
  deskRug.rotation.y=rear.rotation.y-Math.PI/2;
  // The aisle in the second photograph has a woven diamond lattice,
  // bounded by narrow stripes. Its position is measured on the floor.
  const aisleRugMaterial=new THREE.MeshStandardMaterial({color:0x786b58,roughness:1});
  agedSurface(aisleRugMaterial,.55,6);
  const aisleRugLeft=25.65, aisleRugRight=36.15;
  const aisleRugWidth=aisleRugRight-aisleRugLeft;
  const rugFinish=aisleRugMaterial.onBeforeCompile;
  aisleRugMaterial.onBeforeCompile=(shader,engine)=>{
    rugFinish(shader,engine);
    shader.vertexShader='varying vec2 weaveUV;\n'+shader.vertexShader.replace(
      '#include <uv_vertex>','#include <uv_vertex>\nweaveUV=uv;');
    shader.fragmentShader='varying vec2 weaveUV;\n'+shader.fragmentShader.replace(
      '#include <color_fragment>',`
      #include <color_fragment>
      // Survey coordinates on the floor. The Saxon view shows two narrow
      // lengths with a transverse join before the large lozenge register.
      vec2 floorPoint=vec2(${aisleRugLeft}+${aisleRugWidth.toFixed(2)}*weaveUV.x,47.-43.*weaveUV.y);
      float seam=30.65+.68*(1.-smoothstep(8.,21.,floorPoint.y))+.055*sin(floorPoint.y*.60);
      bool rightLength=floorPoint.x>seam;
      float lo=rightLength?seam:${aisleRugLeft}, hi=rightLength?${aisleRugRight}:seam;
      float crosswise=(floorPoint.x-lo)/(hi-lo);
      float edge=min(floorPoint.x-lo,hi-floorPoint.x);
      float join=23.66-.11*(floorPoint.x-30.44)+.075*sin(floorPoint.x*1.7);
      vec2 block=floor(vec2(crosswise*14.,(floorPoint.y-join)*2.95));
      float checker=mod(block.x+block.y,2.);
      float dx=abs((block.x+.5)/14.-.5)*2.;
      float dy=abs(fract((block.y+.5)/19.)-.5)*2.;
      float outline=1.-smoothstep(.09,.21,abs(dx+dy-.92));
      float broad=.14*checker+outline*mix(.25,.72,checker);
      float channel=fract((join-floorPoint.y)*.53);
      float stripe=1.-smoothstep(.030,.075,min(channel,1.-channel));
      float fleck=step(.42,fract((block.x+floor(block.y/3.))*.37))*checker;
      float narrow=.18+.57*stripe+.28*fleck*smoothstep(.2,.35,channel);
      float pattern=mix(narrow,broad,smoothstep(-.12,.12,floorPoint.y-join));
      float selvedge=.62*(1.-smoothstep(.035,.12,abs(edge-.13)));
      float crossing=1.-smoothstep(.06,.19,abs(floorPoint.y-join));
      float ornament=max(selvedge,max(pattern,crossing*.85));
      vec3 darkFiber=rightLength?vec3(.24,.19,.15):vec3(.20,.16,.13);
      vec3 fiber=mix(darkFiber,vec3(.84,.76,.63),ornament);
      float thread=1.+.04*sin(floorPoint.x*220.)*sin(floorPoint.y*180.);
      float wear=.95+.05*sin(floorPoint.x*1.2+sin(floorPoint.y*.8));
      diffuseColor.rgb=fiber*thread*wear;
      `);
  };
  aisleRugMaterial.customProgramCacheKey=()=> 'aisle-two-lengths-v7';
  const aisleRug=new THREE.Mesh(new THREE.PlaneGeometry(aisleRugWidth,43),aisleRugMaterial);
  aisleRug.rotation.x=-Math.PI/2;
  aisleRug.position.set((aisleRugLeft+aisleRugRight)/2,.038,25.5);
  aisleRug.receiveShadow=true;rear.add(aisleRug);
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
  const footMat=polished.clone();footMat.color.multiplyScalar(.65);
  footMat.roughness=.69;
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
  // The volumes up close: leather grain, rubbed corners and edges, and page blocks drawn as leaves, shaded where
  // they meet the boards (materials.js). The boxes are unit boxes scaled per volume, so the edges are found in
  // their own coordinates.
  leatherFinish(leather,{half:.5,scale:190,wear:.5,bump:.45});
  edgeFinish(pageEdge,{half:.5,axis:1,lines:1400,ao:.34});
  // Fraction of sky and clerestory light visible at floor level, baked
  // from the footprints and heights of the cabinets, desk, chairs and divan.
  const floorLight=loader.load('zahiriyya/floor-light.png');
  floorLight.flipY=false;
  rear.updateWorldMatrix(true,false);
  const floorFrame=rear.matrixWorld.clone().invert();
  for(const surface of [floorMat,runner,carpet,aisleRugMaterial]){
    const finish=surface.onBeforeCompile.bind(surface);
    const finishKey=surface.customProgramCacheKey();
    surface.onBeforeCompile=(shader,engine)=>{
      finish(shader,engine);
      shader.uniforms.floorLight={value:floorLight};
      shader.uniforms.floorFrame={value:floorFrame};
      shader.vertexShader='uniform mat4 floorFrame;varying vec2 floorUV;\n'+shader.vertexShader.replace('#include <project_vertex>',`
        vec3 ground=(floorFrame*modelMatrix*vec4(transformed,1.)).xyz;
        floorUV=(ground.xz+vec2(32.5,5.))/vec2(81.65,75.);
        #include <project_vertex>`);
      shader.fragmentShader='uniform sampler2D floorLight;varying vec2 floorUV;\n'+shader.fragmentShader.replace('#include <aomap_fragment>',`
        #include <aomap_fragment>
        vec2 visibleLight=texture2D(floorLight,floorUV).rg;
        reflectedLight.indirectDiffuse*=mix(.25,1.,visibleLight.r);
        reflectedLight.directDiffuse*=mix(.40,1.,visibleLight.g);
      `);
    };
    surface.customProgramCacheKey=()=>finishKey+'-floor-irradiance';
  }
  const batches=new Map(), pose=new THREE.Object3D(), transform=new THREE.Matrix4();
  let currentCase=null;
  // Volumes in the glazed cases that the reading room's shelf can lend out: each records its pose and the
  // instanced parts it is made of, so the shelf can hide the baked volume and show a book it can move.
  const shelfSlots=[];let collecting=null;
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
    collecting?.push([zone,mat,materials.get(mat).length-1]);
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
  // The complete end in Figure 21B spans two glazed bays.
  const islandDepth=15.20;
  const glazedCases=new Set();
  function caseFace(g,left,width,bays,depth,measured=false,island=false,observedContents=null){
    currentCase=g;glazedCases.add(g);
    const flapParts=[];flapBatches.push(flapParts);
    const bay=width/bays;
    const rail=(x,y,z,w,h,d,tone=0xb89e88)=>part(g,polished,tone,x,y,z,w,h,d);
    const mid=left+width/2;
    rail(mid,11.66,-depth,island?width-2*Math.min(depth,1.80):width,15.55,.17,0x705943);
    rail(mid,1.85,-depth+.08,width,3.4,.23,0x928e86);
    for(const [y,h,over] of [[.15,.28,.1],[3.45,.14,.22],[3.65,.24,.34],[3.87,.16,.20],[4.05,.19,.12],[10.62,.28,.14],[10.83,.085,.19],[17.08,.16,.10],[18.93,.12,.12],[19.10,.18,.21],[19.30,.13,.32]])
      if(!island || (y>4.1 && (y<10 || y>11)))rail(mid,y,-depth/2+.04,width+over,h,depth+over);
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
        const collars=island
          ? [[.055,.11,1.35],[.17,.11,1.24],[.28,.09,1.14],[3.22,.13,1.13],[3.35,.11,1.25],[3.44,.07,1.33]]
          : [[.14,.17,1.13],[.27,.09,1.04],[3.31,.20,1.06],[3.43,.08,1.13]];
        for(const [y,h,w] of collars)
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
      // The outer pair in the Saxon plate has a narrower inner light.
      // Its central stile falls between the piles registered to this door.
      if(observedContents)return i===0?[left+.67,left+3.18]:[left+3.74,left+6.87];
      if(endDoor && island)return i===0?[left+1.24,left+3.80]:[left+4.37,left+width-.45];
      const idx=Math.floor((i+.5)*lights.length/(2*bays));
      return lights[idx].map(v=>left+(i+(v-datum)*lights.length/refWidth-idx)*w);
    });
    for(let i=0;i<2*bays;i++){
      const x=left+(i+.5)*w;
      const [clearLeft,clearRight]=clearances[i];
      const clearWidth=clearRight-clearLeft,center=(clearRight+clearLeft)/2;
      const outerLeft=i===0?left:(clearances[i-1][1]+clearLeft)/2+.009;
      const outerRight=i===2*bays-1?left+width:(clearRight+clearances[i+1][0])/2-.009;
      for(const [lo,hi,split] of [[4.12,10.45,7.28],[10.83,17.02,endDoor?13.87:13.73]]){
        for(const [a,b,lip] of [[outerLeft,clearLeft,clearLeft],[clearRight,outerRight,clearRight]]){
          if(b>a)rail((a+b)/2,(lo+hi)/2,-.012,b-a,hi-lo,.19);
          rail(lip,(lo+hi)/2,.055,.063,hi-lo-.07,.066,0xc6b7a4);
        }
        for(const y of [lo+.10,split,hi-.10]){
          rail(center,y,.006,clearWidth+.08,.16,.20);
          rail(center,y-.083,.066,clearWidth+.04,.037,.045,0xcdb396);
          if(y===split)rail(center,y+.079,.068,clearWidth+.04,.034,.092,0xf3e9d4);
        }
        for(const [bottom,top] of [[lo+.18,split-.11],[split+.11,hi-.18]]){
          const glazing=island?(endDoor?(observedContents?rightEndGlass:endGlass):longSideGlass):glass;
          const pane=box(g,glazing,center,(bottom+top)/2,-.085,clearWidth+.05,top-bottom,.018);
          panes.push(pane);
        }
        for(const hinge of [lo+.52,hi-.52])part(g,brass,0xb49a77,x-w/2+.13,hinge,.114,.076,.23,.04);
        part(g,brass,0xbba07a,x+w/2-.26,split-.30,.134,.077,.14,.055);
      }
      rail(x,18.01,-.12,w-.18,1.64,.23);
      rail(x,18.01,.012,w-.54,1.17,.12,0x997d62);
      // The Weber end elevation shows one ticket per pair of lights.
      // Both have a recessed upper panel, including the unlabeled light.
      if(!endDoor || !island || i%2===0){
        part(g,leather,0x7e786b,x,18.01,.087,w*.43,.68,.024);
        part(g,pageEdge,0xf8f2e2,x,18.01,.107,w*.39,.62,.016);
      }
    }
    {
      const narrow=bays===1;
      const contents=observedContents || volumes[narrow?'end':'front'];
      const refWidth=narrow?7.30:21.7;
      const refLeft=narrow?0:-21.7;
      const ratio=narrow && island?1:width/refWidth;
      for(const level of contents.levels)
        rail(mid,level-.055,-depth/2-.20,width-.45,.11,depth-.53,0xa89375);
      for(const [index,record] of contents.books.entries()){
        const [refX,base,refW,h,tilt,recordedValue,binding]=record;
        const cx=left+(refX-refLeft)*ratio;
        const w=refW*ratio;
        const value=measured || observedContents?recordedValue:75+((Math.round(refX*29+base*7)+4000)%90);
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
        collecting=[];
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
        let wrapper=null,twist=0;
        if(random()<.76 && binding!=='spine' && !observedContents){
          const shade=.20+random()*.19,width=.18+.20*random(),offset=(random()-.5)*.34;
          twist=(random()-.5)*.19;
          wrapper=[offset,width,.49+.30*random(),0,shade];
        }
        const observed=measured?contents.wrappers?.[index]:undefined;
        if(observed!==undefined){wrapper=observed;twist=0;}
        if(wrapper?.length){
          const [offset,width,drop,tip,shade]=wrapper;
          pose.position.set(offset*w,h*.48,depthOfBook/2+.015);
          pose.rotation.set(0,0,twist);pose.scale.set(w*width,h*drop,.013);
          pose.updateMatrix();pose.matrix.elements[4]-=tip*w;
          volume.updateWorldMatrix(true,false);
          flapParts.push([new THREE.Matrix4().multiplyMatrices(volume.matrixWorld,pose.matrix),paper.clone().multiplyScalar(shade)]);
        }
        volume.updateWorldMatrix(true,false);
        shelfSlots.push({matrix:volume.matrixWorld.clone(),w,h,d:depthOfBook,spineSide,cover,paper:paper.clone(),
          wrapped:!!wrapper?.length,parts:collecting});
        collecting=null;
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
  islandMoulding([[.015,1.04,.40],[.105,1.04,.48],[.144,1.085,.67],
    [.187,1.085,.85],[.220,1.025,.56],[.263,1.02,.74],[.335,.96,.92]]);
  islandMoulding([[3.34,.50,.57],[3.40,.52,.59],[3.43,.66,.73],[3.50,.70,.82],
    [3.54,.80,1.05],[3.60,.83,1.04],[3.64,.78,.80],[3.68,.75,1.0],
    [3.78,.68,1.12],[3.88,.64,1.06],[3.94,.68,1.10],[4.00,.68,1.0],
    [4.04,.56,.89],[4.10,.55,1.08],[4.14,.46,1.02]]);
  islandMoulding([[10.43,.066,.53],[10.51,.066,.64],[10.54,.16,1.04],
    [10.565,.215,1.46],[10.59,.20,1.68],[10.64,.11,1.16],[10.69,.08,.73],
    [10.88,.08,.72],[10.91,.11,1.04],[10.94,.14,1.43],[10.965,.08,1.2],[10.98,.045,.80]]);
  // The glass doors close against a common solid post. Its curved return
  // connects the two stiles that meet above each moulded corner.
  const cornerSection=new THREE.Shape();
  cornerSection.moveTo(-.85,-1.12);cornerSection.lineTo(.17,-1.12);
  cornerSection.lineTo(.17,.10);cornerSection.quadraticCurveTo(.17,.17,.10,.17);
  cornerSection.lineTo(-.85,.17);cornerSection.closePath();
  const postGeo=new THREE.ExtrudeGeometry(cornerSection,{depth:1,bevelEnabled:false,curveSegments:14});
  postGeo.rotateX(-Math.PI/2);
  const postPosition=postGeo.attributes.position,postUV=postGeo.attributes.uv;
  for(let i=0;i<postPosition.count;i++)
    postUV.setXY(i,postPosition.getY(i),.50+.27*(postPosition.getX(i)+postPosition.getZ(i)));

  const cornerTimber=polished.clone();
  cornerTimber.color.multiplyScalar(.588);agedSurface(cornerTimber,1.12,1.49);
  for(const [x,z,sx,sz] of [[0,0,1,1],[-21.7,0,-1,1],[0,-islandDepth,1,-1],[-21.7,-islandDepth,-1,-1]]){
    const pillar=mount(cabinet,x,z);
    pillar.scale.set(sx,1,-sz);
    const post=new THREE.Mesh(postGeo,cornerTimber);
    post.position.y=4.11;post.scale.y=15.16;pillar.add(post);
    for(const [y,h,scale] of [[4.12,.10,1.10],[4.22,.074,1.04],[10.51,.065,1.08],[10.585,.09,1.14],[10.69,.042,1.065],[19.05,.16,1.06]]){
      const collar=new THREE.Mesh(postGeo,cornerTimber);
      collar.position.y=y;collar.scale.set(scale,h,scale);pillar.add(collar);
    }
    for(const [a,b] of [[-.79,-.177],[-.63,-.177],[-.13,-.177],[-.048,-.177],[.177,.08],[.177,.89],[.177,1.04]]){
      const bead=new THREE.Mesh(new THREE.CylinderGeometry(.029,.029,15.0,8),cornerTimber);
      bead.position.set(a,11.77,b);pillar.add(bead);
    }
  }
  function caseEnd(group,measured){
    const bay=islandDepth/2;
    for(let i=0;i<2;i++)caseFace(mount(group,i*bay,0),0,bay,1,2.1,measured && i===0,true,
      measured && i===1?saxonVolumes:null);
    part(group,polished,0xb89e88,bay,11.59,.038,.38,15.0,.23);
  }
  caseFace(cabinet,-21.7,21.7,3,2.93,true,true);
  caseEnd(mount(cabinet,0,0,Math.PI/2),true);
  caseFace(mount(cabinet,0,-islandDepth,Math.PI),0,21.7,3,2.93,false,true);
  caseEnd(mount(cabinet,-21.7,-islandDepth,-Math.PI/2),false);
  // The upper cornice continues behind the crest rails on every face.
  islandMoulding([[19.17,.19,.78],[19.21,.24,.91],[19.26,.30,1.04],
    [19.31,.30,1.05],[19.35,.32,.93],[19.39,.26,.86],[19.43,.21,.93]]);
  carveIslandCrest(cabinet,21.7,islandDepth,grain,glass,panes);
  // Leave room for the projecting cornices at the masonry corners.
  for(const x of [-13.6,20.8])caseFace(mount(west,x,2.35),-8.5,17,3,2.18);
  // Figure 21B looks through the western window past this unrecorded
  // cabinet. The case projects past the wall plane, so leave clearance
  // for oblique sightlines from the window as well as for the reveal.
  caseFace(mount(south,-1.255,1.98),-4.60,9.20,2,1.83);
  caseFace(mount(rear,-11,2.35),-4.1,8.2,1,2.18);
  // Between the second striped bay and the window is a narrow glazed
  // cabinet. Its end and a sliver of its long side are visible in the Saxon view.
  const glazedReturn=mount(rear,34.58,6.04);
  // Fit the cabinet and its projecting trim between the two wall returns.
  const endWidth=3.40,returnDepth=3.39,baseHeight=3.58;
  const returnWood=polished.clone();
  returnWood.roughness=.75;
  returnWood.emissive.setHex(0x625b50);
  const joinery=(x,y,z,w,h,d,tone=0xb29a82)=>
    part(glazedReturn,returnWood,tone,x,y,z,w,h,d);
  currentCase=glazedReturn;glazedCases.add(glazedReturn);
  joinery(0,baseHeight/2,-returnDepth/2,endWidth,baseHeight,returnDepth);
  // The panels below the glass sit inside a continuous frame with
  // lighter, worn edges at the bottom and around the door leaves.
  const plinthPanel=returnWood.clone();
  plinthPanel.emissive.setHex(0x746c61);
  for(const sign of [-1,1]){
    part(glazedReturn,plinthPanel,0xb1a79a,sign*.76,baseHeight/2,.032,1.22,2.91,.05);
    for(const y of [.30,baseHeight-.30])
      joinery(sign*.76,y,.088,1.34,.10,.12,0xc8bdab);
    for(const x of [sign*.76-.649,sign*.76+.649])
      joinery(x,baseHeight/2,.085,.077,3.01,.115,0xbcb09f);
    for(const z of [-.12,-returnDepth+.12])
      joinery(sign*(endWidth/2-.10),9.78,z,.20,12.4,.22);
  }
  joinery(0,baseHeight/2,.071,.14,3.28,.11,0xa79887);
  joinery(0,9.77,-returnDepth+.06,endWidth,12.38,.12,0x6d5c50);
  joinery(endWidth/2-.06,9.77,-returnDepth/2,.12,12.38,returnDepth);
  for(const [y,h,lip] of [[.12,.24,.04],[3.60,.19,.12],[15.92,.20,.12],[16.12,.17,.20]])
    joinery(0,y,-returnDepth/2,endWidth+lip,h,returnDepth+lip);
  const returnShelves=[
    [3.75,[[.40,.26,.53,.37],[.29,.43,.51,.33,.34]]],
    [6.76,[[.46,.31,.26],[.34,.42,.29,.38,.30,.39]]],
    [9.73,[[.33,.38,.38,.41],[.47,.32,.36,.49,.34]]],
    [12.81,[[.42,.28,.47,.40],[.27,.34,.51,.31,.36,.33]]]
  ];
  for(const [y,piles] of returnShelves){
    joinery(0,y,-returnDepth/2,endWidth-.16,.11,returnDepth-.16);
    for(const [pile,thicknesses] of piles.entries()){
      let base=y+.06;
      for(const [volume,height] of thicknesses.entries()){
        const phase=pile*3.1+volume*1.78+y;
        const w=1.24+.17*Math.sin(phase),x=(pile-.5)*1.45+.09*Math.sin(2*phase);
        const z=-1.04-.12*Math.cos(phase),tilt=.027*Math.sin(phase);
        part(glazedReturn,pageEdge,volume%3===0?0x887c6a:0xa49884,x,base+height/2,z,w,height-.055,1.4,tilt);
        part(glazedReturn,leather,0x62564b,x,base+height-.022,z,w+.045,.044,1.44,tilt);
        base+=height;
      }
    }
  }
  const latch=new THREE.Mesh(new THREE.TorusGeometry(.23,.028,8,20),brass);
  latch.position.set(-endWidth/2-.18,8.96,-.64);
  latch.rotation.y=-Math.PI/2;glazedReturn.add(latch);
  for(const y of [3.77,6.77,9.75,12.82,15.79]){
    joinery(0,y,.02,endWidth,.14,.16,0xc5b8a5);
    joinery(-endWidth/2,y,-returnDepth/2,.16,.14,returnDepth,0xb7aa99);
  }
  // The end door and the long return both have framed lights. The rail
  // visible in the Saxon plate belongs to the door, ahead of the shelves.
  const returnGlass=glass.clone();
  returnGlass.uniforms.roomReflection.value=reflection.texture;
  returnGlass.uniforms.scatterGain.value=.98;
  for(const [lo,hi] of [[3.85,6.69],[6.84,9.68],[9.82,12.74],[12.89,15.71]]){
    const mid=(lo+hi)/2,height=hi-lo;
    const frontPane=box(glazedReturn,returnGlass,0,mid,.075,endWidth-.43,height,.018);
    const sidePane=box(glazedReturn,returnGlass,-endWidth/2-.04,mid,-returnDepth/2,returnDepth-.58,height,.018);
    sidePane.rotation.y=-Math.PI/2;
    panes.push(frontPane,sidePane);
  }
  for(const z of [-.27,-returnDepth+.27]){
    joinery(-endWidth/2-.055,9.79,z,.16,12.22,.19,0xb5a394);
    joinery(-endWidth/2-.135,9.79,z,.035,12.03,.062,0xd0beb0);
  }
  for(const x of [-1.49,1.49]){
    joinery(x,9.79,.13,.13,12.16,.14,0xb6a797);
    joinery(x,9.79,.208,.048,12.00,.025,0xd2c1ad);
  }
  joinery(-endWidth/2-.105,1.91,-returnDepth/2,.13,3.30,returnDepth-.33,0x897d6c);
  for(const z of [-.29,-returnDepth+.29])
    joinery(-endWidth/2-.19,1.93,z,.11,3.24,.19,0xb5a394);
  joinery(0,16.66,-returnDepth/2,endWidth+.22,1.02,returnDepth+.18,0xa29483);
  for(const [y,h,over] of [[16.22,.16,.25],[16.43,.085,.29],[17.12,.13,.30],[17.31,.17,.38],[17.48,.10,.32]])
    joinery(0,y,-returnDepth/2,endWidth+over,h,returnDepth+over,0xb8a997);
  for(let i=0;i<11;i++)
    joinery((i-5)*.29,16.81,.135,.11,.29,.10,0xc1af9a);
  for(let z=-.30;z>-returnDepth+.20;z-=.285)
    joinery(-endWidth/2-.13,16.81,z,.10,.29,.11,0xc1af9a);
  currentCase=null;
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
  const archAssembly=mount(rear,0,0);
  const nStones=outerJoints.length-1;
  for(let j=0;j<nStones;j++){
    const voussoir=ringSegment(innerCurve,outerCurve,(j+.008)/nStones,(j+.992)/nStones,5);
    relief(archAssembly,voussoir,j%2?archDark:archLight,-.58,.87);
  }
  const enlarge=(sx,sy)=>archCurve(outerJoints.map(([x,y])=>[.34+(x-.34)*sx,16.85+(y-16.85)*sy]));
  const outerBead=enlarge(1.014,1.025),outerBand=enlarge(1.12,1.25);
  const archRim=new THREE.MeshStandardMaterial({map:mineral,color:0xc0b5a6,roughness:.76});
  agedSurface(archRim,1.18,3.0);
  relief(archAssembly,ringSegment(outerCurve,outerBead,0,1,98),archLight,-.60,.93);
  relief(archAssembly,ringSegment(outerBead,outerBand,0,1,98),archRim,-.66,.92);
  // The inner stones turn back into a shadowed reveal before the inlaid
  // field. A curved return catches a different band of light on each joint.
  const recessVertices=[],recessFaces=[];
  for(let j=0;j<=112;j++){
    const outer=innerCurve.getPoint(j/112);
    for(let k=0;k<=8;k++){
      const t=k/8;
      const radial=.052*t+.026*t*t;
      recessVertices.push(.34+(outer.x-.34)*(1-radial),
        16.85+(outer.y-16.85)*(1-radial), .276-.906*t+.15*Math.sin(t*Math.PI));
      if(j && k){
        const a=9*j+k;
        recessFaces.push(a-10,a-9,a, a-10,a,a-1);
      }
    }
  }
  const recessGeo=new THREE.BufferGeometry();
  recessGeo.setAttribute('position',new THREE.Float32BufferAttribute(recessVertices,3));
  recessGeo.setIndex(recessFaces);recessGeo.computeVertexNormals();
  const recessMat=new THREE.MeshStandardMaterial({color:0x504c43,roughness:.89,side:THREE.DoubleSide});
  agedSurface(recessMat,1.27,3.2);
  archAssembly.add(new THREE.Mesh(recessGeo,recessMat));
  const nicheField=new THREE.Shape(innerCurve.getPoints(110));
  nicheField.closePath();
  const fieldStone=new THREE.MeshStandardMaterial({color:0x424236,roughness:.81});
  agedSurface(fieldStone,1.5,4.1);
  relief(archAssembly,nicheField,fieldStone,-.77,.13);
  // The photograph clips the left side of the recess. Continue the
  // marble-faced jamb into the wall behind it; the projection is inferred.
  for(const sign of [-1,1]){
    const x=sign*5.63,back=-1.04,front=sign<0?.55:.40;
    for(let i=0;i<9;i++)
      box(archAssembly,marble,x,(i+.5)*16.57/9,(back+front)/2,1.28,16.57/9-.018,front-back);
    for(const [y,h,w,lip] of [[.16,.32,1.47,.17],[.39,.14,1.39,.10],[16.58,.14,1.39,.09]]){
      const edge=front+lip;
      box(archAssembly,marble,x,y,(back+edge)/2,w,h,edge-back);
    }
  }
  const otherArch=archAssembly.clone(true);
  otherArch.position.set(26.10,0,.80);rear.add(otherArch);
  const inset=mount(rear,0,-.1);
  const otherInset=mount(rear,26.10,.70);
  function stockWallCupboard(inset,reverse){
    currentCase=inset;
    // Three full-height lights with five close-set shelves in the smaller case.
    part(inset,timber,0x736454,0,10.22,-.64,9.7,12.36,.15);
    // Shelves and books are in the wall frame. Each measured pile bears on
    // its shelf, including the two narrow compartments at the left jamb.
    const shelfLevels=[3.99,6.57,8.93,11.55,13.84,16.46];
    const insetWalnut=timber.clone();
    insetWalnut.color.setHex(0x83766c);insetWalnut.roughness=.58;
    for(const x of [-4.81,-1.60,1.60,4.81]){
      part(inset,insetWalnut,0xa09787,x,10.23,.01,.34,12.42,.24);
      for(const side of [-1,1])part(inset,insetWalnut,0xc5b9a3,x+side*.16,10.23,.11,.043,12.38,.075);
    }
    for(let k=0;k<shelfLevels.length;k++){
      const y=shelfLevels[k];
      const thickness=(k===3 || k===5)?.24:.15;
      part(inset,insetWalnut,0xac9989,0,y,-.23,9.78,thickness,1.12);
      part(inset,insetWalnut,0xbbae99,0,y+thickness*.45,.24,9.78,.035,.11);
      if(k===5)break;
      const height=shelfLevels[k+1]-y;
      for(let j=0;j<3;j++){
        const x=(j-1)*3.21;
        const pane=box(inset,reverse?otherNicheGlass:nicheGlass,x,y+height*.5,.002,2.98,height-.13,.017);
        panes.push(pane);
        if(j===0 && k<3)part(inset,insetWalnut,0xa39685,x+.40,y+height*.5,.03,.13,height,.16);
      }
    }
    for(const [i,[x,base,w,h,value]] of nicheVolumes.entries()){
      const inside=mount(inset,reverse?-x:x,-.45);
      inside.position.y=base;
      inside.rotation.z=.012*Math.sin(i*3.01);
      const board=Math.min(.028,h*.09);
      const paper=new THREE.Color().setRGB(value/355,value/365,value/375,THREE.SRGBColorSpace);
      part(inside,pageEdge,paper,0,h/2,0,w,h-board*2,.71);
      const cover=paper.clone().multiplyScalar(.58);
      for(const y of [board*.5,h-board*.5])
        part(inside,leather,cover,0,y,0,w+.035,board,.74);
      if(i%7<4){
        // A leather spine faces the glass. The lighter caps at its ends
        // still show the step between the lapped boards and the spine.
        part(inside,leather,paper,0,h*.5,.357,w*.94,h*.85,.043);
      }
    }
    // Small shelf tickets fastened to the casements, including two round
    // ones in the outer bay. Their observed spacing varies between rows.
    const ticketPaper=new THREE.MeshStandardMaterial({color:0xc5bcaa,roughness:.91});
    const roundTicket=new THREE.CircleGeometry(.127,16);
    for(const [x,y,round] of [[.04,15.14,0],[2.92,12.75,1],[3.03,9.81,1],[-.07,5.52,0],[3.04,5.57,0]]){
      if(round){
        const ticket=new THREE.Mesh(roundTicket,ticketPaper);
        ticket.position.set(x,y,.034);inset.add(ticket);
      }else part(inset,ticketPaper,0xe1d7c4,x,y,.037,.27,.25,.020);
    }
    currentCase=null;
  }
  stockWallCupboard(inset,false);
  stockWallCupboard(otherInset,true);
  // The Saxon plate shows loose folios stepping down from the second
  // cupboard toward the aisle. Keep the piles beside the pier so the
  // route past the cabinet stays open.
  const looseFolioPaper=new THREE.MeshStandardMaterial({map:pageEdge.map,color:0xb0a592,roughness:.95});
  const looseFolioCover=new THREE.MeshStandardMaterial({color:0x443a30,roughness:.9});
  const loosePiles=[
    [28.78,1.78,-.14,[.38,.32,.49,.26,.19,.34,.33]],
    [30.52,3.92,.08,[.36,.43,.31,.34,.21]],
    [29.61,6.65,-.38,[.34,.22,.29]],
    [30.94,6.97,.45,[.25]]
  ];
  for(const [x,z,angle,thicknesses] of loosePiles){
    const stack=mount(rear,x,z,angle);
    let base=.03;
    thicknesses.forEach((height,i)=>{
      const width=2.42-i*.075+.20*Math.sin(i*2.2),depth=1.62+.25*Math.cos(i*2.3);
      const leaf=mount(stack,.21*Math.sin(i*2),.11*Math.cos(i*1.4),.18*Math.sin(i*1.9));
      box(leaf,looseFolioPaper,0,base+height/2,0,width,height-.08,depth);
      for(const y of [base+.025,base+height-.025])
        box(leaf,looseFolioCover,0,y,0,width+.12,.05,depth+.11);
      box(leaf,looseFolioCover,0,base+height/2,-depth/2,width,height,.075);
      base+=height;
    });
  }
  // The divan follows the shallow hollow between the raised end cushions.
  const cushionMat=new THREE.MeshStandardMaterial({color:0x948779,roughness:.98});
  agedSurface(cushionMat,1.16,3.4);
  const cushionSeam=new THREE.MeshStandardMaterial({color:0x686056,roughness:1});
  function softPad(parent,x,y,z,width,height,depth,material,seed=0){
    const geometry=new THREE.BoxGeometry(width,height,depth,36,10,16);
    const positions=geometry.attributes.position;
    const half=new THREE.Vector3(width/2,height/2,depth/2);
    const radii=new THREE.Vector3(Math.min(.60,width*.12),height*.43,Math.min(.52,depth*.20));
    const core=half.clone().sub(radii),lower=core.clone().negate();
    const point=new THREE.Vector3(),nearest=new THREE.Vector3(),offset=new THREE.Vector3();
    for(let i=0;i<positions.count;i++){
      point.fromBufferAttribute(positions,i);nearest.copy(point).clamp(lower,core);
      offset.copy(point).sub(nearest).divide(radii).normalize().multiply(radii);
      point.copy(nearest).add(offset);
      const u=point.x/half.x,v=point.z/half.z,top=point.y/half.y;
      const fullness=Math.max(0,1-u*u)*Math.max(0,1-v*v);
      point.y+=Math.sign(top)*height*.16*fullness-.055*fullness;
      const edge=Math.exp(-6*(1-Math.abs(v)));
      point.y+=.022*Math.sin(point.x*13+seed+v*2)*edge*Math.abs(top);
      positions.setXYZ(i,point.x,point.y,point.z);
    }
    geometry.computeVertexNormals();
    const pad=new THREE.Mesh(geometry,material);pad.position.set(x,y,z);
    pad.castShadow=true;pad.receiveShadow=true;parent.add(pad);
    const outline=[];
    for(let i=0;i<96;i++){
      const a=i*Math.PI*2/96,c=Math.cos(a),q=Math.sin(a);
      outline.push(new THREE.Vector3(Math.sign(c)*Math.pow(Math.abs(c),.20)*(width/2-.04),
        -.025,Math.sign(q)*Math.pow(Math.abs(q),.20)*(depth/2-.025)));
    }
    const piping=new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(outline,true),128,.011,5,true),cushionSeam);
    pad.add(piping);return pad;
  }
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
  upholstery(1.12,.12,.31,1.60,cushionSeam);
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
  for(const stone of [goldStone,porphyry,greenStone]){
    stone.map=mineral;
    agedSurface(stone,1.3,2.7);
  }
  const carvedWalnut=new THREE.MeshStandardMaterial({map:grain,color:0x938b7c,roughness:.59});
  agedSurface(carvedWalnut,1.14,2.78);
  // The upper border has a row of small rings and a lower band of paired
  // volutes. These dimensions are in the wall plane of the 1899 photograph.
  const friezeBed=new THREE.MeshStandardMaterial({color:0xa39a8b,roughness:.93});
  const scrollStone=new THREE.MeshStandardMaterial({color:0x918878,roughness:.90});
  agedSurface(friezeBed,1.42,2.8);agedSurface(scrollStone,1.38,3.6);
  const volute=new THREE.Shape();
  volute.moveTo(0,0);volute.bezierCurveTo(-.62,.22,-1.09,-.30,-1.76,-.10);
  volute.bezierCurveTo(-2.69,.19,-3.08,1.02,-2.82,2.01);
  volute.bezierCurveTo(-2.61,2.96,-1.29,3.30,-.75,2.48);
  volute.bezierCurveTo(-.29,1.76,-.69,1.07,-1.36,1.00);
  volute.bezierCurveTo(-1.83,.95,-2.04,1.31,-1.90,1.75);
  volute.bezierCurveTo(-1.66,1.36,-1.29,1.44,-1.22,1.77);
  volute.bezierCurveTo(-1.09,2.22,-1.65,2.46,-2.01,2.19);
  volute.bezierCurveTo(-2.54,1.82,-2.42,1.00,-1.92,.63);
  volute.bezierCurveTo(-1.37,.20,-.80,.53,-.55,.88);
  volute.bezierCurveTo(-.62,.55,-.56,.38,-.35,.46);
  volute.bezierCurveTo(-.08,.63,-.12,.79,.06,.95);
  volute.bezierCurveTo(.18,.52,.21,.29,0,0);volute.closePath();
  const ring=new THREE.Shape();
  ring.absellipse(0,0,.326,.340,0,Math.PI*2,false,0);
  const opening=new THREE.Path();
  opening.absellipse(-.012,.009,.140,.151,0,Math.PI*2,true,0);
  ring.holes.push(opening);
  const raised=shape=>new THREE.ExtrudeGeometry(shape,{depth:.048,bevelEnabled:true,
    bevelThickness:.018,bevelSize:.022,bevelSegments:2,curveSegments:12});
  const scrollGeo=raised(volute),ringGeo=raised(ring);
  const mateGeo=scrollGeo.clone();
  // The second scroll turns back down towards the lower border.
  scrollGeo.scale(1.076,.974,1);
  mateGeo.rotateZ(Math.PI);mateGeo.scale(.895,1.020,1);
  function ornamentRow(parent,geo,positions,y,z){
    if(parent===east)positions=positions.filter(x=>x>windowDatum+24);
    if(parent===rear)positions=positions.filter(x=>x<28);
    if(parent===east){
      geo.computeBoundingBox();const b=geo.boundingBox;
      positions=positions.filter(x=>[y+b.min.y,y+b.max.y,(y+b.min.y+y+b.max.y)/2].every(height=>
        eastSolidSpans(-34.5,34.5,height).some(([lo,hi])=>x+b.min.x>=lo && x+b.max.x<=hi)));
    }
    const row=new THREE.InstancedMesh(geo,scrollStone,positions.length);
    const matrix=new THREE.Matrix4();
    positions.forEach((x,i)=>row.setMatrixAt(i,matrix.makeTranslation(x,y,z)));
    row.castShadow=true;row.receiveShadow=true;parent.add(row);
  }
  function wallCourse(parent,width,offset=0,upperOnly=false){
    if(!upperOnly)for(const [y,h,mat] of [[15.8,.24,basalt],[16.1,.19,pale],
      [18.5,.25,marble],[21.7,.18,basalt],[22.1,.28,pale]])
      if(parent===south && y<17.35){
        for(const [lo,hi] of southPierSpans(offset+south.position.x,width))
          box(parent,mat,(lo+hi)/2,y,.04,hi-lo,h,.18);
      }else if(parent===east){
        for(const [lo,hi] of eastSolidSpans(offset-width/2,offset+width/2,y-h/2))
          box(parent,mat,(lo+hi)/2,y,.04,hi-lo,h,.18);
      }else box(parent,mat,offset,y,.04,width,h,.18);
    const continued=parent===west || parent===south;
    const course=continued?mount(parent,0,.49):parent;
    if(continued)course.position.y=1.84;
    const face=parent===rear?-.79:.11;
    if(parent===east){
      const strips=[];
      for(let y=22.50;y<28.38;y+=.07)
        for(const [lo,hi] of eastSolidSpans(offset-width/2,offset+width/2,y))
          strips.push([(lo+hi)/2,y+.035,hi-lo]);
      const bed=new THREE.InstancedMesh(boxGeo,friezeBed,strips.length);
      const transform=new THREE.Object3D();
      strips.forEach(([x,y,w],i)=>{
        transform.position.set(x,y,face-.06);transform.scale.set(w,.07,.12);
        transform.updateMatrix();bed.setMatrixAt(i,transform.matrix);
      });
      parent.add(bed);
    }else box(course,friezeBed,offset,25.44,face-.06,width,5.88,.12);
    for(const [y,height,mat] of [[22.6,.12,marble],[23.53,.06,goldStone],
      [23.78,.11,scrollStone],[23.91,.07,marble],[27.48,.07,scrollStone],[28.34,.08,marble]])
      for(const [lo,hi] of parent===east?eastSolidSpans(offset-width/2,offset+width/2,y-height/2):[[offset-width/2,offset+width/2]])
        box(course,mat,(lo+hi)/2,y,face+.026,hi-lo,height,.085);
    const left=offset-width/2,right=offset+width/2;
    function centers(origin,pitch,margin){
      const result=[];
      for(let x=origin+pitch*Math.ceil((left+margin-origin)/pitch);x<=right-margin;x+=pitch)result.push(x);
      return result;
    }
    const axes=centers(9.053,6.52,2.88);
    ornamentRow(course,scrollGeo,axes,24.499,face+.008);
    ornamentRow(course,mateGeo,centers(8.86,6.52,2.88),26.970,face+.006);
    ornamentRow(course,ringGeo,centers(.935,.952,.34),27.90,face+.018);
  }
  wallCourse(west,56.25,5.275);
  wallCourse(east,69);
  wallCourse(south,60.21);
  wallCourse(rear,72.65,8.325,true);
  // Saxon interior: the corner face steps towards the aisle twice. The
  // projection is estimated; each top edge registers against the photograph.
  const upperStone=new THREE.MeshStandardMaterial({map:mineral,color:0x8e877c,roughness:.88});
  agedSurface(upperStone,.54,1.36);
  // Plan illustration 1 steps from the cupboard face (drawing x=447)
  // to the window pier (x=430). At the registered scale that is 3.35
  // units. The intermediate return is estimated from the Saxon image.
  // Use one floor plan for the masonry, dado, cornice and upper plaster.
  const wallOutline=new THREE.Shape();
  // The user's marked crop registers at (+132,-26) in the Saxon plate.
  // The four floor returns back-project to (31.22,2.35), (34.23,-.38),
  // (36.80,-.68), (36.56,6.11). The two distant feet are indistinct;
  // regularise their common masonry face against the existing rear wall.
  const outline=[[30.95,-1.0],[44.65,-1.0],[44.65,2.78],[40.65,2.78],
    [40.65,6.11],[36.59,6.11],[36.59,.45],[34.18,.45],
    [34.18,2.35],[30.95,2.35]];
  outline.forEach(([x,z],i)=>wallOutline[i?'lineTo':'moveTo'](x,-z));
  wallOutline.closePath();
  function wallLayer(bottom,top,material){
    const geometry=new THREE.ExtrudeGeometry(wallOutline,{depth:top-bottom,bevelEnabled:false});
    geometry.rotateX(-Math.PI/2);
    const mesh=new THREE.Mesh(geometry,material);mesh.position.y=bottom;
    mesh.castShadow=true;mesh.receiveShadow=true;rear.add(mesh);
  }
  for(const [bottom,top,material] of [[0,.72,basalt],[.72,17.84,marble],
    [17.84,18.0,basalt],[18.0,18.40,marble],[18.40,18.54,basalt],
    [18.54,30.85,upperStone],[30.85,31.38,pale],[31.38,ceilingHeight,highPlaster]])
    wallLayer(bottom,top,material);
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
  const inlayStone=new THREE.MeshStandardMaterial({map:mineral,color:0x737365,roughness:.75});
  agedSurface(inlayStone,1.65,4.8);
  const arabesque=new THREE.Mesh(inlaidMarble(inlay),inlayStone);
  arabesque.position.z=-.59;rear.add(arabesque);
  const otherInlay=arabesque.clone();otherInlay.position.set(26.1,0,.21);rear.add(otherInlay);
  // The worn pointed panel retains paired stalks rising out of a low
  // scalloped band. Reconstruct their continuous paths on the stone face.
  const stalks=[];
  function stem(points,width){
    const path=new THREE.SplineCurve(points.map(([x,y])=>new THREE.Vector2(x,y)));
    const left=[],right=[];
    for(let j=0;j<=48;j++){
      const t=j/48,p=path.getPoint(t),d=path.getTangent(t);
      const n=new THREE.Vector2(-d.y,d.x).multiplyScalar(width*(1-.62*t)/2);
      left.push(p.clone().add(n));right.push(p.clone().sub(n));
    }
    stalks.push(new THREE.Shape(left.concat(right.reverse())));
  }
  stem([[.11,.64],[.13,1.65],[.16,2.24],[.48,2.83],[1.10,3.23],[1.75,3.08],[2.09,2.46],[2.03,1.76],[1.65,1.36],[1.24,1.45],[1.17,1.81],[1.45,2.03]],.145);
  stem([[.27,1.03],[.50,1.66],[.41,2.37],[.69,3.04],[1.40,3.59],[1.65,3.91],[1.60,4.27]],.10);
  stem([[1.74,1.44],[2.45,1.09],[2.97,1.37],[3.13,1.99],[2.93,2.49],[2.57,2.70]],.095);
  stem([[0,.18],[.38,.47],[.94,.49],[1.40,.18],[1.73,.08],[2.1,.41],[2.70,.49],[3.12,.25],[3.44,.14],[3.83,.44],[4.14,.49]],.13);
  stem([[0,.72],[1.42,.72],[2.78,.73],[4.15,.71]],.085);
  const stalkGeo=new THREE.ExtrudeGeometry(stalks,{depth:.012,bevelEnabled:false});
  const stalkStone=new THREE.MeshStandardMaterial({map:mineral,color:0x8a8976,roughness:.88});
  for(const [cx,z] of [[.33,-.55],[26.43,.25]])for(const sign of [-1,1]){
    const stalk=new THREE.Mesh(stalkGeo,stalkStone);
    stalk.position.set(cx,16.87,z);stalk.scale.x=sign;rear.add(stalk);
  }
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
  // The shelving stops at regularly spaced stone piers. High openings let
  // light reach the aisle above the cabinet cornices.
  const daylight=new THREE.MeshBasicMaterial({color:0xe4ceb0});
  for(const side of [west]){
    for(const x of [-18,0,18]){
      part(side,marble,0xe2cdb1,x,21.38,.10,5.0,5.40,.33);
      part(side,wood,0xb29678,x,21.38,.32,4.62,5.03,.16);
      part(side,daylight,0xffffff,x,21.38,.43,4.35,4.78,.06);
      for(let i=-4;i<=4;i++)part(side,timber,0xc4a57d,x+i*.46,21.38,.50,.065,4.8,.1);
      for(let i=-4;i<=4;i++)part(side,timber,0xc4a57d,x,21.38+i*.52,.51,4.36,.07,.1);
      part(side,marble,0xe2cdb1,x,18.71,.32,5.26,.24,.83);
    }
    for(const x of [-26,-8,16,26]){
      part(side,marble,0xddc8ad,x,12,.10,.72,24,.51);
      for(const y of [1.3,16.85,23.75])part(side,marble,0xe4d1b8,x,y,.21,1.04,.31,.65);
    }
  }
  // The second Oppenheim view shows the mihrab beside a low window seat.
  // Its marble facing is surveyed in the wall plane. The recessed interior
  // and the globes in front remain independently visible from either aisle.
  const mihrab=mount(east,mihrabCenter,.42);
  const depth=2.78;
  const hoodMat=new THREE.MeshStandardMaterial({map:mineral,color:0x514e45,roughness:.72,side:THREE.DoubleSide});
  const greenMarble=new THREE.MeshStandardMaterial({map:mineral,color:0x565f53,roughness:.61});
  const darkMarble=new THREE.MeshStandardMaterial({map:mineral,color:0x57483e,roughness:.55});
  const interior=marble.clone();interior.side=THREE.DoubleSide;
  interior.color.multiplyScalar(.48);
  const arc=(rx,ry,base=0)=>new THREE.EllipseCurve(0,base,rx,ry,0,Math.PI,false,0);
  const marbleFace=new THREE.Shape();
  marbleFace.moveTo(-8.9,0);marbleFace.lineTo(-8.9,22.9);marbleFace.lineTo(8.9,22.9);
  marbleFace.lineTo(8.9,0);marbleFace.lineTo(mihrabRadius,0);
  for(const p of arc(mihrabRadius,hoodRise,spring).getPoints(64))marbleFace.lineTo(p.x,p.y);
  marbleFace.lineTo(-mihrabRadius,0);marbleFace.closePath();
  const surroundMarble=marble.clone();
  surroundMarble.color.multiplyScalar(.90);
  relief(mihrab,marbleFace,surroundMarble,-.39,.48);
  // Dark spandrels fill the rectangular surround above the pale outer
  // archivolt. The fine interlace is inferred from its visible spacing.
  const spandrelStone=new THREE.MeshStandardMaterial({color:0x81786a,roughness:.83});
  spandrelStone.onBeforeCompile=shader=>{
    shader.vertexShader='varying vec2 stoneXY;\n'+shader.vertexShader.replace('#include <begin_vertex>',
      '#include <begin_vertex>\nstoneXY=position.xy;');
    shader.fragmentShader='varying vec2 stoneXY;\n'+shader.fragmentShader.replace('#include <color_fragment>',`
      #include <color_fragment>
      vec2 q=stoneXY*2.8;
      vec2 diag=vec2(q.x+q.y,q.x-q.y)*.7071;
      vec2 d=abs(fract(q)-.5),e=abs(fract(diag)-.5);
      float line=min(abs(max(d.x,d.y)-.36),abs(max(e.x,e.y)-.36));
      float aa=max(.012,fwidth(line));
      float inlay=1.-smoothstep(.025-aa,.025+aa,line);
      diffuseColor.rgb*=.58+inlay*.96;`);
  };
  const spandrel=new THREE.Shape();
  spandrel.moveTo(8.63,spring);spandrel.lineTo(8.63,22.58);
  spandrel.lineTo(-8.63,22.58);spandrel.lineTo(-8.63,spring);
  const outerArchStretch=1.08;
  for(const p of arc(8.24,8.84*outerArchStretch,spring).getPoints(96).reverse())spandrel.lineTo(p.x,p.y);
  spandrel.closePath();relief(mihrab,spandrel,spandrelStone,.106,.022);
  // The right-hand red strokes bound an inlaid surround on this plane.
  // Raise the lower edge enough to clear the outer archivolt crown.
  // Returning the band in the same shallow face preserves the flush corner.
  const designBorder=new THREE.Shape();
  const borderOutline=[[-9.52,0],[-9.52,23.05],[9.52,23.05],[9.52,0],
    [8.88,0],[8.88,22.25],[-8.88,22.25],[-8.88,0]];
  borderOutline.forEach(([x,y],i)=>designBorder[i?'lineTo':'moveTo'](x,y));
  const frameMarble=marble.clone();
  frameMarble.color.multiplyScalar(.75);
  designBorder.closePath();relief(mihrab,designBorder,frameMarble,.132,.025);
  box(mihrab,darkMarble,0,22.27,.153,17.80,.075,.018);
  for(const side of [-1,1])box(mihrab,darkMarble,side*8.90,11.135,.153,.075,22.27,.018);
  // Continue the upper field from the pier across the striped window
  // and over the marble surround in the plane of the adjoining wall.
  // Continue the Saxon finish around the chamber at architectural scale.
  // The rear wall retains its photographed volute frieze below this field.
  const fieldTop=32.70, lowerCourse=18.54;
  function fieldRect(wall,left,right,bottom,top,material,z){
    if(right<=left || top<=bottom)return;
    const field=new THREE.Shape();
    field.moveTo(left,bottom);field.lineTo(right,bottom);
    field.lineTo(right,top);field.lineTo(left,top);field.closePath();
    relief(wall,field,material,z,.045);
  }
  const perimeter=[
    {wall:rear,left:-15.56,right:30.95,z:-.68,bottom:28.42},
    {wall:west,left:-22.85,right:33.4,z:.32,bottom:24.13},
    {wall:south,left:-30.105,right:30.105,z:.32,bottom:lowerCourse},
    {wall:east,left:-33.4,right:22.85,z:.35,bottom:19}
  ];
  for(const {wall,left,right,z,bottom} of perimeter){
    if(wall===east){
      const field=new THREE.Shape();field.moveTo(left,fieldTop);field.lineTo(right,fieldTop);
      field.lineTo(right,bottom);
      for(const center of [rightBayCenter,leftBayCenter]){
        if(center===leftBayCenter){
          field.lineTo(mihrabCenter+9.52,23.05);field.lineTo(mihrabCenter-9.52,23.05);
        }
        for(let i=0;i<=96;i++){
          const angle=Math.PI*i/96,x=center+7.14*Math.cos(angle);
          const y=Math.max(bottom,eastWindowSpring+eastWindowOuterRise*Math.sin(angle));
          if(Math.abs(x-mihrabCenter)>9.52)field.lineTo(x,y);
        }
      }
      field.lineTo(left,bottom);field.closePath();relief(wall,field,upperStone,z,.09);
    }else{
      fieldRect(wall,left,right,bottom,fieldTop,upperStone,z);
      fieldRect(wall,left,right,bottom,bottom+.14,basalt,z+.08);
      fieldRect(wall,left,right,bottom+.14,bottom+.44,marble,z+.08);
    }
    fieldRect(wall,left,right,30.85,30.94,basalt,z+.11);
    fieldRect(wall,left,right,30.94,31.31,spandrelStone,z+.11);
    fieldRect(wall,left,right,31.31,31.39,marble,z+.11);
    fieldRect(wall,left,right,fieldTop-.18,fieldTop+.10,pale,z+.11);
  }
  // Wrap the cornice around each exposed face of the stepped masonry.
  // Each return has its own horizontal tangent for the engraved pattern.
  for(let i=2;i<outline.length;i++){
    const [ax,az]=outline[i], [bx,bz]=outline[(i+1)%outline.length];
    const span=Math.hypot(bx-ax,bz-az);
    const face=mount(rear,(ax+bx)/2,(az+bz)/2,Math.atan2(bz-az,ax-bx));
    fieldRect(face,-span/2,span/2,16.86,17.05,archRim,.024);
    fieldRect(face,-span/2,span/2,17.05,17.53,spandrelStone,.020);
    fieldRect(face,-span/2,span/2,17.53,17.75,archLight,.030);
    fieldRect(face,-span/2,span/2,30.85,30.94,basalt,.015);
    fieldRect(face,-span/2,span/2,30.94,31.31,spandrelStone,.015);
    fieldRect(face,-span/2,span/2,31.31,31.39,marble,.015);
    fieldRect(face,-span/2,span/2,31.39,fieldTop,upperStone,.015);
  }
  // The window wall has a visible expanse of stonework between its bays.
  // Run the inset marble courses to the jambs and the corners.
  for(const [lo,hi] of southPierSpans(south.position.x,60.21)){
    for(const [y,h,material] of [[2.7,.18,marble],[8.8,.27,basalt],[9.2,.37,marble],[17,.31,basalt]]){
      fieldRect(south,lo,hi,y-h/2,y+h/2,material,.18);
    }
  }
  // Continue between the entrance wall's clerestory frames, leaving their
  // lights and sills exposed. Each panel ends at the masonry jamb.
  for(const [left,right] of [[-22.85,-20.63],[-15.37,-2.63],[2.63,15.37],[20.63,33.4]]){
    fieldRect(west,left,right,lowerCourse,24.13,upperStone,.32);
    fieldRect(west,left,right,lowerCourse,lowerCourse+.40,spandrelStone,.39);
  }
  function recessStrip(parent,bottom,top,material) {
    const vertices=[],uv=[],indices=[];
    for(let i=0;i<=48;i++){
      const angle=Math.PI*i/48;
      const low=bottom(angle),high=top(angle);
      vertices.push(...low,...high);uv.push(i/48,low[1]/18,i/48,high[1]/18);
      if(i){const n=i*2;indices.push(n-2,n-1,n,n,n-1,n+1);}
    }
    const mesh=new THREE.BufferGeometry();
    mesh.setAttribute('position',new THREE.Float32BufferAttribute(vertices,3));
    mesh.setAttribute('uv',new THREE.Float32BufferAttribute(uv,2));
    mesh.setIndex(indices);mesh.computeVertexNormals();
    parent.add(new THREE.Mesh(mesh,material));
  }
  const vault=(latitude,angle)=>[mihrabRadius*Math.cos(angle)*Math.cos(latitude),
    spring+hoodRise*Math.sin(latitude),.10-depth*Math.sin(angle)*Math.cos(latitude)];
  recessStrip(mihrab,a=>[mihrabRadius*Math.cos(a),0,.10-depth*Math.sin(a)],a=>vault(0,a),interior);
  const bowl=new THREE.Mesh(new THREE.SphereGeometry(1,64,32,Math.PI,Math.PI,0,Math.PI/2),hoodMat);
  bowl.position.set(0,spring,.10);bowl.scale.set(mihrabRadius,hoodRise,depth);mihrab.add(bowl);
  // The Academy plate resolves patches of pale ornament against the dark
  // hood. Their vertices follow the same ellipsoid as the underlying stone.
  const hoodInlay=new THREE.BufferGeometry();
  const hoodPoints=[],hoodNormals=[];
  for(const [u,v] of mihrabInlay.hood.uv){
    const [x,y,z]=vault(v*Math.PI/2,u*Math.PI);
    const inward=new THREE.Vector3(-x/mihrabRadius**2,(spring-y)/hoodRise**2,(.10-z)/depth**2).normalize();
    hoodNormals.push(...inward.toArray());
    hoodPoints.push(x+.017*inward.x,y+.017*inward.y,z+.017*inward.z);
  }
  hoodInlay.setAttribute('position',new THREE.Float32BufferAttribute(hoodPoints,3));
  hoodInlay.setAttribute('normal',new THREE.Float32BufferAttribute(hoodNormals,3));
  hoodInlay.setIndex(mihrabInlay.hood.indices);
  const insetStone=new THREE.MeshStandardMaterial({color:0x898275,side:THREE.DoubleSide,roughness:.84});
  mihrab.add(new THREE.Mesh(hoodInlay,insetStone));
  // The upright panels and miniature arches return around the recess.
  // In the face-on survey the dark lancets alternate with pale panels.
  const panelStone=darkMarble.clone();panelStone.side=THREE.DoubleSide;
  const facing=(theta,y,lip)=>[(mihrabRadius-lip)*Math.cos(theta),y,.10-(depth-lip)*Math.sin(theta)];
  recessStrip(mihrab,a=>facing(a,9.38,.020),a=>facing(a,10.95,.020),panelStone);
  const shellStone=archLight.clone();shellStone.side=THREE.DoubleSide;
  shellStone.color.multiplyScalar(.58);
  const centers=5, pitch=Math.PI/centers;
  for(let i=0;i<centers;i++){
    const axis=(i+.5)*pitch;
    const stripe=(a,y)=>facing(axis+(a/Math.PI-.5)*.276,y,.032);
    recessStrip(mihrab,a=>stripe(a,1.49),a=>stripe(a,9.31+.47*(1-Math.abs(2*a/Math.PI-1))),panelStone);
  }
  for(let i=0;i<=centers;i++){
    const axis=i*pitch;
    const point=(a,r,rise)=>facing(THREE.MathUtils.clamp(axis+Math.cos(a)*r/mihrabRadius,0,Math.PI),
      9.85+rise*Math.sin(a),.053);
    recessStrip(mihrab,a=>facing(THREE.MathUtils.clamp(axis+.53*Math.cos(a)/mihrabRadius,0,Math.PI),9.36,.047),
      a=>point(a,.53,.54),insetStone);
    for(let j=0;j<9;j++){
      const sector=a=>(Math.PI*j+a)/9;
      recessStrip(mihrab,a=>point(sector(a),.53,.54),a=>point(sector(a),.86,.91),
        j%2?shellStone:panelStone);
    }
  }
  for(const [y,h] of [[.78,.36],[1.28,.17],[10.96,.24],[11.54,.19],[12.06,.27]]){
    const band=(a,height)=>[(mihrabRadius-.047)*Math.cos(a),height,.106-(depth-.057)*Math.sin(a)];
    recessStrip(mihrab,a=>band(a,y),a=>band(a,y+h),panelStone);
  }
  for(const [rx,ry,band,mat,stretch] of [[mihrabRadius,hoodRise,.35,pale,1],
      [7.85,8.45,.18,darkMarble,outerArchStretch],[8.06,8.66,.16,pale,outerArchStretch]]){
    const shape=ringSegment(arc(rx,ry*stretch,spring),arc(rx+band,(ry+band)*stretch,spring),0,1,64);
    relief(mihrab,shape,mat,.092,.09);
  }
  // Saxon and the Academy photograph show a lobed dark border just
  // outside the inner archivolt. Carve its contour around the opening.
  const hoodBorder=new THREE.Shape(arc(3.18,hoodRise+.30,spring).getPoints(128));
  for(let i=128;i>=0;i--){
    const angle=Math.PI*i/128;
    const lobe=.14+.25*Math.abs(Math.sin(13*angle));
    hoodBorder.lineTo((3.23+lobe)*Math.cos(angle),spring+(hoodRise+.35+lobe)*Math.sin(angle));
  }
  hoodBorder.closePath();
  relief(mihrab,hoodBorder,darkMarble,.128,.012);
  function inlaidMarble(rings){
    const paths=rings.map(([outline,...holes])=>{
      const points=loop=>loop.map(([x,y])=>new THREE.Vector2(x,y));
      const shape=new THREE.Shape(points(outline));
      shape.holes=holes.map(hole=>new THREE.Path(points(hole)));return shape;
    });
    return new THREE.ExtrudeGeometry(paths,{depth:.024,bevelEnabled:false});
  }
  // Raise the outer crown while preserving the inner archivolt and the
  // spring line of the inlay. Close to the inner edge the rise falls away.
  const fan=inlaidMarble(mihrabInlay.fan.map(polygon=>polygon.map(ring=>ring.map(([x,y])=>{
    const inner=Math.hypot(x/3.24,y/3.68);
    const stretch=1+(outerArchStretch-1)*THREE.MathUtils.smoothstep(inner,1,2.27);
    return [x,y*stretch];
  }))));
  const flankGreen=greenMarble.clone(), flankBrown=darkMarble.clone();
  flankGreen.color.multiplyScalar(1.36);
  flankBrown.color.multiplyScalar(1.36);
  const shaftStone=new THREE.MeshStandardMaterial({map:mineral,color:0x62615a,roughness:.74});
  const capitalStone=new THREE.MeshStandardMaterial({map:mineral,color:0x918065,roughness:.83});
  agedSurface(shaftStone,1.2,2.8);
  agedSurface(capitalStone,.96,3.6);
  const inscriptionStone=new THREE.MeshStandardMaterial({color:0x75654f,roughness:.93});
  // Survey illustration 18 resolves different strokes on the two lintels.
  // Mount the rectified contours in wall coordinates to preserve their direction.
  for(const [index,contours] of mihrabInlay.inscriptions.entries()){
    const lettering=new THREE.Mesh(inlaidMarble(contours),inscriptionStone);
    lettering.position.set(index===0?-6.24:6.24,11.5,.249);
    lettering.scale.z=.22;
    mihrab.add(lettering);
  }
  for(const sign of [-1,1]){
    const half=mount(mihrab,0,.10);half.scale.x=sign;
    const foliage=new THREE.Mesh(fan,greenMarble);foliage.position.y=spring;half.add(foliage);
    // Survey plate 18 records both registers, their connecting bands and
    // the stone foot as one composition on each side of the niche.
    const flank=sign<0?mihrabFlank.left:mihrabFlank.right;
    for(const [contours,material] of [[flank.green,flankGreen],[flank.brown,flankBrown]]){
      const design=new THREE.Mesh(inlaidMarble(contours),material);
      design.position.set(sign*6.24,.52,.118);mihrab.add(design);
    }
    box(half,darkMarble,6.24,11.5,.004,4.82,1.1,.18);
    box(half,marble,6.24,11.5,.098,4.48,.82,.10);
    const pillar=new THREE.Mesh(new THREE.CylinderGeometry(.36,.45,10.72,24),shaftStone);
    pillar.position.set(3.48,5.9,.26);half.add(pillar);
    for(const [y,r1,r2,h,material] of [[.30,.65,.70,.60,marble],[11.25,.43,.39,.16,shaftStone],
        [11.56,.59,.41,.53,capitalStone],[11.94,.70,.59,.24,capitalStone]]){
      const m=new THREE.Mesh(new THREE.CylinderGeometry(r1,r2,h,12),material);
      m.position.set(3.48,y,.26);half.add(m);
    }
    // Low leaves spread across the flared faces beneath the square abacus.
    for(let i=0;i<8;i++){
      const angle=i*Math.PI/4;
      const leaf=new THREE.Mesh(new THREE.SphereGeometry(1,10,8),capitalStone);
      leaf.scale.set(.105,.26,.055);
      leaf.position.set(3.48+.50*Math.sin(angle),11.62,.26+.50*Math.cos(angle));
      leaf.rotation.set(.24,angle,0,'YXZ');half.add(leaf);
    }
    box(half,capitalStone,3.48,12.07,.26,1.25,.13,1.03);
    box(half,darkMarble,6.24,.35,.08,4.95,.60,.32);
  }
  // Both octagonal stands show a projecting top, a rosette on each face
  // and a pointed opening between the feet. Continue the visible joinery
  // around the far faces; the photograph does not resolve the tiny tesserae.
  // The archive shows dark walnut underneath the pale shell inlay.
  const standWood=new THREE.MeshStandardMaterial({map:grain,roughness:.66});
  standWood.color.setRGB(.76,1.10,1.44);
  standWood.name='Globe stand walnut';
  const standRim=new THREE.MeshStandardMaterial({map:grain,roughness:.56});
  standRim.color.setRGB(.83,1.19,1.47);
  standRim.name='Globe stand polished rim';
  const shellInlay=new THREE.MeshStandardMaterial({color:0xd8d2bc,roughness:.56});
  const boneLine=new THREE.MeshStandardMaterial({color:0x998f7f,roughness:.72});
  const mountMetal=new THREE.MeshStandardMaterial({color:0x746754,roughness:.60,metalness:.30});
  // Period terrestrial cartography from Rand McNally's 1887 twelve-inch
  // gores (Library of Congress 2007627521). The printed strips have been
  // reprojected to spherical UVs. The Damascus globe makers are unknown.
  const globeMap=texture('globe-1887');
  globeMap.wrapS=THREE.RepeatWrapping;
  // Light reflected from the sill reaches the shaded paper beneath the
  // horizon rings. Keep the map visible in that soft bounce.
  const globeFinish=new THREE.MeshStandardMaterial({
    map:globeMap,color:0xeae6dd,roughness:.86,
    emissiveMap:globeMap,emissive:0xffffff,emissiveIntensity:.085
  });
  const facets=8, halfAngle=Math.PI/facets,caseRadius=1.51;
  const faceWidth=2*caseRadius*Math.sin(halfAngle), apothem=caseRadius*Math.cos(halfAngle);
  const apron=new THREE.Shape(),halfFace=faceWidth/2;
  apron.moveTo(-halfFace,0);apron.lineTo(-halfFace,3.31);
  apron.lineTo(halfFace,3.31);apron.lineTo(halfFace,0);apron.lineTo(.37,0);
  apron.lineTo(.37,.32);apron.bezierCurveTo(.37,.50,.20,.64,0,.85);
  apron.bezierCurveTo(-.20,.64,-.37,.50,-.37,.32);apron.lineTo(-.37,0);apron.closePath();
  const apronGeo=new THREE.ExtrudeGeometry(apron,{depth:.077,bevelEnabled:false});
  const lightShapes=[],outlineShapes=[];
  const archInlay=new THREE.Shape();
  archInlay.moveTo(-.397,.10);archInlay.lineTo(-.397,.32);
  archInlay.bezierCurveTo(-.397,.53,-.20,.68,0,.89);
  archInlay.bezierCurveTo(.20,.68,.397,.53,.397,.32);
  archInlay.lineTo(.397,.10);archInlay.lineTo(.42,.10);archInlay.lineTo(.42,.32);
  archInlay.bezierCurveTo(.42,.55,.22,.70,0,.92);
  archInlay.bezierCurveTo(-.22,.70,-.42,.55,-.42,.32);
  archInlay.lineTo(-.42,.10);archInlay.closePath();
  outlineShapes.push(archInlay);
  function lozenge(shapes,x,y,w,h){
    shapes.push(new THREE.Shape([[x,y+h/2],[x+w/2,y],[x,y-h/2],[x-w/2,y]].map(p=>new THREE.Vector2(...p))));
  }
  function border(shapes,x,y,rx,ry,thickness,sides){
    const ring=new THREE.Shape(),hole=new THREE.Path();
    for(let i=0;i<=sides;i++){
      const a=i*2*Math.PI/sides+Math.PI/2;
      ring[i?'lineTo':'moveTo'](x+rx*Math.cos(a),y+ry*Math.sin(a));
      hole[i?'lineTo':'moveTo'](x+(rx-thickness)*Math.cos(-a),y+(ry-thickness)*Math.sin(-a));
    }
    ring.holes.push(hole);shapes.push(ring);
  }
  border(outlineShapes,0,1.93,.44,.48,.040,8);
  border(outlineShapes,0,1.93,.34,.36,.028,8);
  lozenge(lightShapes,0,1.93,.128,.158);
  for(let i=0;i<8;i++){
    const a=Math.PI*i/4;
    lozenge(lightShapes,.393*Math.cos(a),1.93+.424*Math.sin(a),.114,.136);
    const x=Math.cos(a),y=Math.sin(a);
    const petal=new THREE.Shape();
    petal.moveTo(.10*x,1.93+.10*y);
    petal.quadraticCurveTo(.23*x-.085*y,1.93+.23*y+.085*x,.31*x,1.93+.31*y);
    petal.quadraticCurveTo(.23*x+.085*y,1.93+.23*y-.085*x,.10*x,1.93+.10*y);
    petal.closePath();outlineShapes.push(petal);
  }
  for(const y of [1.03,1.19,2.61,2.77]){
    for(let i=-2;i<=2;i++){
      const x=i*.164+(y===1.19 || y===2.77?.081:0);
      border(outlineShapes,x,y,.079,.081,.021,4);
      if(!(i%2))lozenge(lightShapes,x,y,.032,.045);
    }
  }
  for(const y of [.82,1.41,2.42,3.02])lozenge(lightShapes,0,y,.080,.122);
  for(const sign of [-1,1]){
    for(let i=0;i<16;i++)lozenge(outlineShapes,sign*(halfFace-.080),.20+i*.197,.038,.073);
    for(const y of [1.02,1.43,1.90,2.40,2.93])lozenge(lightShapes,sign*(halfFace-.072),y,.080,.102);
    for(let i=0;i<4;i++)lozenge(lightShapes,sign*(.08+.091*i),.756-.112*i,.043,.065);
  }
  const paleMotifs=new THREE.ShapeGeometry(lightShapes),lineMotifs=new THREE.ShapeGeometry(outlineShapes);
  const globeGeo=new THREE.SphereGeometry(.94,48,32);
  const stemGeo=new THREE.LatheGeometry([[0,0],[.37,0],[.41,.045],[.39,.10],[.29,.15],[.16,.20],
    [.12,.27],[.16,.33],[.14,.38],[.095,.43],[.11,.55],[.16,.67],[.15,.73],[.10,.77],
    [.065,.84],[.11,.92],[.10,1.00],[0,1.02]].map(p=>new THREE.Vector2(...p)),24);
  const disk=(top,bottom,h)=>new THREE.CylinderGeometry(top,bottom,h,8,1,false,halfAngle);
  const molding=[[disk(1.58,1.51,.12),3.27,standWood],[disk(1.62,1.58,.085),3.37,standRim],
    [disk(1.70,1.62,.095),3.46,standWood],[disk(1.70,1.70,.045),3.525,standRim]];
  const hoopGeo=new THREE.TorusGeometry(1.015,.031,8,96);
  const standShadowGeometry=new THREE.PlaneGeometry(4.4,4.4);
  standShadowGeometry.rotateX(-Math.PI/2);
  const standShadow=new THREE.ShaderMaterial({
    transparent:true,depthWrite:false,
    vertexShader:`varying vec2 floorUV;
      void main(){floorUV=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`,
    fragmentShader:`varying vec2 floorUV;
      void main(){float r=length((floorUV-.5)*2.);
      gl_FragColor=vec4(.035,.025,.018,.54*(1.-smoothstep(.38,.98,r)));}`
  });
  // The archive camera constrains the centers and relative scale of the
  // two spheres. Their meridian mounts sit on dark turned stems.
  // The two stem axes straddle the prayer niche at equal offsets. A
  // common setback keeps the octagonal cases aligned in the front view.
  for(const [side,scale,azimuth,spin,caseHeight,centerHeight] of [
    [-1,.985,.21,1.05,.925,5.81],[1,1.036,-.23,3.68,.88,5.36]
  ]){
    const x=side*2.627,z=2.435;
    const stand=mount(mihrab,x,z);stand.scale.setScalar(scale);
    const contact=new THREE.Mesh(standShadowGeometry,standShadow);
    contact.position.set(0,.044,.15);stand.add(contact);
    const casework=new THREE.Group();
    casework.scale.y=caseHeight;stand.add(casework);
    for(const [geometry,y,material] of molding){
      const moldingMesh=new THREE.Mesh(geometry,material);
      moldingMesh.position.y=y;casework.add(moldingMesh);
    }
    // Orient the caps to the same eight vertices as the shell below.
    const faces=[[apronGeo,standWood,-.077],[lineMotifs,boneLine,.002],[paleMotifs,shellInlay,.006]];
    for(const [geometry,material,offset] of faces){
      const panels=new THREE.InstancedMesh(geometry,material,facets);
      for(let i=0;i<facets;i++){
        const a=i*2*halfAngle,matrix=new THREE.Matrix4().makeRotationY(a);
        matrix.setPosition((apothem+offset)*Math.sin(a),0,(apothem+offset)*Math.cos(a));
        panels.setMatrixAt(i,matrix);
      }
      casework.add(panels);
    }
    const stem=new THREE.Mesh(stemGeo,mountMetal);
    stem.position.y=3.55*caseHeight;
    stem.scale.y=(centerHeight-1.01-stem.position.y)/1.02;
    stand.add(stem);
    const mountHoop=mount(stand,0,0,azimuth+.70);mountHoop.position.y=centerHeight;
    const polarAxis=new THREE.Group();polarAxis.rotation.z=.27;mountHoop.add(polarAxis);
    const globe=new THREE.Mesh(globeGeo,globeFinish);globe.rotation.y=spin;polarAxis.add(globe);
    const meridian=new THREE.Mesh(hoopGeo,mountMetal);mountHoop.add(meridian);
    const axle=new THREE.Mesh(new THREE.CylinderGeometry(.029,.029,2.03,10),mountMetal);
    polarAxis.add(axle);
    const horizon=new THREE.Mesh(new THREE.TorusGeometry(1.045,.035,8,96),standRim);
    horizon.position.y=centerHeight+.025;horizon.rotation.x=Math.PI/2;stand.add(horizon);
  }
  const lamp=mount(mihrab,-.65,3.43);
  const patinatedBrass=new THREE.MeshStandardMaterial({
    color:0x8e8066,metalness:.43,roughness:.67,side:THREE.DoubleSide
  });
  // In Saxon the lamp has a pierced, flared sleeve with a small visible
  // lower cage. Cut the openings through the curved wall of the sleeve.
  const lampShell=[],lampTriangles=[];
  const panels=4,rows=24,columns=18;
  const panelAngle=2*Math.PI/panels;
  for(let panel=0;panel<panels;panel++){
    for(let row=0;row<=rows;row++){
      const t=row/rows,y=13.10+3.40*t,radius=1.25-.73*t;
      const crown=Math.sqrt(Math.max(0,1-((t-.62)/.23)**2));
      const cut=t<.15 || t>.85?0:.38*(t<=.62?1:crown);
      for(let column=0;column<=columns;column++){
        const angle=.30+panel*panelAngle+cut+(panelAngle-2*cut)*column/columns;
        lampShell.push(radius*Math.cos(angle),y,radius*Math.sin(angle));
        const i=lampShell.length/3-1;
        if(row && column)lampTriangles.push(i-columns-2,i-1,i,i-columns-2,i,i-columns-1);
      }
    }
  }
  const lampShade=new THREE.BufferGeometry();
  lampShade.setAttribute('position',new THREE.Float32BufferAttribute(lampShell,3));
  lampShade.setIndex(lampTriangles);lampShade.computeVertexNormals();
  lamp.add(new THREE.Mesh(lampShade,patinatedBrass));
  function lampCollar(y,radius,wire){
    const collar=new THREE.Mesh(new THREE.TorusGeometry(radius,wire,8,32),patinatedBrass);
    collar.position.y=y;collar.rotation.x=Math.PI/2;lamp.add(collar);
  }
  lampCollar(13.10,1.26,.064);
  lampCollar(16.46,.55,.065);
  lampCollar(12.25,1.11,.052);
  for(let i=0;i<12;i++){
    const angle=i*Math.PI/6;
    const drop=new THREE.Mesh(new THREE.CylinderGeometry(.047,.039,.87,6),patinatedBrass);
    drop.position.set(1.12*Math.cos(angle),12.69,1.12*Math.sin(angle));lamp.add(drop);
  }
  const lampStem=[[.37,16.48],[.32,16.69],[.51,17.04],[.42,17.31],[.20,17.54],
    [.13,18.04],[.28,18.30],[.36,18.42],[.29,18.55],[.12,18.65],[.075,19.87]];
  lamp.add(new THREE.Mesh(new THREE.LatheGeometry(lampStem.map(([r,y])=>new THREE.Vector2(r,y)),24),patinatedBrass));
  const hanger=mount(lamp,0,0,.38);hanger.position.y=20.37;
  hanger.add(new THREE.Mesh(new THREE.TorusGeometry(.53,.074,8,32),patinatedBrass));
  box(hanger,patinatedBrass,0,0,0,.075,.92,.065);
  box(hanger,patinatedBrass,0,0,0,.92,.075,.065);
  const suspension=new THREE.Mesh(new THREE.CylinderGeometry(.035,.035,ceilingHeight-20.84,6),dark);
  suspension.position.y=(ceilingHeight+20.84)/2;lamp.add(suspension);
  // The bright opening is wide enough for the low divan visible underneath.
  const sill=mount(east,leftBayCenter,.39);
  // Place the loose cushions in the floor strip directly below each
  // window, with clearance from the sill and the edge of the runner.
  const ticking=cushionMat.clone();
  ticking.onBeforeCompile=(shader)=>{
    shader.vertexShader='varying vec3 fabricPosition;\n'+shader.vertexShader.replace(
      '#include <begin_vertex>','#include <begin_vertex>\nfabricPosition=position;');
    shader.fragmentShader='varying vec3 fabricPosition;\n'+shader.fragmentShader.replace(
      '#include <color_fragment>',`
      #include <color_fragment>
      float warp=(fabricPosition.x+.035*sin(fabricPosition.z*3.))*5.1;
      float ink=.5+.5*cos(6.2831853*warp);
      float resolved=1.-smoothstep(.18,.55,fwidth(warp));
      diffuseColor.rgb*=mix(.97,1.12-.42*ink*ink,resolved);`);
  };
  const seatLeather=new THREE.MeshStandardMaterial({color:0x594b3c,roughness:.88});
  const cushionScale=1.25;
  function windowSeat(bay,side){
    const widthScale=side*1.065;
    const seat=mount(east,bay-side*.95+6.20*widthScale,.39-2.65+5.15);
    seat.scale.set(widthScale*cushionScale,cushionScale,cushionScale);
    softPad(seat,0,.14,0,8.55,.24,2.24,cushionSeam,2);
    softPad(seat,0,.35,0,8.61,.33,2.30,ticking,5);
    for(const x of [-2.13,2.13]){
      const pillow=softPad(seat,x,.90,-.95,4.17,.34,1.01,ticking,x+6.20);
      pillow.rotation.x=1.19;
      pillow.rotation.z=.025*Math.cos(x+6.20);
    }
    const arm=softPad(seat,-4.17,.89,0,2.15,.38,.98,cushionMat,1);
    arm.rotation.order='YXZ';arm.rotation.y=Math.PI/2;arm.rotation.x=1.17;
    return seat;
  }
  const readingSeat=windowSeat(leftBayCenter,1);
  // The photographed front seam sits closer to the runner than the sill.
  readingSeat.position.x+=.80;
  readingSeat.position.z+=2.95;
  readingSeat.scale.x*=1.08;
  windowSeat(rightBayCenter,-1);
  // The light page edges of two small closed books cross the seat seam.
  const seatPaper=new THREE.MeshStandardMaterial({color:0xc6bba5,roughness:1});
  const pile=mount(readingSeat,-.08,.02,.19);
  pile.scale.setScalar(1/cushionScale);
  pile.position.y=.55*(1-1/cushionScale);
  for(const [y,width,offset,angle] of [[.55,1.77,0,0],[.77,1.62,-.09,-.20]]){
    const book=mount(pile,offset,0,angle);
    box(book,seatPaper,0,y+.092,0,width,.15,1.16);
    for(const h of [y,y+.185])box(book,seatLeather,0,h,0,width+.055,.035,1.21);
  }
  // The plan shows the window backs beyond the niche-wall face. Treat
  // this as one deep opening, with glazing at the back of the reveals.
  // 6.7 model units is approximately 1.1 m at the registered drawing scale.
  const windowRevealDepth=6.7;
  const sashLight=new THREE.MeshBasicMaterial({color:0xf4e9d4});sashLight.userData.window=true;   // atmosphere.js: the sun's shafts come through it
  box(sill,sashLight,0,eastWindowMid,-windowRevealDepth,11.28,eastWindowHeight-.03,.10);
  for(const sign of [-1,1]){
    box(sill,marble,sign*5.70,eastWindowMid,-windowRevealDepth/2,.22,eastWindowHeight,windowRevealDepth);
    box(sill,wood,sign*5.68,eastWindowMid,-windowRevealDepth+.09,.12,eastWindowHeight+.10,.17);
  }
  for(const y of [eastWindowSill,eastWindowSpring])box(sill,wood,0,y,-windowRevealDepth+.09,11.49,.12,.17);
  // Deep stone sill and lintel returns meet the recessed frame, rather
  // than leaving a floating luminous rectangle behind the facade.
  box(sill,marble,0,.73,-windowRevealDepth/2,12.2,1.46,windowRevealDepth);
  for(const sign of [-1,1])box(sill,marble,sign*5.88,(eastWindowSpring+2.02)/2,.20,.54,eastWindowSpring-.02,.76);
  const railIron=new THREE.MeshStandardMaterial({color:0x8e897b,roughness:.82,metalness:.18});
  for(const x of [-5.10,-3.65,-2.20,-.73,.73,2.20,3.65,5.10])
    box(sill,railIron,x,1.83,.32,.075,1.29,.083);
  box(sill,railIron,0,2.47,.32,11.59,.10,.105);
  // The historic window head is a concave stone hood, not a gold panel.
  // A half ellipsoid supplies a continuous intrados and real side reveals.
  const windowStone=new THREE.MeshStandardMaterial({map:mineral,color:0x918d7c,roughness:.88,side:THREE.DoubleSide});
  // The inset stone receives less diffuse light where the hood curves
  // behind the jamb. Evaluate the falloff in recess coordinates.
  windowStone.onBeforeCompile=shader=>{
    shader.vertexShader='varying vec3 hoodPoint;\n'+shader.vertexShader.replace(
      '#include <begin_vertex>','#include <begin_vertex>\nhoodPoint=position;');
    shader.fragmentShader='varying vec3 hoodPoint;\n'+shader.fragmentShader.replace(
      '#include <aomap_fragment>',`#include <aomap_fragment>
        float recess=1.-.31*smoothstep(.25,5.9,-hoodPoint.z);
        float jamb=1.-.20*smoothstep(.45,5.3,hoodPoint.x);
        reflectedLight.indirectDiffuse*=recess*jamb;
        reflectedLight.directDiffuse*=mix(1.,recess*jamb,.47);`);
  };
  const windowVault=(latitude,angle)=>[5.65*Math.cos(angle)*Math.cos(latitude),
    eastWindowSpring+eastWindowRise*Math.sin(latitude),.11-windowRevealDepth*Math.sin(angle)*Math.cos(latitude)];
  const hoodVertices=[],hoodUV=[],hoodIndices=[];
  for(let j=0;j<=24;j++)for(let i=0;i<=64;i++){
    hoodVertices.push(...windowVault(j*Math.PI/48,i*Math.PI/64));
    hoodUV.push(i/64,j/24);
    if(j && i){const n=j*65+i;hoodIndices.push(n-66,n-65,n,n-66,n,n-1);}
  }
  const windowHood=new THREE.BufferGeometry();
  windowHood.setAttribute('position',new THREE.Float32BufferAttribute(hoodVertices,3));
  windowHood.setAttribute('uv',new THREE.Float32BufferAttribute(hoodUV,2));
  windowHood.setIndex(hoodIndices);windowHood.computeVertexNormals();
  sill.add(new THREE.Mesh(windowHood,windowStone));
  // Fill the spandrels at the spring line between the half-dome's curved
  // footprint and the rectangular window frame behind it.
  recessStrip(sill,angle=>windowVault(0,angle),
    angle=>[5.65*Math.cos(angle),eastWindowSpring,-windowRevealDepth-.05],windowStone);
  for(let i=0;i<17;i++){
    const stone=ringSegment(arc(5.65,eastWindowRise,eastWindowSpring),arc(6.70,eastWindowOuterRise,eastWindowSpring),i/17,(i+1)/17,5);
    relief(sill,stone,i%2?archDark:archLight,.12,.50);
  }
  // The bright glazing uses an unlit material. Supply the diffuse daylight
  // it admits so the deep jamb and the underside of the arch catch light.
  const bayDaylight=new THREE.PointLight(0xfff8ed,620,26,2);
  bayDaylight.position.set(0,13.2,-windowRevealDepth+.65);
  sill.add(bayDaylight);
  sill.scale.x=1.065;
  const secondWindow=sill.clone(true);
  secondWindow.position.x=rightBayCenter;east.add(secondWindow);
  const nicheLight=new THREE.SpotLight(0xf9f2e3,324,32,1.04,.95,2);
  nicheLight.position.set(-3.5,11.7,8.7);nicheLight.target.position.set(-.3,11.4,0);
  rear.add(nicheLight,nicheLight.target);
  const skylight=new THREE.PointLight(0xf3e8cc,570,80,2);
  skylight.position.set(-17,20,16);rear.add(skylight);
  const cabinetLight=new THREE.SpotLight(0xfff6e9,576,55,1.19,.76,2);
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
  const endFill=new THREE.PointLight(0xe6ebef,385,37,2);
  endFill.position.set(13.2,12.2,17.9);scene.add(endFill);
  // Light entering through the nearest east clerestory reaches the high
  // marble above the divan and the jamb on the far side of the niche.
  const aisleDay=new THREE.SpotLight(0xfff5e4,1450,90,.96,1,2);
  aisleDay.position.set(49.4,21.38,12.5);
  aisleDay.target.position.set(7.5,15.5,-.2);
  rear.add(aisleDay,aisleDay.target);
  const bounce=new THREE.PointLight(0xffe6c6,115,52,2);
  bounce.position.set(-10,15,31);rear.add(bounce);
  // The plan places the courtyard door across from the mihrab. The outer
  // leaf frame in survey illustration 13 is approximately twice as tall as wide.
  const doorway=mount(west,doorCenter,0);
  for(const sign of [-1,1]){
    box(doorway,marble,sign*(doorWidth/2+.37),doorHeight/2,-.53,.74,doorHeight,2.32);
    const leaf=box(doorway,timber,sign*doorWidth/4,doorHeight/2,-1.45,doorWidth/2-.08,doorHeight-.12,.26);
    for(const [y,h] of [[2.52,4.1],[9.0,7.2]]){
      box(doorway,wood,leaf.position.x,y,-1.27,2.78,h,.18);
      box(doorway,timber,leaf.position.x,y,-1.15,2.43,h-.39,.10);
    }
    box(doorway,brass,sign*.29,5.55,-1.01,.13,.31,.13);
  }
  box(doorway,marble,0,doorHeight+.34,-.52,doorWidth+1.49,.68,2.34);
  box(doorway,marble,0,.10,.14,doorWidth+.41,.20,1.32);
  box(doorway,pale,0,15.14,-.21,doorWidth+1.56,2.27,.83);
  const upperTrim=ornamentMesh(wallCarvings[0],.034,incised);
  upperTrim.scale.set(1.28,1.32,1);upperTrim.position.set(-12.70,-12.17,.23);doorway.add(upperTrim);
  // The plan shows two windows in the wall opposite the arched cupboards.
  // Their positions are carried into the same survey axes as the mihrab.
  const windowLight=new THREE.MeshBasicMaterial({color:new THREE.Color(4.8,4.65,4.22)});
  windowLight.color.setRGB(4.8,4.65,4.22);windowLight.userData.window=true;
  for(const surveyX of southWindowCenters){
    const x=south.position.x-surveyX;
    const windowRecess=mount(south,x,-southWindowDepth);
    part(windowRecess,marble,0xd4c9b7,0,9.43,.18,12.88,16.84,.54);
    part(windowRecess,timber,0xc2ab93,0,9.43,.51,12.26,16.22,.25);
    part(windowRecess,windowLight,0xffffff,0,9.43,.68,12.0,15.84,.065);
    for(const dx of [-4,-2,0,2,4])part(windowRecess,wood,0x766e5e,dx,9.43,.75,.075,15.84,.11);
    for(let y=2.5;y<17.3;y+=1.48)part(windowRecess,wood,0x99836b,0,y,.75,12,.075,.1);
  }
  // The book and shadow camera use y=0 for the contact plane. Lower the
  // room around it and bring the desktop to that same plane.
  const desk=new THREE.Group();world.add(desk);
  desk.rotation.y=rear.rotation.y-Math.PI/2;
  // Figure 21C places several seated readers at one table. Its precise
  // footprint in 1899 is uncertain. Keep both paths past its long sides clear.
  const deskLength=10.6,deskWidth=4.8,legX=deskLength/2-.36,legZ=deskWidth/2-.30;
  box(desk,timber,0,-.095,0,deskLength,.18,deskWidth).receiveShadow=true;
  box(desk,edge,0,-.22,0,deskLength-.17,.08,deskWidth-.16);
  for(const side of [-1,1]){
    box(desk,timber,0,-.48,side*legZ,2*legX,.5,.14);
    box(desk,timber,side*legX,-.48,0,.14,.5,2*legZ);
    box(desk,timber,side*legX,-3.24,0,.14,.20,2*legZ);
    for(const z of [-legZ,legZ]){
      box(desk,timber,side*legX,-2.16,z,.24,3.95,.24);
      box(desk,edge,side*legX,-.96,z,.30,.16,.30);
    }
  }
  // Flush inlay follows the tabletop perimeter; the center receives the manuscript.
  for(const inset of [.11,.15]) for(const side of [-1,1]){
    box(desk,edge,0,-.0017,side*(deskWidth/2-inset),deskLength-2*inset,.002,.012);
    box(desk,edge,side*(deskLength/2-inset),-.0017,0,.012,.002,deskWidth-2*inset);
  }
  // The end grain of a gathered text block swells between its boards.
  // A shallow polygonal section rounds the projecting shoulders in silhouette.
  const bookSection=new THREE.Shape();
  const shoulders=[[-.48,-.41],[-.41,-.48],[.27,-.49],[.47,-.44],[.50,-.25],
    [.49,.30],[.42,.43],[.14,.50],[-.30,.47],[-.47,.41],[-.50,.21],[-.50,-.26]];
  shoulders.forEach(([x,y],i)=>bookSection[i?'lineTo':'moveTo'](x,y));bookSection.closePath();
  const blockGeo=new THREE.ExtrudeGeometry(bookSection,{depth:1,bevelEnabled:false});
  blockGeo.translate(0,0,-.5);
  // The solid shelves and the backing restrict the portion of the room
  // visible from a volume. Carry the physical glazing plane with each
  // cabinet batch so the light falls off with depth on all its elevations.
  function glazingPlane(group){
    group.updateWorldMatrix(true,false);
    const normal=new THREE.Vector3(0,0,1).transformDirection(group.matrixWorld);
    const point=new THREE.Vector3().setFromMatrixPosition(group.matrixWorld);
    return new THREE.Vector4(normal.x,normal.y,normal.z,-normal.dot(point));
  }
  function cabinetGeometry(shared,plane,count){
    const geo=new THREE.BufferGeometry();
    geo.setIndex(shared.index);
    for(const [name,attr] of Object.entries(shared.attributes))geo.setAttribute(name,attr);
    geo.setAttribute('doorPlane',new THREE.InstancedBufferAttribute(new Float32Array(plane.toArray()),4,false,count));
    return geo;
  }
  const instancedFor=new Map(), hidden=new THREE.Matrix4().makeScale(0,0,0);
  // Hide or restore the baked parts of a lendable volume.
  world.userData.librarySlots={slots:shelfSlots,
    // the instanced batches, for clearance tests: every box of the room's cases, volumes, boards and rails
    instanced:()=>{const all=[];world.traverse(o=>{if(o.isInstancedMesh)all.push(o);});return all;},   // the wrapper tongues too
    meshFor:(zone,material)=>instancedFor.get(zone)?.get(material)??null,
    setShown(slot,shown){
      for(const [zone,material,index] of slot.parts){
        const mesh=instancedFor.get(zone)?.get(material);if(!mesh)continue;
        if(!slot.saved)slot.saved=new Map();
        const key=mesh.uuid+':'+index;
        if(!shown){if(!slot.saved.has(key)){const m=new THREE.Matrix4();mesh.getMatrixAt(index,m);slot.saved.set(key,m);}mesh.setMatrixAt(index,hidden);}
        else if(slot.saved.has(key))mesh.setMatrixAt(index,slot.saved.get(key));
        mesh.instanceMatrix.needsUpdate=true;
      }
    }};
  for(const [zone,materials] of batches)for(const [material,items] of materials){
    const shared=material===pageEdge?blockGeo:boxGeo;
    const inside=glazedCases.has(zone) && (material===polished || material===pageEdge || material===leather);
    const geo=inside?cabinetGeometry(shared,glazingPlane(zone),items.length):shared;
    const mesh=new THREE.InstancedMesh(geo,material,items.length);
    items.forEach(([matrix,color],i)=>{mesh.setMatrixAt(i,matrix);mesh.setColorAt(i,color);});
    if(!instancedFor.has(zone))instancedFor.set(zone,new Map());
    instancedFor.get(zone).set(material,mesh);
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
  // Visibility of sky and both aisle openings below the freestanding
  // cabinet. Each atlas slice is a horizontal section through its feet.
  const plinthLight=loader.load('zahiriyya/plinth-light.png');
  plinthLight.flipY=false;plinthLight.generateMipmaps=false;
  plinthLight.minFilter=THREE.LinearFilter;
  cabinet.updateWorldMatrix(true,false);
  const cabinetInverse=cabinet.matrixWorld.clone().invert();
  for(const surface of [sillWood,footMat,polished]){
    const grainFinish=surface.onBeforeCompile.bind(surface);
    const key=surface.customProgramCacheKey();
    surface.onBeforeCompile=(shader,engine)=>{
      grainFinish(shader,engine);
      shader.uniforms.plinthAtlas={value:plinthLight};
      shader.uniforms.cabinetInverse={value:cabinetInverse};
      shader.fragmentShader='uniform sampler2D plinthAtlas;uniform mat4 cabinetInverse;\n'+shader.fragmentShader.replace('#include <aomap_fragment>',`
        #include <aomap_fragment>
        vec3 pBase=(cabinetInverse*vec4(finishPosition,1.)).xyz;
        if(pBase.y<4.15 && pBase.x>-23.8 && pBase.x<2.1 && pBase.z>-17.45 && pBase.z<2.15){
          vec3 faceNormal=normalize(cross(dFdx(pBase),dFdy(pBase)));
          pBase+=.145*faceNormal;
          vec2 cell=clamp((pBase.xz+vec2(23.8,17.45))/vec2(25.9,19.60),0.,1.)*vec2(115.,57.)+.5;
          float level=clamp((pBase.y-.02)*17./4.2,0.,17.);
          vec2 uv=vec2(cell.x/116.,(cell.y+floor(level)*58.)/1044.);
          vec3 visible=mix(texture2D(plinthAtlas,uv).rgb,
            texture2D(plinthAtlas,uv+vec2(0.,1./18.)).rgb,fract(level));
          float keyShare=clamp(.55+.43*faceNormal.z-.27*faceNormal.x,.15,.95);
          float direct=mix(visible.b,visible.g,keyShare);
          reflectedLight.directDiffuse*=mix(.24,1.,direct);
          reflectedLight.indirectDiffuse*=mix(.25,1.,visible.r);
          reflectedLight.directSpecular*=mix(.40,1.,direct);
          reflectedLight.indirectSpecular*=mix(.48,1.,visible.r);
        }
      `);
    };
    surface.customProgramCacheKey=()=>key+'-plinth-light';
  }
  for(const surface of [polished,pageEdge,leather]){
    const previous=surface.onBeforeCompile.bind(surface);
    const previousKey=surface.customProgramCacheKey();
    surface.onBeforeCompile=(shader,engine)=>{
      previous(shader,engine);
      shader.vertexShader='attribute vec4 doorPlane; varying vec4 opening;\n'+shader.vertexShader.replace(
        '#include <project_vertex>','opening=doorPlane;\n#include <project_vertex>');
      shader.fragmentShader='varying vec4 opening;\n'+shader.fragmentShader.replace('#include <aomap_fragment>',`
        #include <aomap_fragment>
        if(dot(opening.xyz,opening.xyz)>.5 && finishPosition.y>-.05 && finishPosition.y<12.95){
          float d=max(0.,-dot(opening,vec4(finishPosition,1.)));
          vec3 n=normalize(cross(dFdx(finishPosition),dFdy(finishPosition)));
          float front=max(0.,dot(n,opening.xyz));
          // A typical shelf opening is 2.1 leaf heights. The solid
          // angle depends on whether the surface faces or grazes it.
          float across=1.-d/sqrt(d*d+2.1*2.1);
          float facing=1.05/sqrt(d*d+1.05*1.05);
          float sky=mix(across,facing,front);
          reflectedLight.indirectDiffuse*=mix(.18,1.,sky);
          reflectedLight.directDiffuse*=mix(.22,1.,sky*sky);
          reflectedLight.directSpecular*=mix(.30,1.,sky);
          reflectedLight.indirectSpecular*=mix(.22,1.,sky);
        }
      `);
    };
    surface.customProgramCacheKey=()=>previousKey+'-case-aperture';
  }
  // The two glazing locations each capture their own reflected room once.
  // A point-source highlight can exceed the half-float render target's
  // finite range. Bound radiance before storage so the environment filter
  // cannot spread an infinite texel across every reflective material.
  const boundedMaterials=new Set();
  world.traverse(mesh=>{
    const material=mesh.material;
    if(!material?.isMeshStandardMaterial || boundedMaterials.has(material))return;
    boundedMaterials.add(material);
    const finish=material.onBeforeCompile.bind(material);
    const key=material.customProgramCacheKey();
    material.onBeforeCompile=(shader,engine)=>{
      finish(shader,engine);
      shader.fragmentShader=shader.fragmentShader.replace('#include <tonemapping_fragment>',
        'gl_FragColor.rgb=clamp(gl_FragColor.rgb,vec3(0.),vec3(60000.));\n#include <tonemapping_fragment>');
    };
    material.customProgramCacheKey=()=>key+'-finite-radiance';
  });
  const ready = new Promise(resolve => { manager.onLoad = resolve; });
  return ready.then(async ()=>{
    rear.updateWorldMatrix(true,false);
    for(const pane of panes)pane.visible=false;
    // compile the room's shaders off the main thread first (KHR_parallel_shader_compile where the
    // browser has it), so the captures below only draw
    const compileView=new THREE.PerspectiveCamera(90,1,.18,115);
    // (with a capture's target bound: drawing into it uses other shader variants than the screen)
    const previousTarget=renderer.getRenderTarget();
    renderer.setRenderTarget(reflection);
    const compiling=renderer.compileAsync(world,compileView);
    renderer.setRenderTarget(previousTarget);
    try{await compiling;}catch{/* older drivers: the captures compile */}
    function capture(group,point,target,material){
      const probe=new THREE.CubeCamera(.18,115,target);
      group.localToWorld(probe.position.copy(point));
      (material===nicheGlass?nicheLight:cabinetLight).getWorldPosition(material.uniforms.daylightPosition.value);
      endFill.getWorldPosition(material.uniforms.endDaylight.value);
      material.uniforms.roomInverse.value.copy(rear.matrixWorld).invert();
      material.uniforms.roomBasis.value.setFromMatrix4(rear.matrixWorld);
      material.uniforms.probeCenter.value.copy(probe.position).applyMatrix4(material.uniforms.roomInverse.value);
      probe.update(renderer,world);
    }
    // The varnished stiles pick up the same broad window reflections as the
    // adjacent panes: the captured room, prefiltered once for the worn finish.
    // The prefiltered target is made (blank) and given to the materials before
    // the captures, and filled in place after them, so every room shader is
    // compiled once, by the captures, and the first frame reuses it.
    const filter=new THREE.PMREMGenerator(renderer);
    const reflectedRoom=filter.fromCubemap(reflection.texture);
    for(const surface of [polished,footMat,carvedWalnut,sillWood,cornerTimber]){
      surface.envMap=reflectedRoom.texture;surface.envMapIntensity=.66;
      surface.needsUpdate=true;
    }
    for(const surface of [pageEdge,leather,marble,wood,archDark,archLight]){
      surface.envMap=reflectedRoom.texture;surface.envMapIntensity=.73;
      surface.needsUpdate=true;
    }
    capture(cabinet,new THREE.Vector3(-10,11,2),reflection,glass);
    for(const name of ['roomInverse','roomBasis','probeCenter','daylightPosition','endDaylight']){
      returnGlass.uniforms[name].value.copy(glass.uniforms[name].value);
      longSideGlass.uniforms[name].value.copy(glass.uniforms[name].value);
    }
    capture(cabinet,new THREE.Vector3(1.1,10,-islandDepth/4),endReflection,endGlass);
    for(const name of ['roomInverse','roomBasis','probeCenter','daylightPosition','endDaylight'])
      rightEndGlass.uniforms[name].value.copy(endGlass.uniforms[name].value);
    capture(inset,new THREE.Vector3(0,9,.8),nicheReflection,nicheGlass);
    capture(otherInset,new THREE.Vector3(0,9,.8),otherNicheReflection,otherNicheGlass);
    filter.fromCubemap(reflection.texture,reflectedRoom);
    filter.dispose();
    for(const pane of panes)pane.visible=true;
    return {
      shellSpans: [south.position.z+.95, east.position.x-west.position.x],
      mihrabWidth: 2*mihrabRadius, windowOffset: Math.abs(sill.position.x-mihrab.position.x),
      crestReview: { center: cabinet.localToWorld(new THREE.Vector3(-10.85,21.4,-islandDepth/2)).toArray(), cameras: [[-10.85,24,12],[-10.85,24,-islandDepth-12],[12,24,-islandDepth/2],[-33,24,-islandDepth/2],[-10.85,37,5]].map(p=>cabinet.localToWorld(new THREE.Vector3(...p)).toArray()) },
      windowRevealDepth, islandDepth, deskHeight: -scene.position.y, oppositeWindowRecessDepth: 8.7,
      domeBaseWorld: cap.getWorldPosition(new THREE.Vector3()).toArray()
    };
  });
}
