// The 3D landscape for the Voynich origin map. The page works without it: if WebGL is missing, the flat map stays.
// It keeps the page's own view state v = {k: screen pixels per map pixel, x, y} and only changes how that view is drawn.
import * as T from './three.module.min.js';
const EX=3.6/400, FOV=30, LIFT=40, TAN=Math.tan(FOV*Math.PI/360), LITE=SMALL()||matchMedia('(pointer:coarse)').matches&&Math.min(screen.width,screen.height)<=820, HW=LITE?1948:3895, HH=LITE?1193:2385;   // phones and small tablets get a lighter landscape
const still=()=>matchMedia('(prefers-reduced-motion:reduce)').matches||!!window.NOANIM;
const mapEl=document.querySelector('#map'),stageEl=document.querySelector('#stage'),pinsEl=document.querySelector('#pins');
const lerp=(a,b,t)=>a+(b-a)*t,cl=(x,a,b)=>Math.min(b,Math.max(a,x)),sm=(a,b,x)=>{x=cl((x-a)/(b-a),0,1);return x*x*(3-2*x)};

const canvas=document.createElement('canvas');canvas.id='gl';canvas.setAttribute('aria-hidden','true');
const renderer=new T.WebGLRenderer({canvas,antialias:false,powerPreference:'high-performance'});
const gl=renderer.getContext(),dbg=gl.getExtension('WEBGL_debug_renderer_info');
const soft=/swiftshader|software|basic render|llvmpipe/i.test(dbg?gl.getParameter(dbg.UNMASKED_RENDERER_WEBGL):'');
renderer.autoClear=false;renderer.outputColorSpace=T.LinearSRGBColorSpace;

const img=u=>new Promise((ok,no)=>{const i=new Image();i.onload=()=>ok(i);i.onerror=()=>no(new Error('Could not load '+u));i.src=u});
const big_=!soft&&gl.getParameter(gl.MAX_TEXTURE_SIZE)>=8192&&!matchMedia('(max-width:820px)').matches,sfx=LITE?'-mobile.webp':big_?'.webp':'-small.webp';
const [hi,ni,ai]=await Promise.all([LITE?'height-mobile.webp':'height.webp','normal'+sfx,'ground'+sfx].map(img));
const heights=(()=>{const c=document.createElement('canvas');c.width=HW;c.height=HH;const x=c.getContext('2d',{willReadFrequently:true});x.drawImage(hi,0,0);
  const p=x.getImageData(0,0,HW,HH).data,o=new Float32Array(HW*HH);for(let i=0;i<o.length;i++)o[i]=(p[i*4]*256+p[i*4+1])/12*EX;return o})();
function hAt(x,y){const u=cl(x/W*HW-.5,0,HW-1.01),w=cl(y/H*HH-.5,0,HH-1.01),i=u|0,j=w|0,a=u-i,b=w-j,q=(m,n)=>heights[(j+n)*HW+i+m];return (q(0,0)*(1-a)+q(1,0)*a)*(1-b)+(q(0,1)*(1-a)+q(1,1)*a)*b}
const half=new Uint16Array(heights.length);for(let i=0;i<half.length;i++)half[i]=T.DataUtils.toHalfFloat(heights[i]);
const tH=new T.DataTexture(half,HW,HH,T.RedFormat,T.HalfFloatType);tH.minFilter=tH.magFilter=T.LinearFilter;tH.needsUpdate=true;
const tex=i=>{const t=new T.Texture(i);t.flipY=false;t.colorSpace=T.NoColorSpace;t.anisotropy=soft?1:8;t.generateMipmaps=true;t.minFilter=T.LinearMipmapLinearFilter;t.needsUpdate=true;return t};
const tN=tex(ni),tA=tex(ai);
const tR=(()=>{const n=256,d=new Uint8Array(n*n*4);let s=7;for(let i=0;i<d.length;i++){s=(s*1103515245+12345)&0x7fffffff;d[i]=s>>16&255}const t=new T.DataTexture(d,n,n);t.wrapS=t.wrapT=T.RepeatWrapping;t.minFilter=t.magFilter=T.LinearFilter;t.needsUpdate=true;return t})();

/* light pools under the marks, and the likely zone, are painted on small canvases and laid over the land */
const mk=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return c};
const gc=mk(974,596),gx=gc.getContext('2d'),tG=new T.CanvasTexture(gc);tG.flipY=false;tG.colorSpace=T.NoColorSpace;tG.generateMipmaps=false;tG.minFilter=T.LinearFilter;
const zc=mk(974,596),zx=zc.getContext('2d');zx.scale(974/W,596/H);zx.filter='blur(5px)';zx.fillStyle='#fff';const zonePath=document.querySelector('#zone path');zx.fill(new Path2D(zonePath.getAttribute('d')));
const tZ=new T.CanvasTexture(zc);tZ.flipY=false;tZ.colorSpace=T.NoColorSpace;tZ.generateMipmaps=false;tZ.minFilter=T.LinearFilter;

