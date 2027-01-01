// Draws the globe: night land, mist over what nobody here has searched, one light for each dated message, and letters in flight.
window.GL=(()=>{
const TAU=Math.PI*2,D=Math.PI/180;
const dir=(la,lo)=>[Math.cos(la*D)*Math.sin(lo*D),Math.sin(la*D),Math.cos(la*D)*Math.cos(lo*D)];
const sub=(a,b)=>a.map((x,i)=>x-b[i]),add=(a,b,k=1)=>a.map((x,i)=>x+b[i]*k),dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],crs=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],nrm=a=>{const l=Math.hypot(...a)||1;return a.map(x=>x/l)};
const V0=`#version 300 es
out vec2 q;void main(){q=vec2(gl_VertexID&1,gl_VertexID>>1)*4.-1.;gl_Position=vec4(q,1.,1.);}`;
const HEAD=`#version 300 es
precision highp float;precision highp int;precision highp sampler2D;precision highp sampler3D;
float h1(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
const float PI=3.14159265;
vec2 ll(vec3 p){return vec2(atan(p.x,p.z)/(2.*PI)+.5,.5-asin(clamp(p.y,-1.,1.))/PI);}
`;
// what is known where, at the year shown: R searched, G found, B only described
const KNOW=HEAD+`in vec2 q;out vec4 o;uniform sampler2D uC;uniform int uN;uniform sampler3D uNo;
void main(){vec2 u=q*.5+.5;float lo=(u.x-.5)*2.*PI,la=(.5-u.y)*PI;vec3 p=vec3(cos(la)*sin(lo),sin(la),cos(la)*cos(lo));float n=texture(uNo,p*1.3+.2).r*.65+texture(uNo,p*3.7).r*.35-.5;vec3 k=vec3(0);
 for(int i=0;i<uN;i++){vec4 c=texelFetch(uC,ivec2(i,0),0);float a=acos(clamp(dot(p,c.xyz),-1.,1.))/c.w*(1.+n*.75);float s=1.-smoothstep(.68,1.14,a);k=max(k,s*texelFetch(uC,ivec2(i,1),0).rgb);}
 o=vec4(k,1);}`;
