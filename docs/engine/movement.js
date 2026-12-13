// The mesh is exported by tools/grand_engine.py. All surfaces, lighting and
// the floating dust are evaluated at runtime, with the site's vendored Three.
import * as T from '../library/vendor/three.module.min.js';

const pi=Math.PI, tau=2*pi;
const clamp=x=>Math.max(0,Math.min(1,x));
const ramp=(a,b,t)=>{const x=clamp((t-a)/(b-a)); return x*x*(3-2*x);};

async function readMovement() {
  const res=await fetch(new URL('movement.bin',import.meta.url));
  if(!res.ok) throw Error('Missing instrument mesh');
  const data=await res.arrayBuffer(), meshes=[];
  for(let offset=0; offset<data.byteLength;) {
    const [n,size]=new Uint32Array(data,offset,2);
    offset+=8;
    const v=new Int16Array(data,offset,n*4), p=new Float32Array(n*3), id=new Uint8Array(n);
    for(let i=0;i<n;i++){
      for(let j=0;j<3;j++) p[i*3+j]=v[i*4+j]/30000;
      id[i]=v[i*4+3];
    }
    offset+=n*8;
    const geometry=new T.BufferGeometry();
    geometry.setAttribute('position',new T.BufferAttribute(p,3));
    geometry.setAttribute('surface',new T.BufferAttribute(id,1));
    geometry.setIndex(new T.BufferAttribute(new Uint16Array(data,offset,size),1));
    offset+=2*size;
    meshes.push(geometry);
  }
  return meshes;
}

const vertexShader=`
  attribute float surface;
  varying vec3 local,eye;
  varying float kind;
  void main(){
    local=position;
    kind=surface;
    vec4 p=modelViewMatrix*vec4(position,1.);
    eye=p.xyz;
    gl_Position=projectionMatrix*p;
  }`;