const U={tH:{value:tH},tN:{value:tN},tA:{value:tA},tR:{value:tR},tG:{value:tG},tZ:{value:tZ},tS:{value:null},uT:{value:0},uSun:{value:new T.Vector3(0,1,0)},uSunC:{value:new T.Vector3(1,1,1)},
 uAmb:{value:new T.Vector3()},uHor:{value:new T.Vector3()},uZen:{value:new T.Vector3()},uD:{value:1000},uPx:{value:1},uZone:{value:1},uRoad:{value:0},uDpr:{value:1},uTan:{value:.4},uCloud:{value:1}};
const COMMON=`
#define SIZE vec2(${W}.,${H}.)
uniform sampler2D tH,tN,tA,tR,tG,tZ,tS;uniform float uT,uD,uPx,uZone,uRoad,uDpr,uCloud;uniform vec3 uSun,uSunC,uAmb,uHor,uZen;
float ns(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return texture2D(tR,(i+f+.5)/256.).r;}
float fbm(vec2 p){float a=.5,s=0.;for(int i=0;i<5;i++){s+=a*ns(p);p=mat2(1.6,1.2,-1.2,1.6)*p+7.3;a*=.5;}return s;}
vec3 skyc(vec3 d){float y=max(d.y,0.),g=max(dot(normalize(vec3(d.x,max(d.y,.0),d.z)),uSun),0.);vec3 c=mix(uHor,uZen,1.-exp(-y*3.4));return c+uSunC*(.035*pow(g,5.)+.10*pow(g,48.));}
vec3 haze(vec3 c,vec3 p){vec3 v=p-cameraPosition;float d=length(v);float f=1.-exp(-max(d-uD*.72,0.)/uD*.27);vec3 a=skyc(vec3(v.x,abs(v.y)*.06,v.z)/d);vec3 t=exp(-vec3(.55,.80,1.25)*f*1.9);return c*t+a*(1.-t)*.92;}
float cshade(vec2 p){return 1.-.16*uCloud*smoothstep(.50,.72,fbm(p*.0031+vec2(uT*.006,uT*.002)));}
`;
const mat=(vs,fs,o={})=>new T.ShaderMaterial({uniforms:{...U,...(o.u||{})},vertexShader:COMMON+vs,fragmentShader:COMMON+fs,transparent:!!o.t,blending:o.add?T.AdditiveBlending:T.NormalBlending,depthWrite:!o.t,depthTest:o.dt!==false,side:T.DoubleSide,toneMapped:false});
const scene=new T.Scene(),cam=new T.PerspectiveCamera(FOV,1,10,30000);
const add=(g,m,ord=0)=>{const q=new T.Mesh(g,m);q.frustumCulled=false;q.renderOrder=ord;scene.add(q);return q};

/* sky */
add(new T.SphereGeometry(20000,48,24),mat(`varying vec3 d;void main(){d=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position+cameraPosition,1.);}`,
`varying vec3 d;void main(){vec3 n=normalize(d),c=skyc(n);vec2 q=vec2(atan(n.x,n.z)*160.,n.y*210.);vec2 i=floor(q);vec4 r=texture2D(tR,(i+.5)/256.);float s=step(.972,r.r)*smoothstep(.36,.0,length(fract(q)-.5+(r.gb-.5)*.4))*smoothstep(.02,.22,n.y);
c+=s*(.35+.65*sin(uT*(.6+r.a*2.)+r.g*30.)*.5+.3)*vec3(.8,.9,1.)*(1.-smoothstep(.05,.22,uSun.y));gl_FragColor=vec4(c,1.);}`),-10).material.depthWrite=false;