const EARTH=HEAD+`in vec2 q;out vec4 o;uniform vec3 uEye,uSun;uniform mat3 uB;uniform vec2 uT,uOff;uniform float uPx,uTime,uFog,uTexW,uSelA,uKnow;uniform vec4 uSel;uniform sampler2D uEarth,uK;uniform sampler3D uNo;uniform int uSteps;
vec3 stars(vec3 d){vec3 c=vec3(.0035,.005,.013);float m=texture(uNo,d*.55).r*texture(uNo,d*1.7+.3).r;float band=exp(-pow(dot(d,normalize(vec3(.35,.8,-.45)))*2.6,2.));c+=vec3(.060,.045,.085)*band*(m*3.)+vec3(.012,.018,.045)*m;
 vec2 s=ll(d)*vec2(2.,1.);for(int k=0;k<2;k++){float z=k==0?75.:170.;vec2 g=s*z,i=floor(g),f=fract(g)-.5;float h=h1(i+float(k)*7.),r=length((f-(vec2(h1(i+3.1),h1(i+8.7))-.5)*.7)*vec2(max(.25,cos((s.y-.5)*PI)),1.));c+=mix(vec3(1.,.85,.65),vec3(.7,.82,1.),h1(i+5.))*step(.80-band*.12,h)*exp(-r*r*(k==0?700.:330.))*(.65+.35*sin(uTime*(.5+h*2.)+h*60.))*(k==0?1.:.5);}return c;}
float sd(vec2 u,float l){float s=(textureLod(uEarth,u,l).r-.502)*2.;return sign(s)*s*s*4.22;}
void main(){vec3 rd=normalize(uB*vec3((q-uOff)*uT,-1.));float b=dot(uEye,rd),cc=dot(uEye,uEye)-1.,h=b*b-cc;float near=sqrt(max(0.,dot(uEye,uEye)-b*b));
 vec3 c;if(h<0.||b>0.){c=stars(rd);float g=max(near-1.,0.);if(b<0.){vec3 w=normalize(uEye-b*rd);float l=.12+.88*smoothstep(-.6,.95,dot(w,uSun));c+=(vec3(.085,.16,.40)*exp(-g*30.)*.75+vec3(.42,.62,1.)*exp(-g*150.)*.34+vec3(.05,.05,.13)*exp(-g*6.)*.45)*l;}o=vec4(c,1);return;}
 float t=-b-sqrt(h);vec3 p=uEye+rd*t,V=-rd;float mu=dot(p,V),fp=t*uPx;vec2 u=ll(p);float lod=max(0.,log2(fp/sqrt(max(mu,.08))*uTexW/(2.*PI))-.35);
 vec3 tx=textureLod(uEarth,u,lod).rgb;float s=sd(u,lod),deg=fp*57.3/max(mu,.15);vec3 k=textureLod(uK,u,0.).rgb;k=mix(vec3(1,0,0),k,uKnow);
 float land=smoothstep(-deg,deg,s),n=texture(uNo,p*3.1).r,n2=texture(uNo,p*11.).r,n3=texture(uNo,p*37.).r,rel=n*.5+n2*.3+n3*.2;
 // water with the ripples of an engraved chart
 vec3 sea=mix(vec3(.006,.013,.034),vec3(.010,.022,.052),n);float w=-s;float rip=0.;for(int i=0;i<4;i++){float r=.16+float(i)*.30+float(i*i)*.06;rip+=(1.-smoothstep(deg*.5,deg*1.5+.012,abs(w-r)))*(.55-.12*float(i));}sea+=vec3(.060,.110,.200)*rip*min(1.,.05/deg*2.)+vec3(.015,.030,.065)*exp(-max(w,0.)*1.1);
 float la=(.5-u.y)*180.,lo=u.x*360.;vec2 gr=abs(fract(vec2(lo,la)/15.+.5)-.5)*15.*vec2(max(.05,cos(la*PI/180.)),1.);sea+=vec3(.030,.055,.11)*(1.-smoothstep(deg*.5,deg*1.4,min(gr.x,gr.y)))*.6;
 vec3 vl=vec3(.030,.040,.070)*(.55+rel),kn=vec3(.060,.105,.145)*(.45+1.05*rel),fo=vec3(.235,.150,.062)*(.35+1.15*rel),de=vec3(.190,.070,.135)*(.4+1.1*rel);
 vec3 g=mix(vl,kn,k.r);g=mix(g,de,k.b*.9);g=mix(g,fo,k.g);g+=vec3(.10,.19,.27)*tx.g*.55*(.25+.75*k.r);g=mix(g,sea*1.6,tx.b);
 c=mix(sea,g,land);vec3 cl=mix(vec3(.16,.24,.40),mix(vec3(.34,.55,.74),vec3(1.,.66,.26),k.g),k.r);c+=cl*(1.-smoothstep(deg*.55,deg*1.6,abs(s)))*.55+cl*exp(-abs(s)*7.)*.055;
 if(uSelA>0.){float a=acos(clamp(dot(p,uSel.xyz),-1.,1.))*57.3-uSel.w*57.3;float an=atan(dot(p,normalize(cross(vec3(0,1,0),uSel.xyz))),dot(p,cross(uSel.xyz,normalize(cross(vec3(0,1,0),uSel.xyz)))));float ds=smoothstep(.15,.25,abs(fract(an*14.+uTime*.05)-.5));c+=vec3(1.,.9,.7)*(1.-smoothstep(deg*.8,deg*2.,abs(a)))*.75*uSelA*ds;c*=1.+uSelA*.25*(1.-smoothstep(-1.,1.,a));}
 float li=.62+.38*smoothstep(-.5,.9,dot(p,uSun));c*=li;
 // mist
 float ant=smoothstep(-62.,-56.,la),m=(1.-k.r)*smoothstep(-1.9,.5,s)*ant*uFog;if(m>.004){vec3 dr=vec3(uTime*.0035,uTime*.0012,-uTime*.0028);float al=0.;vec3 fc=vec3(0);float hi=.034;for(int i=0;i<uSteps;i++){float f=(float(i)+h1(gl_FragCoord.xy*.13))/float(uSteps);float r=1.+hi*(1.-f);float hh=dot(uEye,uEye)-r*r;float dd=b*b-hh;if(dd<0.)continue;vec3 x=uEye+rd*(-b-sqrt(dd));
   float d=texture(uNo,x*2.3+dr).r*.52+texture(uNo,x*6.1-dr*2.).r*.30+texture(uNo,x*17.+dr*3.).r*.18;float d2=texture(uNo,(x+uSun*.022)*2.3+dr).r*.52+texture(uNo,(x+uSun*.022)*6.1-dr*2.).r*.48;float top=1.-f*.45;float a=smoothstep(.40+.16*(1.-f),.74,d+m*.17)*m*(3.4/float(uSteps));float lt=clamp(.60+(d-d2)*4.6,.06,1.6)*top;vec3 col=mix(vec3(.030,.034,.072),vec3(.400,.400,.530),pow(lt*.78,1.5));fc+=(1.-al)*a*col;al+=(1.-al)*a;}
  c=c*(1.-al*.93)+fc*(.55+.5*li);}
 float fr=pow(1.-max(mu,0.),3.2);c+=vec3(.07,.14,.34)*fr*(.35+.65*smoothstep(-.7,.9,dot(p,uSun)));o=vec4(c,1);}`;