const fragmentShader=`
  varying vec3 local,eye;
  varying float kind;
  uniform float time, pulse, success, opening, beam, exposed;
  uniform vec2 pointer, marks;
  const float PI=3.14159265;

  float noise(vec2 p){
    vec3 v=fract(p.xyx*vec3(.1031,.1030,.0973));
    v+=dot(v,v.yxz+33.33);
    return fract((v.x+v.y)*v.z);
  }
  float cloud(vec2 p){
    vec2 i=floor(p),f=fract(p); f=f*f*(3.-2.*f);
    return mix(mix(noise(i),noise(i+vec2(1,0)),f.x),
               mix(noise(i+vec2(0,1)),noise(i+1.),f.x),f.y);
  }

  // GGX microfacet distribution, Smith masking and Schlick Fresnel.
  vec3 lamp(vec3 L,vec3 N,vec3 V,vec3 albedo,float metal,float rough){
    vec3 H=normalize(V+L);
    float a2=rough*rough*rough*rough;
    float nh=max(dot(N,H),0.),nl=max(dot(N,L),0.),nv=max(dot(N,V),.001);
    float den=nh*nh*(a2-1.)+1.;
    float D=a2/(PI*den*den);
    float k=(rough+1.)*(rough+1.)/8.;
    float G=1./(4.*mix(nv,1.,k)*mix(nl,1.,k));
    vec3 F0=mix(vec3(.045),albedo,metal);
    vec3 F=F0+(1.-F0)*pow(1.-max(0.,dot(H,V)),5.);
    return nl*((1.-metal)*albedo/PI+F*D*G);
  }
  void main(){
    int m=int(kind+.5);
    vec3 N=normalize(cross(dFdx(eye),dFdy(eye))),V=normalize(-eye);
    vec2 xy=local.xy;
    float r=length(xy),a=atan(xy.x,xy.y);
    float grain=noise(floor(xy*1100.))-.5;
    float patina=.36*cloud(xy*11.)+.4*cloud(xy*55.)+.24*cloud(xy*200.);
    float scratch=smoothstep(.89,.99,cloud(vec2(xy.x*17.,xy.y*1820.+xy.x*923.)));
    float brush=cloud(vec2(r*950.,a*8.))-.5;
    vec3 base=vec3(.82,.452,.153);
    float metal=.84,rough=.32;
    if(m==1) {base=vec3(1.,.68,.255);rough=.245;}
    if(m==2) {base=mix(vec3(.62,.208,.065),vec3(.028,.19,.16),smoothstep(.55,.79,patina));rough=.39;}
    if(m==3) {base=vec3(.009,.028,.049);rough=.22;metal=.34;}
    if(m==4) {base=vec3(.08,.036,.015);rough=.5;}
    if(m==5 || m==7) base=vec3(.81,.77,.62);
    if(m==8) {base=vec3(.006,.002,.001);metal=.12;rough=.74;}
    if(m!=6 && m!=8) {
      base*=.78+patina*.42+grain*.17+brush*.13;
      rough+=.12*(patina-.5)+grain*.035+scratch*.23;
      N=normalize(N+vec3(grain*.019+scratch*.23,brush*.023,0.));
    }
    vec3 R=reflect(-V,N);
    float swing=sin(time*.54);
    vec3 L=normalize(vec3(-.66+.58*swing+pointer.x,.79+pointer.y,.91));
    // A broad softbox and a pair of narrow strips, reflected across the
    // machined face. Offset the reflection with distance from the light.
    vec3 env=vec3(.23,.21,.19)+vec3(.17,.16,.15)*R.y;
    float slit=dot(R,vec3(.69,.35,.03))+dot(eye.xy,vec2(.8,-.49))+.45+beam;
    float window=exp(-6.*slit*slit);
    float strip=exp(-315.*pow(abs(slit-.17),2.));
    float rim=exp(-19.*pow(abs(slit+1.07),2.));
    env+=vec3(.96,.94,.85)*window+vec3(1.2,1.2,1.1)*strip;
    env+=vec3(.46,.66,.93)*(rim+smoothstep(.46,.93,R.x));
    vec3 color=base*env*mix(.24,.73,metal);
    color+=vec3(1.,.87,.66)*1.36*lamp(L,N,V,base,metal,rough);
    color+=vec3(.61,.78,1.)*1.1*lamp(normalize(vec3(.8,-.58,.38)),N,V,base,metal,rough+.09);
    color+=vec3(1.,.55,.28)*.7*lamp(normalize(vec3(-.85,-.8,.36)),N,V,base,metal,.4);
    if(m==3) color+=vec3(.014,.035,.067)*(window+.08);
    if(m==1) color+=base*.12;
    if(m==8) color*=.3;
    if(m==6){
      // Facet-dependent internal reflections and absorption through the stone.
      vec3 ray=refract(-V,N,.59);
      vec3 internal=reflect(ray,normalize(vec3(xy*10.,.51)));
      float caustic=pow(max(dot(internal,L),0.),6.)+pow(abs(sin(a*6.+time*.4)),8.)*.21;
      vec3 tint=mix(vec3(.95,.008,.016),vec3(.008,.84,.38),success);
      color=tint*(.06+.53*pow(abs(dot(N,L)),3.)+caustic*3.3+.48*exp(-r*24.)+pulse);
      color+=vec3(1.,.93,.75)*(pow(max(0.,dot(R,L)),24.)*3.+strip*.45);
    }
    // Inlaid lozenges indicate the two letters from the active passage.
    if(local.z>.117 && r>.691 && r<.832){
      bool outer=r>.76;
      float offset=a-(outer?marks.x:marks.y);
      float d=abs(r-(outer?.797:.725))+r*abs(atan(sin(offset),cos(offset)));
      vec3 glass=mix(vec3(.95,.015,.01),vec3(.01,1.,.52),success);
      color=mix(color,vec3(.031,.012,.007),1.-smoothstep(.016,.019,d));
      color+=glass*2.2*(1.-smoothstep(.006,.015,d));
    }
    // A single travelling reflection for the opening and a successful solve.
    if(pulse>.008){
      float dist=r+.03*cos(a*23.);
      float wave=exp(-185.*pow(abs(dist+log(.001+pulse)*.27),2.));
      color+=vec3(1.,.56,.13)*wave*(m==8 || m==4 ? 1.6 : .16);
    }
    float edge=exp(-40.*pow(abs(eye.x+.42*eye.y+beam),2.));
    color=mix(color,color*(.025+edge*3.3),opening);
    color*=1.-.7*(1.-exposed)*(1.-smoothstep(-.03,.092,local.z));
    gl_FragColor=vec4(color,1.);
  }`;

const postVertex=`
  varying vec2 st;
  void main(){st=uv;gl_Position=vec4(position.xy,0.,1.);}`;