/* land and water */
const seg=soft?[324,198]:LITE?[649,397]:[1623,994];
add(new T.PlaneGeometry(1,1,...seg),mat(`varying vec2 q;varying vec3 p;void main(){q=vec2(position.x+.5,.5-position.y);p=vec3(q.x*SIZE.x,texture2D(tH,q).r,q.y*SIZE.y);gl_Position=projectionMatrix*viewMatrix*vec4(p,1.);}`,
`varying vec2 q;varying vec3 p;void main(){
vec3 alb=pow(texture2D(tA,q).rgb,vec3(2.2));float bw=dot(alb,vec3(.3,.59,.11));float snow=smoothstep(.16,.42,min(alb.r,alb.b))*smoothstep(8.,16.,p.y);alb=mix(mix(vec3(bw),alb,.86)*vec3(1.16,1.,.74),vec3(bw)*vec3(1.22,1.28,1.38),snow);alb=1.-exp(-alb*1.55);vec3 nm=texture2D(tN,q).rgb;vec2 s=nm.rg*2.-1.;float near=smoothstep(1500.,350.,uD);
float g1=ns(p.xz*2.3),g2=ns(p.xz*6.1+9.);s+=(vec2(g1,g2)-.5)*.22*near*(1.-smoothstep(.2,.6,nm.b));vec3 N=normalize(vec3(s.x,sqrt(max(.03,1.-dot(s,s))),s.y));alb*=1.+(g1*.6+g2*.4-.5)*.42*near;
vec3 V=normalize(cameraPosition-p);float wat=smoothstep(.35,.8,nm.b);vec2 so=texture2D(tS,q).rg;float sh=so.r*cshade(p.xz),ao=so.g;
float ndl=max(dot(N,uSun),0.);vec3 c=alb*(uSunC*ndl*sh+uAmb*(.40+.60*N.y)*ao+uSunC*alb*.10*ao);
float w0=ns(p.xz*.9+uT*.25)*.5+ns(p.xz*2.1-uT*.2)*.5,w1=ns(p.xz*.021+uT*.02);vec3 WN=normalize(vec3((w0-.5)*.05,1.,(ns(p.xz*1.1+40.-uT*.22)-.5)*.05));
float F=.02+.98*pow(1.-max(dot(WN,V),0.),5.);vec3 R=reflect(-V,WN);R.y=abs(R.y);float sr=max(dot(R,uSun),0.);
vec3 wc=alb*(uAmb*.8+uSunC*.34*sh)*(1.-F)+skyc(R)*F*(.80+.25*w1)+uSunC*sh*(pow(sr,420.)*1.6+pow(sr,38.)*.10*(.6+.8*w1));
c=mix(c,wc,wat);
float z=texture2D(tZ,q).r;c*=mix(1.,mix(.66,1.14,z),uZone);
vec3 g=pow(texture2D(tG,q).rgb,vec3(1.6));float al=dot(alb,vec3(.3,.59,.11));c+=g*(al*1.5+.035)*(.35+.65*max(ndl*so.r,.45*N.y))*ao*(1.-wat*.5);
float mist=exp(-max(p.y,0.)*.45)*smoothstep(.45,.85,fbm(p.xz*.0062-vec2(uT*.004,0.)))*(1.-wat*.6)*(1.-smoothstep(.15,.5,uSun.y)*.75);c=mix(c,uHor*.75+uSunC*.06,mist*.34*uCloud);
gl_FragColor=vec4(haze(c,p),1.);}`));

/* a sea of cloud that hides the edge of the map */
const NL=soft?2:LITE?4:9;for(let L=0;L<NL;L++)add(new T.PlaneGeometry(1,1),mat(`uniform float uL;varying vec3 p;void main(){p=vec3(position.x*26000.+SIZE.x*.5,uL*70.+5.,-position.y*26000.+SIZE.y*.5);gl_Position=projectionMatrix*viewMatrix*vec4(p,1.);}`,
`uniform float uL;varying vec3 p;void main(){vec2 b=min(p.xz,SIZE-p.xz);float e=min(b.x,b.y);if(e>420.)discard;vec2 q=p.xz*.0031+vec2(uT*.0050,uT*.0018);
float big=ns(q*.42+11.),n=fbm(q);float cov=max(smoothstep(190.,-110.,e+(big-.5)*280.+(n-.5)*330.)*smoothstep(410.,260.,e),smoothstep(150.,30.,e+(n-.5)*300.+(big-.5)*190.));float den=cov*(.62+.50*big)+(n-.5)*1.15-smoothstep(230.,400.,e)*.8;float th=.16+uL*.62;float a=smoothstep(th,th+.13+.10*uL,den);if(a<.004)discard;
float k=fbm(q+uSun.xz*.085),up=clamp((den-th)*1.7,0.,1.);float l=clamp(.34+(n-k)*4.2+uL*.50-up*.34,0.,1.);l*=mix(1.,.55+.45*smoothstep(.0,.5,uL),.8);
vec3 c=uAmb*(.42+.35*uL)+uSunC*(.03+.25*l);c*=.93+.14*ns(q*9.);gl_FragColor=vec4(haze(c,p),a*.96);}`,{t:1,u:{uL:{value:NL>1?L/(NL-1):0}}}),2+L);