const VIS=`uniform mat4 uVP;uniform vec3 uEye;float vis(vec3 p){vec3 d=p-uEye;float t=clamp(-dot(uEye,d)/dot(d,d),0.,1.);return smoothstep(.992,1.0005,length(uEye+d*t));}
uniform float uYear,uWin;
// 1 at the year shown, a fading ember afterwards, nothing before
vec2 life(float y){float a=uYear-y;float on=smoothstep(-.6,.6,a+.5);return vec2(on,exp(-max(a,0.)/uWin));}
`;
const LV=`#version 300 es
precision highp float;layout(location=0)in vec3 a;layout(location=1)in vec4 m;uniform float uS,uTime,uUn,uRd,uHot,uDim,uEmb;${VIS}out vec3 k;flat out float un;
void main(){vec2 l=life(m.x);float v=vis(a*1.0006);gl_Position=uVP*vec4(a,1);bool open=m.y>1.5;float on=open?uUn:uRd;float tw=.82+.18*sin(uTime*(.7+m.z*1.6)+m.z*80.);float fl=exp(-max(uYear-m.x,0.)/(uWin*.14));
 float e=(uEmb+(1.-uEmb)*l.y)*l.x*v*on*tw*uDim;vec3 c=open?vec3(.38,.66,1.):vec3(1.,.66,.25);k=c*e*(1.+fl*2.2);float hot=abs(m.w-uHot)<.5?1.:0.;k=mix(k,vec3(1.6),hot*v);un=open?1.:0.;gl_PointSize=(uS*(.72+.55*l.y+fl*1.3)+hot*9.)*(m.y>.5&&!open?.95:1.);if(e<.004&&hot<.5)gl_Position=vec4(2,2,2,1);}`;