const postFragment=`
  uniform sampler2D hdr, depthMap;
  uniform vec2 pixel;
  varying vec2 st;
  vec3 aces(vec3 x){return clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0.,1.);}
  void main(){
    vec4 c=texture2D(hdr,st);
    float depth=texture2D(depthMap,st).r;
    vec3 bloom=vec3(0.);
    float occ=0.;
    for(int i=0;i<12;i++){
      float a=float(i)*2.39996;
      vec2 dir=vec2(cos(a),sin(a));
      vec2 tap=st+dir*pixel*(2.+float(i)*.6);
      float dz=depth-texture2D(depthMap,tap).r;
      occ+=smoothstep(.00003,.00032,dz)*(1.-smoothstep(.003,.009,dz));
      vec3 b=texture2D(hdr,st+dir*pixel*(1.5+float(i)*1.1)).rgb;
      bloom+=clamp(b-.96,0.,3.);
    }
    vec3 light=bloom*.027;
    vec3 col=c.rgb*(1.-occ*.074)+light;
    float alpha=max(c.a,clamp(dot(light,vec3(1.)),0.,1.));
    gl_FragColor=vec4(aces(col*.89),alpha);
    #include <colorspace_fragment>
  }`;

function motes(uniforms) {
  const geo=new T.BufferGeometry();
  const positions=Float32Array.from({length:480*3},()=>Math.random()*2-1);
  geo.setAttribute('position',new T.BufferAttribute(positions,3));
  const material=new T.ShaderMaterial({uniforms,transparent:true,depthWrite:false,
    blending:T.AdditiveBlending,
    vertexShader:`
      uniform float time, pulse;
      varying float strength;
      void main(){
        vec3 p=position;
        float z=p.z;
        p.xy*=1.4;
        p.x+=.085*sin(time*.36+z*52.);
        p.y=mod(p.y+time*(.034+.023*z)+1.4,2.8)-1.4;
        p.z*=.64;
        strength=(.56+.4*sin(z*83.+time*1.3))*(.4+pulse);
        gl_Position=projectionMatrix*modelViewMatrix*vec4(p,1.);
        gl_PointSize=2.+6.*pow(abs(z),3.);
      }`,
    fragmentShader:`
      varying float strength;
      void main(){
        float r=length(gl_PointCoord-.5);
        gl_FragColor=vec4(1.,.56,.18,strength*exp(-r*r*23.));
      }`});
  return new T.Points(geo,material);
}