/* dotted light along the zone's outline and the old roads */
function dots(el,gap,uni,col,size){const n=Math.floor(el.getTotalLength()/gap),P=new Float32Array(n*3),I=new Float32Array(n);for(let i=0;i<n;i++){const a=el.getPointAtLength(i*gap);P.set([a.x,hAt(a.x,a.y)+2.2,a.y],i*3);I[i]=i}
 const g=new T.BufferGeometry();g.setAttribute('position',new T.BufferAttribute(P,3));g.setAttribute('i',new T.BufferAttribute(I,1));
 const m=new T.Points(g,mat(`attribute float i;varying float f;void main(){float w=fract(i*${(1/70).toFixed(5)}-uT*.16);f=(.42+1.9*pow(w,9.))*${uni};gl_Position=projectionMatrix*viewMatrix*vec4(position,1.);gl_PointSize=(${size.toFixed(1)}+2.4*pow(w,9.))*uDpr;}`,
 `varying float f;void main(){float r=length(gl_PointCoord-.5)*2.;float a=smoothstep(1.,.15,r)*f;if(a<.01)discard;gl_FragColor=vec4(vec3(${col})*a,a);}`,{t:1,add:1}));m.frustumCulled=false;m.renderOrder=12;scene.add(m)}
dots(zonePath,13,'uZone','1.7,1.45,.95',5.2);dots(document.querySelector('#roads'),9,'uRoad','.95,.97,1.',3.2);

/* a beam and a slow ring at every mark */
const M=D.filter(d=>d.x!=null),COL={both:[.62,.95,1],x:[.2,.8,1],s:[.2,.8,1],m:[1,.58,.12],p:[1,.36,.62],f:[.5,1,.28]};
const ig=(rows)=>{const g=new T.InstancedBufferGeometry(),q=new T.PlaneGeometry(1,1);g.index=q.index;g.setAttribute('position',q.attributes.position);g.instanceCount=M.length;
 g.setAttribute('b',new T.InstancedBufferAttribute(new Float32Array(M.flatMap(d=>[d.x,hAt(d.x,d.y),d.y])),3));g.setAttribute('c',new T.InstancedBufferAttribute(new Float32Array(M.flatMap(d=>COL[d.k])),3));g.setAttribute('o2',new T.InstancedBufferAttribute(new Float32Array(M.flatMap(d=>[d.ox||0,d.oy||0])),2));g.setAttribute('a',rows);return g};
const aA=new T.InstancedBufferAttribute(new Float32Array(M.length*2),2);aA.setUsage(T.DynamicDrawUsage);
add(ig(aA),mat(`attribute vec3 b,c;attribute vec2 a,o2;varying vec2 q;varying vec3 k;varying float o;void main(){vec3 b=b+vec3(o2.x,0.,o2.y)*uPx;q=position.xy+vec2(0.,.5);k=c;o=a.x*(1.+a.y);vec3 r=normalize(cross(vec3(0.,1.,0.),cameraPosition-b));
 vec3 p=b+r*q.x*uPx*18.+vec3(0.,q.y*uPx*${LIFT}.*a.x,0.);gl_Position=projectionMatrix*viewMatrix*vec4(p,1.);}`,
`varying vec2 q;varying vec3 k;varying float o;void main(){float x=abs(q.x)*2.;float w=exp(-x*x*120.)*1.5+exp(-x*x*9.)*.20*(1.-x);float y=.55+.45*(1.-q.y)+.8*exp(-pow((fract(uT*.33+k.r)-q.y)*9.,2.));gl_FragColor=vec4(k*w*y*o,1.);}`,{t:1,add:1}),13);
add(ig(aA),mat(`attribute vec3 b,c;attribute vec2 a,o2;varying vec2 q;varying vec3 k;varying float o,j;void main(){vec3 b=b+vec3(o2.x,0.,o2.y)*uPx;q=position.xy*2.;k=c;o=a.x*(1.+a.y);j=fract(b.x*.137);vec3 p=b+vec3(q.x,0.,q.y)*uPx*30.+vec3(0.,1.5,0.);gl_Position=projectionMatrix*viewMatrix*vec4(p,1.);}`,
`varying vec2 q;varying vec3 k;varying float o,j;void main(){float r=length(q),t=fract(uT*.22+j);float g=smoothstep(.055,.0,abs(r-t*.95))*(1.-t)*.8+exp(-r*r*70.)*1.5+exp(-r*r*7.)*.12;gl_FragColor=vec4(k*g*o*step(r,1.),1.);}`,{t:1,add:1,dt:false}),12);