const LF=`#version 300 es
precision highp float;in vec3 k;flat in float un;out vec4 o;void main(){vec2 p=gl_PointCoord*2.-1.;float r=dot(p,p);if(r>1.)discard;o=vec4(k*(exp(-r*4.2)*.95+exp(-r*22.)*1.5-.014),1);}`;
const AV=`#version 300 es
precision highp float;layout(location=0)in vec3 a;layout(location=1)in vec3 b;layout(location=2)in vec3 m;uniform vec2 uRes;uniform float uPxl,uTime,uDim;${VIS}out float al,tt,sd;
vec3 at(float t){float w=acos(clamp(dot(a,b),-1.,1.));vec3 p=w<.0005?mix(a,b,t):(sin((1.-t)*w)*a+sin(t*w)*b)/sin(w);return normalize(p)*(1.001+sin(t*3.14159)*(.012+w*.15));}
void main(){int i=gl_VertexID;float t=float(i>>1)/40.,s=float(i&1)*2.-1.;vec3 p=at(t),q=at(t+.004);vec4 P=uVP*vec4(p,1),Q=uVP*vec4(q,1);vec2 d=(Q.xy/Q.w-P.xy/P.w)*uRes;d=normalize(d+1e-6);P.xy+=vec2(-d.y,d.x)*s*(1.5+min(m.y,6.)*.22)*uPxl/uRes*2.*P.w;gl_Position=P;vec2 l=life(m.x);al=l.x*smoothstep(.10,.75,l.y)*vis(p)*uDim;tt=t-fract(uTime*(.10+m.z*.07)+m.z*7.)*1.35+.17;sd=s;if(l.x*l.y<.08)gl_Position=vec4(2,2,2,1);}`;
const AF=`#version 300 es
precision highp float;in float al,tt,sd;out vec4 o;void main(){float e=1.-abs(sd);float h=tt<0.?exp(tt*16.):exp(-tt*260.);o=vec4((vec3(1.,.60,.22)*.20+vec3(1.,.86,.60)*h*1.9)*al*smoothstep(0.,.8,e),1);}`;
const BV=`#version 300 es
precision highp float;layout(location=0)in vec3 a;layout(location=1)in vec3 m;uniform vec2 uRes;uniform float uPxl,uUp,uHot;${VIS}out vec2 u;out float al;out float ht;
void main(){int i=gl_VertexID;vec2 c=vec2(float(i==1||i==3||i==4)*2.-1.,float(i==2||i==3||i==5));if(i==3)c=vec2(1,1);if(i==4)c=vec2(1,0);if(i==5)c=vec2(-1,1);u=c;float g=clamp(uUp*1.6-m.y*.6,0.,1.);g=1.-pow(1.-g,3.);ht=abs(m.z-uHot)<.5?1.:0.;vec3 p=a*(1.+m.x*g*c.y);vec4 P=uVP*vec4(p,1);P.x+=c.x*(2.3+ht*1.5)*uPxl/uRes.x*2.*P.w;gl_Position=P;al=g*vis(a*1.0006+a*m.x*g*c.y);if(uUp<.01)gl_Position=vec4(2,2,2,1);}`;
const BF=`#version 300 es
precision highp float;in vec2 u;in float al,ht;out vec4 o;void main(){o=vec4(mix(vec3(.62,.80,1.),vec3(1.,.95,.8)*1.5,ht)*(1.-abs(u.x))*(.10+.75*pow(1.-u.y,1.4)+.9*smoothstep(.94,1.,u.y))*al*.8,1);}`;
const DOWN=HEAD+`in vec2 q;out vec4 o;uniform sampler2D uTex;uniform float uCut;void main(){vec2 u=q*.5+.5,d=.5/vec2(textureSize(uTex,0));vec3 c=vec3(0);for(int i=0;i<4;i++)c+=min(texture(uTex,u+d*2.*vec2(i&1,i>>1)-d).rgb,vec3(6.));c*=.25;float l=max(c.r,max(c.g,c.b));if(uCut>0.)c*=smoothstep(uCut,uCut+.7,l)*.95+.03;o=vec4(c,1);}`;
const UPS=HEAD+`in vec2 q;out vec4 o;uniform sampler2D uTex;void main(){vec2 u=q*.5+.5,d=1./vec2(textureSize(uTex,0));vec3 c=texture(uTex,u).rgb*4.;c+=(texture(uTex,u+vec2(d.x,0)).rgb+texture(uTex,u-vec2(d.x,0)).rgb+texture(uTex,u+vec2(0,d.y)).rgb+texture(uTex,u-vec2(0,d.y)).rgb)*2.;c+=texture(uTex,u+d).rgb+texture(uTex,u-d).rgb+texture(uTex,u+vec2(d.x,-d.y)).rgb+texture(uTex,u+vec2(-d.x,d.y)).rgb;o=vec4(c/16.,1);}`;
const LAST=HEAD+`in vec2 q;out vec4 o;uniform sampler2D uTex,uBl;uniform float uBloom,uDimAll;void main(){vec2 u=q*.5+.5;vec3 c=texture(uTex,u).rgb+texture(uBl,u).rgb*uBloom;c*=uDimAll;vec3 x=max(c-.70,0.);c=min(c,vec3(.70))+.30*x/(x+.34);c=pow(max(c,0.),vec3(1./1.28));o=vec4(c+(h1(gl_FragCoord.xy*.37)-.5)*.012,1);}`;
let g,P={},tex={},buf={},F=null,hdr=false,small=false;
const S={v:null,year:1600,win:25,fog:1,know:1,sel:[0,0,1,.1],selA:0,un:1,rd:1,emb:.16,hot:-9,bhot:-9,arcs:1,up:0,dim:1,all:1,px:1,sun:[.4,.5,.7],dirty:1};
function prog(v,f){const p=g.createProgram();for(const[t,s]of[[g.VERTEX_SHADER,v],[g.FRAGMENT_SHADER,f]]){const h=g.createShader(t);g.shaderSource(h,s);g.compileShader(h);if(!g.getShaderParameter(h,g.COMPILE_STATUS)&&!g.isContextLost())throw Error(g.getShaderInfoLog(h));g.attachShader(p,h)}g.linkProgram(p);if(!g.getProgramParameter(p,g.LINK_STATUS))throw Error(g.getProgramInfoLog(p));const u={};for(let i=0,n=g.getProgramParameter(p,g.ACTIVE_UNIFORMS);i<n;i++){const a=g.getActiveUniform(p,i).name.replace('[0]','');u[a]=g.getUniformLocation(p,a)}return{p,u}}
function T(w,h,I,f,y,data,flt,wrap){const t=g.createTexture();g.bindTexture(g.TEXTURE_2D,t);g.pixelStorei(g.UNPACK_ALIGNMENT,1);data instanceof ImageBitmap?g.texImage2D(g.TEXTURE_2D,0,I,f,y,data):g.texImage2D(g.TEXTURE_2D,0,I,w,h,0,f,y,data||null);g.texParameteri(g.TEXTURE_2D,g.TEXTURE_MIN_FILTER,flt);g.texParameteri(g.TEXTURE_2D,g.TEXTURE_MAG_FILTER,flt===g.LINEAR_MIPMAP_LINEAR?g.LINEAR:flt);g.texParameteri(g.TEXTURE_2D,g.TEXTURE_WRAP_S,wrap||g.CLAMP_TO_EDGE);g.texParameteri(g.TEXTURE_2D,g.TEXTURE_WRAP_T,g.CLAMP_TO_EDGE);return t}
const bind=(u,k,t,tg)=>{g.activeTexture(g.TEXTURE0+k);g.bindTexture(tg||g.TEXTURE_2D,t);g.uniform1i(u,k)};
function vao(list){const v=g.createVertexArray();g.bindVertexArray(v);list.forEach(([d,n,div],i)=>{const b=g.createBuffer();g.bindBuffer(g.ARRAY_BUFFER,b);g.bufferData(g.ARRAY_BUFFER,d,g.STATIC_DRAW);g.enableVertexAttribArray(i);g.vertexAttribPointer(i,n,g.FLOAT,false,0,0);if(div)g.vertexAttribDivisor(i,1)});g.bindVertexArray(null);return v}
function init(c,few){small=few;g=c.getContext('webgl2',{antialias:false,alpha:false,depth:false,powerPreference:'high-performance'});if(!g)return false;hdr=!!g.getExtension('EXT_color_buffer_float');g.getExtension('EXT_float_blend');
 P.know=prog(V0,KNOW);P.earth=prog(V0,EARTH);P.light=prog(LV,LF);P.arc=prog(AV,AF);P.beam=prog(BV,BF);P.down=prog(V0,DOWN);P.ups=prog(V0,UPS);P.last=prog(V0,LAST);buf.none=g.createVertexArray();
 // smooth noise that repeats, three sizes added together
 const N=48,d=new Uint8Array(N*N*N),f=new Float32Array(N*N*N);let k=11;const rn=()=>(k=k*16807%2147483647)/2147483647;for(const[z,a]of[[6,.5],[12,.3],[24,.2]]){const r=Float32Array.from({length:z*z*z},rn),s=N/z,e=t=>t*t*(3-2*t);for(let w=0,i=0;w<N;w++)for(let y=0;y<N;y++)for(let x=0;x<N;x++,i++){const X=x/s,Y=y/s,Z=w/s,x0=X|0,y0=Y|0,z0=Z|0,u=e(X-x0),v=e(Y-y0),q=e(Z-z0);let o=0;for(let j=0;j<8;j++)o+=r[((z0+(j>>2))%z)*z*z+((y0+(j>>1&1))%z)*z+(x0+(j&1))%z]*(j&1?u:1-u)*(j&2?v:1-v)*(j&4?q:1-q);f[i]+=o*a}}
 f.forEach((x,i)=>d[i]=Math.max(0,Math.min(255,((x-.5)*1.9+.5)*255)));tex.no=g.createTexture();g.bindTexture(g.TEXTURE_3D,tex.no);g.pixelStorei(g.UNPACK_ALIGNMENT,1);g.texImage3D(g.TEXTURE_3D,0,g.R8,N,N,N,0,g.RED,g.UNSIGNED_BYTE,d);g.generateMipmap(g.TEXTURE_3D);g.texParameteri(g.TEXTURE_3D,g.TEXTURE_MIN_FILTER,g.LINEAR_MIPMAP_LINEAR);g.texParameteri(g.TEXTURE_3D,g.TEXTURE_MAG_FILTER,g.LINEAR);
 tex.k=T(1024,512,g.RGBA8,g.RGBA,g.UNSIGNED_BYTE,null,g.LINEAR,g.REPEAT);buf.kf=g.createFramebuffer();g.bindFramebuffer(g.FRAMEBUFFER,buf.kf);g.framebufferTexture2D(g.FRAMEBUFFER,g.COLOR_ATTACHMENT0,g.TEXTURE_2D,tex.k,0);return true}