export async function movement(canvas){
  const context=canvas.getContext('webgl2',{alpha:true,premultipliedAlpha:false});
  if(!context) throw Error('WebGL 2 is unavailable');
  const geometries=await readMovement();
  const renderer=new T.WebGLRenderer({canvas,context,alpha:true,premultipliedAlpha:false});
  const scene=new T.Scene(), camera=new T.PerspectiveCamera(30,1,.1,18);
  const target=new T.WebGLRenderTarget(1,1,{
    samples:Math.min(renderer.capabilities.maxSamples,4),
    type:renderer.extensions.has('EXT_color_buffer_float') ? T.HalfFloatType : T.UnsignedByteType,
    depthTexture:new T.DepthTexture(1,1,T.UnsignedIntType)
  });
  const post=new T.Scene(), pixel=new T.Vector2();
  post.add(new T.Mesh(new T.PlaneGeometry(2,2),new T.ShaderMaterial({
    uniforms:{hdr:{value:target.texture},depthMap:{value:target.depthTexture},pixel:{value:pixel}},
    vertexShader:postVertex, fragmentShader:postFragment,depthTest:false,depthWrite:false
  })));
  const uniforms={pointer:{value:new T.Vector2()},marks:{value:new T.Vector2()}};
  for(const name of ['time','pulse','success','opening','beam','exposed']) uniforms[name]={value:0};
  const material=new T.ShaderMaterial({vertexShader,fragmentShader,uniforms,side:T.DoubleSide});
  const instrument=new T.Group();
  scene.add(instrument,motes(uniforms));
  const layers=Array.from({length:7},()=>{
    const group=new T.Group();
    instrument.add(group);
    return group;
  });
  function mesh(id,layer){
    const object=new T.Mesh(geometries[id],material);
    layers[layer].add(object);
    return object;
  }
  mesh(0,0);
  const stars=mesh(1,1);
  const outer=[mesh(2,3),mesh(4,3)],inner=[mesh(3,4),mesh(5,4)];
  const crown=mesh(6,2),sun=mesh(8,2),rose=mesh(9,5);
  const planets=[],pins=[];
  for(let i=0;i<4;i++){
    const angle=pi/4+i*pi/2;
    const gear=mesh(7,2),pin=mesh(11,3);
    gear.position.set(.3969*Math.sin(angle),.3969*Math.cos(angle),0);
    pin.rotation.z=-angle;
    planets.push(gear); pins.push(pin);
  }
  mesh(10,6);
  const ray=new T.Raycaster(), plane=new T.Plane(new T.Vector3(0,0,1),-.13);
  const relative=new T.Matrix4(), hit=new T.Vector3(), jewel=new T.Vector3();
  let side=0,quality=1.65,slow=0,fast=0;
  function draw(state){
    const {time,dt,age,paused,spread,zoom,yaw,tilt,isolated,angles,letters,success,pulse,pointer}=state;
    const t=age, opening=1-ramp(.52,1.34,t), exploded=1-ramp(1.78,4.52,t);
    const width=canvas.clientWidth;
    if(!width) return;
    // Adjust internal resolution to frame time. Do not shrink on intentional idle frames.
    if(!paused && dt>0){
      slow=dt>(t<6?.049:.09) ? slow+1 : 0;
      fast=dt<.021 ? fast+1 : 0;
      if(slow>=4){ quality=Math.max(1.04,quality-.22); slow=0; }
      if(fast>=35){ quality=Math.min(1.85,quality+.12); fast=0; }
    }
    const scale=paused ? 1.65 : quality;
    const size=Math.min(width<440 ? 800 : 1440,Math.round(width*Math.min(scale,Math.max(1.42,devicePixelRatio))));
    if(size!==side){
      side=size;
      renderer.setSize(side,side,false);target.setSize(side,side);pixel.set(1/side,1/side);
    }
    const pair=letters===24 ? 1 : 0;
    for(let i=0;i<2;i++){
      outer[i].visible=inner[i].visible=i===pair;
      outer[i].rotation.z=angles[0];
      inner[i].rotation.z=angles[1];
    }
    const travel=1-ramp(.48,2.05,t),depth=Math.max(exploded,spread);
    const inspectScale=isolated<0 ? 1 : [1,1.65,1.58,1.1,1.23,1.95,4][isolated];
    camera.position.set(0,0,(4.12+depth*2.02-travel*4.24)/(zoom*inspectScale));
    camera.position.z=Math.max(.65,camera.position.z);
    camera.updateMatrixWorld();
    instrument.rotation.set(.325+tilt+.77*depth+pointer.y*.17,
                            -.31+yaw-.22*depth+pointer.x*.17,-.28*exploded);
    instrument.position.set(.51*travel,-.42*travel,0);
    for(let i=0;i<layers.length;i++){
      const layer=layers[i];
      layer.visible=isolated<0 || i===isolated;
      const fly=1-ramp(1.18+i*.315,2.36+i*.335,t);
      layer.position.z=isolated>=0 ? 0 : -.93*depth+.329*i*Math.max(fly,spread);
      layer.rotation.z=(i%2?-1:1)*fly*(3.3+i*.46);
    }
    const drive=angles[1]-angles[0]+(1-ramp(1.9,3.75,t))*pi*.85;
    crown.rotation.z=drive;
    sun.rotation.z=-2*drive;
    planets.forEach((planet,i)=>{
      planet.rotation.z=4*drive-pi/4-i*pi/2+pi/18;
      const pin=pins[i], retract=.049*state.release+.21*(1-ramp(3.5,4.13,t));
      pin.position.set(-Math.sin(pin.rotation.z)*retract,Math.cos(pin.rotation.z)*retract,
                       .008+retract*.55);
    });
    stars.rotation.z=time*.032+drive*.33;
    rose.rotation.z=-drive*.125;
    uniforms.time.value=time;
    uniforms.opening.value=opening;
    uniforms.exposed.value=depth;
    uniforms.beam.value=opening ? .8-1.75*ramp(0,1.36,t) : .28*Math.cos(time*.63);
    uniforms.pointer.value.copy(pointer);
    uniforms.marks.value.fromArray(state.marks);
    uniforms.success.value=success;
    const openingPulse=t>=4.39 && t<6 ? Math.exp(-(t-4.39)*3.1) : 0;
    uniforms.pulse.value=paused ? 0 : Math.max(pulse,openingPulse);
    renderer.setRenderTarget(target);
    renderer.render(scene,camera);
    renderer.setRenderTarget(null);
    renderer.render(post,camera);
    jewel.set(0,0,.267).applyMatrix4(layers[6].matrixWorld).project(camera);
    return jewel;
  }
  function pick(x,y) {
    ray.setFromCamera({x,y},camera);
    ray.ray.applyMatrix4(relative.copy(instrument.matrixWorld).invert());
    if(!ray.ray.intersectPlane(plane,hit)) return {radius:2,angle:0};
    return {radius:Math.hypot(hit.x,hit.y),angle:Math.atan2(hit.y,hit.x)};
  }
  return {draw,pick};
}