/* full-screen passes: mountain shadows, bloom, final picture */
const fsq=new T.Mesh(new T.PlaneGeometry(2,2)),fsc=new T.Scene(),fcam=new T.Camera();fsq.frustumCulled=false;fsc.add(fsq);
const pass=(fs,u)=>new T.ShaderMaterial({uniforms:u,vertexShader:`varying vec2 q;void main(){q=uv;gl_Position=vec4(position.xy,0.,1.);}`,fragmentShader:'varying vec2 q;'+fs,depthTest:false,depthWrite:false,toneMapped:false});
const run=(m,rt)=>{fsq.material=m;renderer.setRenderTarget(rt);renderer.render(fsc,fcam)};
const rtS=new T.WebGLRenderTarget(soft?974:HW,soft?596:HH,{depthBuffer:false});U.tS.value=rtS.texture;
const shadow=pass(`uniform sampler2D tH;uniform vec3 uSun;const vec2 S=vec2(${W}.,${H}.);void main(){float h=texture2D(tH,q).r,s=1.;vec2 d=normalize(uSun.xz)/S;float t=uSun.y/length(uSun.xz);
for(int i=1;i<${soft?28:72};i++){float f=float(i)${soft?'*2.5':''},r=f*.55+f*f*.024;s=min(s,1.-smoothstep(-.02*r,.035*r+.25,texture2D(tH,q+d*r).r-h-.25-r*t));}
float a=0.;for(int i=0;i<10;i++){float g=float(i)*.6283;vec2 e=vec2(cos(g),sin(g))/S;float m=0.;for(int j=1;j<5;j++){float r=float(j*j)*2.3;m=max(m,(texture2D(tH,q+e*r).r-h)/r);}a+=m/sqrt(1.+m*m);}
gl_FragColor=vec4(s,clamp(1.-a*.16,0.,1.),0.,1.);}`,{tH:U.tH,uSun:U.uSun});
let rt,chain=[];const hf={type:T.HalfFloatType,depthBuffer:false};
const down=pass(`uniform sampler2D t;uniform vec2 p;uniform float th;void main(){vec3 c=vec3(0.);for(int i=0;i<4;i++){vec2 o=vec2(i==0||i==3?-1.:1.,i<2?-1.:1.);vec3 s=min(texture2D(t,q+o*p).rgb,vec3(12.));c+=s*(th>0.?smoothstep(th,th+.9,max(s.r,max(s.g,s.b))):1.);}gl_FragColor=vec4(c*.25,1.);}`,{t:{value:null},p:{value:new T.Vector2},th:{value:0}});
const up=pass(`uniform sampler2D t;uniform vec2 p;void main(){vec3 c=texture2D(t,q).rgb*4.;for(int i=0;i<4;i++){float a=float(i)*1.5708;vec2 e=vec2(cos(a),sin(a));c+=texture2D(t,q+e*p).rgb*2.+texture2D(t,q+(e+vec2(-e.y,e.x))*p).rgb;}gl_FragColor=vec4(c/16.,1.);}`,{t:{value:null},p:{value:new T.Vector2}});up.blending=T.AdditiveBlending;up.transparent=true;
const fin=pass(`uniform sampler2D t,b;uniform float e,uT;uniform vec2 r;vec3 aces(vec3 x){return clamp(x*(2.51*x+.03)/(x*(2.43*x+.59)+.14),0.,1.);}void main(){vec3 c=texture2D(t,q).rgb+texture2D(b,q).rgb*.075;vec2 v=q-.5;c*=e*(1.-dot(v,v)*.34);c=aces(c);float l=dot(c,vec3(.3,.59,.11));c=mix(vec3(l),c,1.06);c=pow(c,vec3(1./2.2));c+=(fract(sin(dot(q*r,vec2(12.99,78.23))+uT)*43758.5)-.5)*.010;gl_FragColor=vec4(c,1.);}`,{t:{value:null},b:{value:null},e:{value:1},uT:U.uT,r:{value:new T.Vector2}});