function earth(im){tex.earth=T(0,0,g.RGB8,g.RGB,g.UNSIGNED_BYTE,im,g.LINEAR_MIPMAP_LINEAR,g.REPEAT);g.generateMipmap(g.TEXTURE_2D);tex.W=im.width}
function cultures(list){S.nc=list.length;S.cd=new Float32Array(128*2*4);list.forEach((c,i)=>S.cd.set([...dir(c.lat,c.lon),c.radius_km/6371],i*4));tex.c=T(128,2,g.RGBA32F,g.RGBA,g.FLOAT,S.cd,g.NEAREST)}
// w: for each culture [searched, found, described], 0 to 1
function know(w){w.forEach((x,i)=>S.cd.set([x[0],x[1],x[2],1],(128+i)*4));g.activeTexture(g.TEXTURE9);g.bindTexture(g.TEXTURE_2D,tex.c);g.texSubImage2D(g.TEXTURE_2D,0,0,0,128,2,g.RGBA,g.FLOAT,S.cd);g.bindFramebuffer(g.FRAMEBUFFER,buf.kf);g.viewport(0,0,1024,512);g.disable(g.BLEND);g.useProgram(P.know.p);bind(P.know.u.uC,0,tex.c);bind(P.know.u.uNo,1,tex.no,g.TEXTURE_3D);g.uniform1i(P.know.u.uN,S.nc);g.bindVertexArray(buf.none);g.drawArrays(g.TRIANGLES,0,3)}
function lights(pos,m){buf.l=vao([[pos,3],[m,4]]);buf.ln=m.length/4}
function arcs(a,b,m){buf.a=vao([[a,3,1],[b,3,1],[m,3,1]]);buf.an=m.length/3}
function beams(a,m){buf.b=vao([[a,3,1],[m,3,1]]);buf.bn=m.length/3}
// c: {lat,lon,h (height over the point looked at, in globe radii),tilt,ox,oy}
function camera(c,w,h){const n=dir(c.lat,c.lon),e=nrm(crs([0,1,0],n)),N=crs(n,e),k=Math.min(1,Math.max(0,(c.h-.5)/2.2))*Math.max(0,1-c.tilt*3.3),look=n.map(x=>x*(1-k*k*(3-2*k))),eye=add(add([0,0,0],n,1+c.h*Math.cos(c.tilt)),N,-c.h*Math.sin(c.tilt));
 const f=1/Math.tan(c.fov/2),as=w/h,Fw=nrm(sub(look,eye)),R=nrm(crs(Fw,N)),U=crs(R,Fw),ny=.003,fa=12,ox=c.ox||0,oy=c.oy||0;
 const V=[R[0],U[0],-Fw[0],0,R[1],U[1],-Fw[1],0,R[2],U[2],-Fw[2],0,-dot(R,eye),-dot(U,eye),dot(Fw,eye),1],Pm=[f/as,0,0,0,0,f,0,0,-ox,-oy,(fa+ny)/(ny-fa),-1,0,0,2*fa*ny/(ny-fa),0],M=new Float32Array(16);for(let i=0;i<4;i++)for(let j=0;j<4;j++)M[i*4+j]=Pm[j]*V[i*4]+Pm[4+j]*V[i*4+1]+Pm[8+j]*V[i*4+2]+Pm[12+j]*V[i*4+3];
 return{eye,M,B:new Float32Array([...R,...U,-Fw[0],-Fw[1],-Fw[2]]),T:[as/f,1/f],off:[ox,oy],px:2/f/h}}