/* sun: 0 is dawn in the north-east, 1 is dusk in the north-west */
let day=.86;function sun(t){const a=(60+245*t)*Math.PI/180,alt=(5+47*Math.sin(Math.PI*t))*Math.PI/180,w=sm(.08,.6,Math.sin(alt)),i=lerp(1.9,2.35,sm(.08,.45,Math.sin(alt)));U.uSun.value.set(Math.sin(a)*Math.cos(alt),Math.sin(alt),-Math.cos(a)*Math.cos(alt));
 U.uSunC.value.set(i,lerp(.58,.945,w)*i,lerp(.30,.86,w)*i);U.uAmb.value.set(lerp(.20,.20,w),lerp(.23,.26,w),lerp(.33,.36,w));U.uHor.value.set(lerp(.52,.30,w),lerp(.34,.40,w),lerp(.27,.54,w));U.uZen.value.set(lerp(.07,.075,w),lerp(.12,.19,w),lerp(.27,.47,w));run(shadow,rtS)}

/* camera: the page's v, plus a heading, a tilt and the free spot on screen that the view centres on */
const C={az:0,off:0,px:0,py:0,ex:1};let pr=Math.min(devicePixelRatio||1,soft?.6:LITE?1.5:1.75),cw=0,ch=0,moved=0;
const tilt=()=>cl(lerp(.74,1.02,sm(-1.05,.75,Math.log(v.k)))+C.off,.015,1.3);
function size(){const w=mapEl.clientWidth,h=mapEl.clientHeight;if(!w||!h)return;cw=w;ch=h;renderer.setPixelRatio(pr);renderer.setSize(w,h,false);const x=Math.max(2,Math.round(w*pr)),y=Math.max(2,Math.round(h*pr));rt?.dispose();chain.forEach(c=>c.dispose());
 rt=new T.WebGLRenderTarget(x,y,{type:T.HalfFloatType,samples:soft?0:LITE?2:4});chain=[];for(let i=1;i<=6&&(y>>i)>4;i++)chain.push(new T.WebGLRenderTarget(Math.max(1,x>>i),Math.max(1,y>>i),hf));fin.uniforms.r.value.set(x,y);U.uDpr.value=pr}
const tx=()=>(C.px-v.x)/v.k,ty=()=>(C.py-v.y)/v.k,setT=(x,y)=>{v.x=C.px-x*v.k;v.y=C.py-y*v.k};
const VP=new T.Matrix4(),P3=new T.Vector3(),RAY=new T.Vector3();
function look(){if(mapEl.clientWidth!=cw||mapEl.clientHeight!=ch)size();const X=tx(),Y=ty(),t=tilt(),d=ch/(2*v.k*TAN);cam.aspect=cw/ch;cam.setViewOffset(cw,ch,cw/2-C.px,ch/2-C.py,cw,ch);
 cam.position.set(X+d*Math.sin(t)*Math.sin(C.az),d*Math.cos(t),Y+d*Math.sin(t)*Math.cos(C.az));cam.near=d*.12;cam.far=Math.max(30000,d*9);cam.lookAt(X,0,Y);cam.updateProjectionMatrix();cam.updateMatrixWorld();VP.multiplyMatrices(cam.projectionMatrix,cam.matrixWorldInverse);U.uD.value=d;U.uPx.value=1/v.k;moved=performance.now()}
function ground(x,y){RAY.set(x/cw*2-1,1-y/ch*2,.5).unproject(cam).sub(cam.position).normalize();const s=RAY.y<-.06?-cam.position.y/RAY.y:cam.position.y/.06;return[cam.position.x+RAY.x*s,cam.position.z+RAY.z*s]}

/* take over the page's drawing functions */
const base=draw;let zq=0,zp=[0,0];
clamp=function(){v.k=cl(v.k,.24,3.8);setT(cl(tx(),120,W-120),cl(ty(),80,H-40))};
PR=(x,y,up)=>{P3.set(x,hAt(x,y)+(up?LIFT/v.k:0),y).applyMatrix4(VP);const s=VP.elements,w=s[3]*x+s[7]*(hAt(x,y))+s[11]*y+s[15];return w>0?[(P3.x+1)*cw/2,(1-P3.y)*ch/2]:[-9999,-9999]};
draw=function(){clamp();look();base()};
PAN=(o,n)=>{const a=ground(...o),b=ground(...n);v.x+=(b[0]-a[0])*v.k;v.y+=(b[1]-a[1])*v.k;draw()};
const zoomNow=(x,y,f)=>{const g=ground(x,y),X=tx(),Y=ty();v.k=cl(v.k*f,.24,3.8);setT(X,Y);look();const n=ground(x,y);setT(X+g[0]-n[0],Y+g[1]-n[1]);draw()};
zoomAt=function(x,y,f){cancelAnimationFrame(anim);if(still())return zoomNow(x,y,f);zq=cl(zq+Math.log(f),-1.6,1.6);zp=[x,y]};
const HEAD=[0,-.16,-.26,.10,.20,-.22,.16,-.30,0,-.12,.12,.24];
fly=function(cx,cy,k){cancelAnimationFrame(anim);if(cx==2140&&cy==1080){cx=2030;cy=1190;k*=.92}zq=0;const w=mapEl.clientWidth,h=mapEl.clientHeight,small=SMALL();
 const ox=small?spot(w,h)[0]:(336+(card.hidden?w:w-408))/2,oy=small?spot(w,h)[1]:tour.hidden?h/2:Math.max(120,(h-tour.offsetHeight)/2+14);
 const a={X:tx(),Y:ty(),l:Math.log(v.k),px:C.px,py:C.py,az:C.az,off:C.off},b={X:cx,Y:cy,l:Math.log(cl(k,.24,3.8)),px:ox,py:oy,az:step>=0?HEAD[step%HEAD.length]:0,off:step>=0||!card.hidden?.06:0};
 const set=e=>{const q=n=>a[n]+(b[n]-a[n])*e;v.k=Math.exp(q('l')-Math.sin(Math.PI*e)*dip);C.px=q('px');C.py=q('py');C.az=q('az');C.off=q('off');setT(q('X'),q('Y'));draw()};
 const dist=Math.hypot(b.X-a.X,b.Y-a.Y)*Math.exp(Math.min(a.l,b.l)),dip=Math.min(.42,dist/2600);if(still()){set(1);return}
 const dur=intro?3600:cl(700+dist*.9,750,1700),t0=performance.now();intro=0;(function f(t){const p=cl((t-t0)/dur,0,1),e=p<.5?4*p*p*p:1-(-2*p+2)**3/2;set(e);if(p<1)anim=requestAnimationFrame(f)})(t0)};
let intro=0;

/* right-drag, or Ctrl and drag, turns and tilts the view */
let rot=null;mapEl.addEventListener('contextmenu',e=>e.preventDefault());
mapEl.addEventListener('pointerdown',e=>{if(e.button!=2&&!e.ctrlKey||e.target.closest('.pin'))return;e.stopImmediatePropagation();cancelAnimationFrame(anim);rot=[e.pointerId,e.clientX,e.clientY];mapEl.setPointerCapture(e.pointerId)},true);
mapEl.addEventListener('pointermove',e=>{if(!rot||e.pointerId!=rot[0])return;e.stopImmediatePropagation();C.az-=(e.clientX-rot[1])*.005;C.off=cl(C.off-(e.clientY-rot[2])*.004,-1.1,.75);rot[1]=e.clientX;rot[2]=e.clientY;draw()},true);
for(const n of['pointerup','pointercancel'])mapEl.addEventListener(n,e=>{if(rot&&e.pointerId==rot[0])rot=null},true);

/* extra controls */
const zoom=document.querySelector('#zoom'),btn=(l,h,f)=>{const b=document.createElement('button');b.setAttribute('aria-label',l);b.title=l;b.innerHTML=h;b.onclick=f;zoom.append(b);return b};
const glide=(az,off)=>{cancelAnimationFrame(anim);const a=[C.az,C.off],t0=performance.now();if(still()){C.az=az;C.off=off;return draw()}(function f(t){const p=cl((t-t0)/700,0,1),e=1-(1-p)**3;C.az=lerp(a[0],az,e);C.off=lerp(a[1],off,e);draw();if(p<1)anim=requestAnimationFrame(f)})(t0)};
const north=btn('Face north','<svg viewBox="-12 -12 24 24" width="24" height="24" style="display:block;margin:auto"><path d="M0-10 5 0H-5Z" fill="#ff8a65"/><path d="M0 10 5 0H-5Z" fill="#cfd8dc"/></svg>',()=>glide(0,C.off<-.4?-2:0));
const flat=btn('Switch between tilted and straight-down view','<span style="font-size:15px;font-weight:700">2D</span>',()=>glide(0,C.off<-.4?0:-1.1));
const lt=document.createElement('div');lt.className='time';lt.innerHTML='<label for="sun"><span>Sunlight</span><output id="so"></output></label><input id="sun" type="range" min="0" max="1" step=".01">'+(LITE?'':'<small>Drag to move. Right-drag to turn and tilt.</small>')+'';
document.querySelector('#yr').closest('.time').after(lt);const sl=lt.querySelector('input'),so=lt.querySelector('output');sl.value=day;
const name=t=>t<.18?'dawn':t<.4?'morning':t<.62?'midday':t<.84?'afternoon':'dusk';so.textContent=name(day);sl.oninput=()=>{day=+sl.value;so.textContent=name(day);sunA=null;sun(day)};let sunA=null;