function project(p){const m=S.v.M,w=m[3]*p[0]+m[7]*p[1]+m[11]*p[2]+m[15],s=dot(p,S.v.eye)>1.0;return[(m[0]*p[0]+m[4]*p[1]+m[8]*p[2]+m[12])/w*.5+.5,.5-(m[1]*p[0]+m[5]*p[1]+m[9]*p[2]+m[13])/w*.5,s&&w>0]}
function hit(x,y){const v=S.v,a=(x*2-1-v.off[0])*v.T[0],b=(1-y*2-v.off[1])*v.T[1],B=v.B,d=nrm([B[0]*a+B[3]*b-B[6],B[1]*a+B[4]*b-B[7],B[2]*a+B[5]*b-B[8]]),e=dot(v.eye,d),q=e*e-dot(v.eye,v.eye)+1;if(q<0||e>0)return null;const p=add(v.eye,d,-e-Math.sqrt(q));return{p,lat:Math.asin(p[1])/D,lon:Math.atan2(p[0],p[2])/D}}
function target(w,h){if(F&&F.w===w&&F.h===h)return;if(F)F.t.forEach(x=>{g.deleteTexture(x.t);g.deleteFramebuffer(x.f)});const I=hdr?g.RGBA16F:g.RGBA8,Y=hdr?g.HALF_FLOAT:g.UNSIGNED_BYTE;g.activeTexture(g.TEXTURE9);const mk=(a,b)=>{const t=T(a,b,I,g.RGBA,Y,null,g.LINEAR),f=g.createFramebuffer();g.bindFramebuffer(g.FRAMEBUFFER,f);g.framebufferTexture2D(g.FRAMEBUFFER,g.COLOR_ATTACHMENT0,g.TEXTURE_2D,t,0);return{t,f,w:a,h:b}};F={w,h,t:[]};for(let k=0;k<7;k++)F.t.push(mk(Math.max(2,w>>k),Math.max(2,h>>k)))}
function draw(w,h,time,cam){S.v=camera(cam,w,h);target(w,h);g.bindFramebuffer(g.FRAMEBUFFER,F.t[0].f);g.viewport(0,0,w,h);g.disable(g.BLEND);let u=P.earth.u;g.useProgram(P.earth.p);const v=S.v;
 g.uniform3fv(u.uEye,v.eye);g.uniform3fv(u.uSun,S.sunv=nrm(add(add(v.eye.map(x=>x*.35),[v.B[0],v.B[1],v.B[2]],-.75),[v.B[3],v.B[4],v.B[5]],.6)));g.uniformMatrix3fv(u.uB,false,v.B);g.uniform2fv(u.uT,v.T);g.uniform2fv(u.uOff,v.off);g.uniform1f(u.uPx,v.px);g.uniform1f(u.uTime,time);g.uniform1f(u.uFog,S.fog);g.uniform1f(u.uKnow,S.know);g.uniform1f(u.uTexW,tex.W);g.uniform1f(u.uSelA,S.selA);g.uniform4fv(u.uSel,S.sel);g.uniform1i(u.uSteps,small?4:7);bind(u.uEarth,0,tex.earth);bind(u.uK,1,tex.k);bind(u.uNo,2,tex.no,g.TEXTURE_3D);g.bindVertexArray(buf.none);g.drawArrays(g.TRIANGLES,0,3);
 g.enable(g.BLEND);g.blendFunc(g.ONE,g.ONE);const com=u=>{g.uniformMatrix4fv(u.uVP,false,v.M);g.uniform3fv(u.uEye,v.eye);g.uniform1f(u.uYear,S.year);g.uniform1f(u.uWin,S.win);g.uniform2f(u.uRes,w,h);g.uniform1f(u.uPxl,S.px);g.uniform1f(u.uTime,time);g.uniform1f(u.uDim,S.dim)};
 if(S.arcs>.01&&buf.a){u=P.arc.u;g.useProgram(P.arc.p);com(u);g.uniform1f(u.uDim,S.arcs*S.dim*S.rd);g.bindVertexArray(buf.a);g.drawArraysInstanced(g.TRIANGLE_STRIP,0,82,buf.an)}
 if(S.up>.01&&buf.b){u=P.beam.u;g.useProgram(P.beam.p);com(u);g.uniform1f(u.uUp,S.up);g.uniform1f(u.uHot,S.bhot);g.bindVertexArray(buf.b);g.drawArraysInstanced(g.TRIANGLES,0,6,buf.bn)}
 u=P.light.u;g.useProgram(P.light.p);com(u);g.uniform1f(u.uS,S.px*Math.min(9,Math.max(4.2,7.2/Math.pow(cam.h,.35))));g.uniform1f(u.uUn,S.un);g.uniform1f(u.uRd,S.rd);g.uniform1f(u.uHot,S.hot);g.uniform1f(u.uEmb,S.emb);g.bindVertexArray(buf.l);g.drawArrays(g.POINTS,0,buf.ln);
 g.disable(g.BLEND);g.bindVertexArray(buf.none);u=P.down.u;g.useProgram(P.down.p);for(let k=1;k<7;k++){const a=F.t[k];g.bindFramebuffer(g.FRAMEBUFFER,a.f);g.viewport(0,0,a.w,a.h);bind(u.uTex,6,F.t[k-1].t);g.uniform1f(u.uCut,k===1?.55:0);g.drawArrays(g.TRIANGLES,0,3)}
 u=P.ups.u;g.useProgram(P.ups.p);g.enable(g.BLEND);for(let k=5;k>0;k--){const a=F.t[k];g.bindFramebuffer(g.FRAMEBUFFER,a.f);g.viewport(0,0,a.w,a.h);bind(u.uTex,6,F.t[k+1].t);g.drawArrays(g.TRIANGLES,0,3)}g.disable(g.BLEND);
 g.bindFramebuffer(g.FRAMEBUFFER,null);g.viewport(0,0,w,h);u=P.last.u;g.useProgram(P.last.p);bind(u.uTex,6,F.t[0].t);bind(u.uBl,7,F.t[1].t);g.uniform1f(u.uBloom,.22);g.uniform1f(u.uDimAll,S.all);g.drawArrays(g.TRIANGLES,0,3)}
return{S,dir,init,earth,cultures,know,lights,arcs,beams,draw,project,hit,dot,nrm,add,crs,get maxTex(){return g.getParameter(g.MAX_TEXTURE_SIZE)}}})();