const A=M.map(()=>0),G=M.map(()=>0);let glowDirty=1;
function marks(dt){let ch=0;M.forEach((d,i)=>{const t=vis(d)?1:0,s=still()?1:1-Math.exp(-dt*6);if(Math.abs(t-A[i])>.004){A[i]=lerp(A[i],t,s);ch=1}else A[i]=t;const h=d===sel||d.el.matches(':hover')?1:0;G[i]=lerp(G[i],h,s);aA.setXY(i,A[i],G[i])});aA.needsUpdate=true;
 if(ch||glowDirty){glowDirty=0;gx.globalCompositeOperation='source-over';gx.fillStyle='#000';gx.fillRect(0,0,974,596);gx.globalCompositeOperation='lighter';M.forEach((d,i)=>{if(A[i]<.01)return;const p=d.k=='p'||d.k=='f',r=p?30:74,x=d.x/4,y=d.y/4,g=gx.createRadialGradient(x,y,0,x,y,r),c=COL[d.k].map(n=>Math.round(n*255)).join(),o=(p?.40:.46)*A[i];g.addColorStop(0,`rgba(${c},${o})`);g.addColorStop(.45,`rgba(${c},${o*.42})`);g.addColorStop(1,`rgba(${c},0)`);gx.fillStyle=g;gx.fillRect(x-r,y-r,2*r,2*r)});tG.needsUpdate=true}
 const s=still()?1:1-Math.exp(-dt*5);U.uZone.value=lerp(U.uZone.value,on.zone?1:0,s);U.uRoad.value=lerp(U.uRoad.value,on.roads?1:0,s)}

function render(){renderer.setRenderTarget(rt);renderer.clear();renderer.render(scene,cam);let src=rt;chain.forEach((c,i)=>{down.uniforms.t.value=src.texture;down.uniforms.p.value.set(.5/src.width,.5/src.height).multiplyScalar(i?1:1);down.uniforms.th.value=i?0:1.0;run(down,c);src=c});
 for(let i=chain.length-1;i>0;i--){up.uniforms.t.value=chain[i].texture;up.uniforms.p.value.set(1/chain[i].width,1/chain[i].height);run(up,chain[i-1])}fin.uniforms.t.value=rt.texture;fin.uniforms.b.value=chain[0].texture;fin.uniforms.e.value=C.ex*1.0;run(fin,null)}

let last=0,acc=[],dead=0,raf=0;const stats=window.MAP3D={ms:0,soft,C,render,look,scene,renderer,T,get rt(){return rt},get chain(){return chain},get pr(){return pr},U};
function loop(t){if(dead)return;raf=requestAnimationFrame(loop);const calm=t-moved>1500&&!zq&&!sunA;if(calm&&t-last<30)return;const raw=t-last,dt=Math.min(.1,raw/1000);last=t;U.uT.value+=still()?0:dt;
 if(zq){const s=Math.abs(zq)<.004?zq:zq*(1-Math.exp(-dt*11));zq-=s;zoomNow(...zp,Math.exp(s))}
 if(sunA){const p=cl((t-sunA)/3800,0,1);sun(lerp(.985,day,1-(1-p)**2));C.ex=lerp(.12,1,sm(0,.45,p));if(p>=1)sunA=null}
 marks(dt);render();
 if(!calm&&raw<400){acc.push(raw);if(acc.length>=45){acc.sort((a,b)=>a-b);stats.ms=acc[22];acc=[];if(stats.ms>25&&pr>.55){pr=Math.max(.5,pr*.82);size()}}}}
document.addEventListener('visibilitychange',()=>{last=performance.now()});
canvas.addEventListener('webglcontextlost',()=>{dead=1;location.replace(location.pathname+'?flat')});

/* switch over */
mapEl.insertBefore(canvas,pinsEl);C.px=mapEl.clientWidth/2;C.py=mapEl.clientHeight/2;
{const w=mapEl.clientWidth,h=mapEl.clientHeight,X=(w/2-v.x)/v.k,Y=(h/2-v.y)/v.k;setT(X,Y)}
size();sun(day);document.body.classList.add('gl3');stageEl.style.display='none';
const h0=location.hash.slice(1);
if(!h0&&!still()&&!LITE&&sel==null&&step<0){v.k*=.62;C.off=.32;C.az=-.5;setT(2300,1500);draw();intro=1;C.ex=.12;sunA=performance.now();home()}
else if(step>=0)go(step);else if(sel)fly(sel.x,sel.y,Math.max(v.k,.75));else{home()}
draw();marks(1);render();requestAnimationFrame(loop);canvas.classList.add('in');
if(h0=='test3')boot('test');
