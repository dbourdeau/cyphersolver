'use strict';
/* The drawing engine: 32,743 points in three dimensions, drawn in high dynamic range, with light trails, bloom, shafts of light and a painted night behind.
   GLX(canvas) returns null without WebGL 2. Positions are in screen pixels: a point at z=0 with no turn lands exactly where the page put it. */
const GLX=cv=>{const gl=cv.getContext('webgl2',{alpha:false,antialias:false,powerPreference:'high-performance'});if(!gl)return null;
const hdr=!!(gl.getExtension('EXT_color_buffer_float')||gl.getExtension('EXT_color_buffer_half_float'));
const V=`#version 300 es
precision highp float;in vec4 a,b;in vec3 c,s;in float h;uniform vec2 res,ctr;uniform vec4 rot;uniform vec3 cam,bk,hc;uniform vec4 tint;uniform float dp,t,T,g,dpr,dim,sw,wm,D,lf,mir,flo,hs,gh;out vec4 v;
float sm(float x){x=clamp(x,0.,1.);return x*x*(3.-2.*x);}
void main(){vec4 B=b;float fade=1.;
if(lf>.001&&s.z>0.){if(s.z<2.5){float u=fract(T*.055+s.z*.5),th=3.14159*sm(u*2.2-.1),r=B.x-bk.x,rr=r/bk.z,q=th+.55*sin(th)*(rr-.5);vec3 L=vec3(bk.x+r*cos(q),B.y,r*sin(q)*.9+3.);B.xyz=mix(B.xyz,L,lf);fade=mix(1.,smoothstep(0.,.05,u)*(1.-smoothstep(.93,1.,u)),lf);}
 else{float u=fract(T*(.03+s.x*.04)+s.x*9.);B.z+=lf*u*330.;B.x+=lf*sin(T*.5+s.x*50.)*22.*u;fade=mix(1.,(1.-u)*smoothstep(0.,.1,u)*1.5,lf);}}
if(gh>.001&&h>.5){float k=step(.42,s.x),u=fract(T*(.018+s.x*.025)+s.x*13.);B.y-=gh*k*u*u*420.;B.x+=gh*k*sin(T*.3+s.x*70.)*70.*u;B.z+=gh*k*cos(T*.27+s.x*90.)*70.*u;fade*=mix(1.,k>.5?(1.-u):.8,gh);}
float d=s.x*.45,e=sm((t-d)/.55),q=sin(3.14159*e);vec4 p=mix(a,B,e);vec2 r=B.xy-a.xy;p.xy+=vec2(-r.y,r.x)*q*(.16+.22*(s.x-.5))+vec2(cos(s.x*61.),sin(s.x*47.))*q*46.;p.z+=q*(s.x-.35)*420.;
if(mir>.5){p.y=2.*flo-p.y;fade*=p.w>.8?.2*(1.-q)*exp(-max(0.,p.y-flo)*.006):0.;}
vec3 o=vec3(p.xy-ctr,p.z);o=vec3(o.x*rot.x+o.z*rot.y,o.y,-o.x*rot.y+o.z*rot.x);o=vec3(o.x,o.y*rot.z-o.z*rot.w,o.y*rot.w+o.z*rot.z);float dz=D-o.z,f=D/max(dz,D*.12);vec2 P=o.xy*f*cam.z+ctr+cam.xy;
gl_Position=vec4(P.x/res.x*2.-1.,1.-P.y/res.y*2.,0.,1.);if(dz<D*.12||fade<.004)gl_Position=vec4(9.);
float w=1.+.32*sin(T*(.5+s.x*1.7)+s.x*40.),W=clamp(p.w,0.,2.),beam=exp(-pow((P.x/res.x-sw)*11.,2.))*step(.001,sw);
float z=max(1.25,g*.86*(.62+s.y*.62))*pow(cam.z,.85)*mix(f,1.,.25)*mix(.6,1.,min(W,1.));z*=1.+h*hs+beam*.5;gl_PointSize=min(64.,z*dpr*2.05);
float back=1.-.62*step(.001,dp)*step(.8,p.w)*smoothstep(.15,-.75,o.z/max(dp,1.));float big=smoothstep(26.,64.,z*dpr*2.05);float A=mix(dim,1.,max(h,beam*.8))*w*W*fade*back*(1.-.3*q)*(1.-.75*big);
vec3 cc=mix(c,(c.g<.56&&c.r>.8)?vec3(1.,.42,.36):vec3(1.,.82,.56),wm*.82);cc=mix(cc,tint.rgb,tint.a*smoothstep(.5,.95,W));cc=mix(cc,hc,h*.8);cc=mix(cc,vec3(1.,.86,.55),beam*.7);
v=vec4(cc*(1.+h*.55+beam*.7),A*min(1.,z*dpr*.62));}`;
const F=`#version 300 es
precision highp float;in vec4 v;out vec4 o;void main(){float d=length(gl_PointCoord-.5)*2.;float a=smoothstep(1.,0.,d);a=a*a*.42+smoothstep(.62,.30,d)*.85;o=vec4(v.rgb*a*v.a,a*min(v.a,1.)*.6);}`;
const Q=`#version 300 es
in vec2 q;out vec2 u;void main(){u=q*.5+.5;gl_Position=vec4(q,0.,1.);}`,H=`#version 300 es
precision highp float;in vec2 u;out vec4 o;uniform sampler2D x;uniform vec2 px;`;
const FADE=H+`uniform float k;void main(){o=texture(x,u)*k;}`;
const DOWN=H+`uniform float first;vec3 S(vec2 d){vec3 c=texture(x,u+d*px).rgb;return first>.5?c/(1.+.12*max(c.r,max(c.g,c.b))):c;}void main(){vec3 c=S(vec2(0))*.125+(S(vec2(-2,2))+S(vec2(2,2))+S(vec2(-2,-2))+S(vec2(2,-2)))*.03125+(S(vec2(0,2))+S(vec2(-2,0))+S(vec2(2,0))+S(vec2(0,-2)))*.0625+(S(vec2(-1,1))+S(vec2(1,1))+S(vec2(-1,-1))+S(vec2(1,-1)))*.125;o=vec4(c,1.);}`;
const UP=H+`uniform float k;void main(){vec3 c=vec3(0);for(int i=-1;i<2;i++)for(int j=-1;j<2;j++)c+=texture(x,u+vec2(i,j)*px).rgb*float((2-abs(i))*(2-abs(j)));o=vec4(c/16.*k,1.);}`;
const NIGHT=H+`uniform float T,asp;uniform vec4 glow;uniform vec3 gc;float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);vec4 k=fract(sin(vec4(0,1,57,58)+dot(i,vec2(1,57)))*43758.5453);return mix(mix(k.x,k.y,f.x),mix(k.z,k.w,f.x),f.y);}
float m(vec2 p){float a=.5,r=0.;for(int i=0;i<5;i++){r+=a*n(p);p=mat2(1.6,1.2,-1.2,1.6)*p+3.1;a*=.5;}return r;}
void main(){vec2 p=vec2(u.x*asp,u.y);float t=T*.012;vec2 w=vec2(m(p*1.5+t),m(p*1.5+7.-t));float a=m(p*1.9+w*1.7+t*.6),b=m(p*2.6-w*1.3+4.);
vec3 c=mix(vec3(.010,.013,.034),vec3(.030,.040,.105),smoothstep(.25,.8,a));c+=vec3(.060,.022,.075)*smoothstep(.52,.85,b)*.8;c+=vec3(.012,.045,.060)*smoothstep(.55,.9,a*b*2.)*.7;
vec2 q=(u-glow.xy)*vec2(asp,1.)/glow.z;float g=exp(-dot(q,q)*1.6);c+=gc*glow.w*g*(.55+.75*a);c*=1.-.45*smoothstep(.45,1.1,length((u-.5)*vec2(1.1,1.)));o=vec4(c,1.);}`;
const OUT=H+`uniform sampler2D bl,nt,sm;uniform float T,ray,bs;uniform vec2 lp;void main(){vec3 s=texture(x,u).rgb,b=texture(bl,u).rgb,c=texture(nt,u).rgb;float al=clamp(texture(x,u).a,0.,1.);c=c*(1.-al*.8)+s+b*bs;
if(ray>.001){vec2 d=(lp-u)/22.,p=u;vec3 r=vec3(0);float k=1.;p+=d*fract(sin(dot(gl_FragCoord.xy,vec2(12.9,78.2)))*43758.5);for(int i=0;i<18;i++){r+=texture(sm,p).rgb*k;p+=d;k*=.93;}c+=r*ray*.05;}
float L=max(c.r,max(c.g,c.b))+1e-5,k=(L*(2.51*L+.03))/(L*(2.43*L+.59)+.14);vec3 z=c/L;z=mix(z,vec3(1.,.97,.90),smoothstep(1.1,5.,L)*.62);c=pow(clamp(z*k,0.,1.),vec3(.86));float g=fract(sin(dot(gl_FragCoord.xy+fract(T)*61.,vec2(12.9898,78.233)))*43758.5453);o=vec4(c+(g-.5)*.018,1.);}`;
const prog=(v,f)=>{const p=gl.createProgram();for(const[k,s]of[[gl.VERTEX_SHADER,v],[gl.FRAGMENT_SHADER,f]]){const o=gl.createShader(k);gl.shaderSource(o,s);gl.compileShader(o);if(!gl.getShaderParameter(o,gl.COMPILE_STATUS))console.error(gl.getShaderInfoLog(o));gl.attachShader(p,o)}gl.linkProgram(p);const u={};for(let i=0,n=gl.getProgramParameter(p,gl.ACTIVE_UNIFORMS);i<n;i++){const a=gl.getActiveUniform(p,i).name;u[a]=gl.getUniformLocation(p,a)}return{p,u}};
const PT=prog(V,F),fd=prog(Q,FADE),dn=prog(Q,DOWN),upp=prog(Q,UP),nt=prog(Q,NIGHT),fin=prog(Q,OUT);
const vp=gl.createVertexArray(),vq=gl.createVertexArray(),bufs={};let N=0;
gl.bindVertexArray(vq);{const b=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,b);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW);gl.enableVertexAttribArray(0);gl.vertexAttribPointer(0,2,gl.FLOAT,false,0,0);for(const p of[fd,dn,upp,nt,fin]){const l=gl.getAttribLocation(p.p,'q');if(l>0){gl.enableVertexAttribArray(l);gl.vertexAttribPointer(l,2,gl.FLOAT,false,0,0)}}}
const tgt=(w,h,fl)=>{w=Math.max(1,w|0);h=Math.max(1,h|0);const t=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,t);gl.texImage2D(gl.TEXTURE_2D,0,hdr?gl.RGBA16F:gl.RGBA8,w,h,0,gl.RGBA,hdr?gl.HALF_FLOAT:gl.UNSIGNED_BYTE,null);for(const k of[gl.TEXTURE_MIN_FILTER,gl.TEXTURE_MAG_FILTER])gl.texParameteri(gl.TEXTURE_2D,k,gl.LINEAR);for(const k of[gl.TEXTURE_WRAP_S,gl.TEXTURE_WRAP_T])gl.texParameteri(gl.TEXTURE_2D,k,gl.CLAMP_TO_EDGE);const f=gl.createFramebuffer();gl.bindFramebuffer(gl.FRAMEBUFFER,f);gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.COLOR_ATTACHMENT0,gl.TEXTURE_2D,t,0);gl.clearColor(0,0,0,0);gl.clear(gl.COLOR_BUFFER_BIT);return{t,f,w,h}};
let W=0,Hh=0,dpr=1,sc=[],mip=[],night,lost=false;const kill=o=>{if(o){gl.deleteTexture(o.t);gl.deleteFramebuffer(o.f)}};
const bind=o=>{gl.bindFramebuffer(gl.FRAMEBUFFER,o?o.f:null);gl.viewport(0,0,o?o.w:cv.width,o?o.h:cv.height)},tex=(i,t)=>{gl.activeTexture(gl.TEXTURE0+i);gl.bindTexture(gl.TEXTURE_2D,t)};
const pass=(p,o,src,U)=>{bind(o);gl.useProgram(p.p);tex(0,src?src.t:null);gl.uniform1i(p.u.x,0);if(src&&p.u.px)gl.uniform2f(p.u.px,1/src.w,1/src.h);U&&U(p.u);gl.drawArrays(gl.TRIANGLES,0,3)};
cv.addEventListener('webglcontextlost',e=>{e.preventDefault();lost=true});cv.addEventListener('webglcontextrestored',()=>location.reload());
return{hdr,
 data(o){N=o.n;gl.bindVertexArray(vp);for(const[k,d,z]of o.a){const b=bufs[k]=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,b);gl.bufferData(gl.ARRAY_BUFFER,d,gl.DYNAMIC_DRAW);const l=gl.getAttribLocation(PT.p,k);gl.enableVertexAttribArray(l);gl.vertexAttribPointer(l,z,gl.FLOAT,false,0,0)}},
 up(k,d){gl.bindBuffer(gl.ARRAY_BUFFER,bufs[k]);gl.bufferSubData(gl.ARRAY_BUFFER,0,d)},
 size(w,h){let d=Math.min(devicePixelRatio||1,2);while(w*h*d*d>4.6e6&&d>1)d=Math.max(1,d-.25);const a=Math.round(w*d),b=Math.round(h*d);if(a==cv.width&&b==cv.height&&sc.length)return;cv.width=a;cv.height=b;W=w;Hh=h;dpr=d;[...sc,...mip,night].forEach(kill);sc=[tgt(a,b),tgt(a,b)];mip=[];for(let i=1;i<7;i++)mip.push(tgt(a>>i,b>>i));night=tgt(a>>3,b>>3)},
 draw(o){if(lost)return;gl.disable(gl.BLEND);gl.bindVertexArray(vq);const[A,B]=sc;sc.reverse();
  pass(nt,night,null,u=>{gl.uniform1f(u.T,o.T);gl.uniform1f(u.asp,W/Hh);gl.uniform4fv(u.glow,o.glow);gl.uniform3fv(u.gc,o.gc)});
  if(o.trail>.01)pass(fd,B,A,u=>gl.uniform1f(u.k,o.trail));else{bind(B);gl.clearColor(0,0,0,0);gl.clear(gl.COLOR_BUFFER_BIT)}
  gl.useProgram(PT.p);gl.bindVertexArray(vp);gl.enable(gl.BLEND);gl.blendFunc(gl.ONE,gl.ONE_MINUS_SRC_ALPHA);const u=PT.u,f=(k,x)=>u[k]&&gl.uniform1f(u[k],x);
  gl.uniform2f(u.res,W,Hh);gl.uniform2fv(u.ctr,o.ctr);gl.uniform4f(u.rot,Math.cos(o.yaw),Math.sin(o.yaw),Math.cos(o.pit),Math.sin(o.pit));gl.uniform3f(u.cam,o.cam.x,o.cam.y,o.cam.k);gl.uniform3fv(u.bk,o.bk);gl.uniform3fv(u.hc,o.hc);gl.uniform4fv(u.tint,o.tint);
  for(const k of['t','T','g','dim','sw','wm','D','lf','flo','hs','gh','dp'])f(k,o[k]);f('dpr',dpr);if(o.mir){f('mir',1);gl.drawArrays(gl.POINTS,0,N)}f('mir',0);gl.drawArrays(gl.POINTS,0,N);
  gl.disable(gl.BLEND);gl.bindVertexArray(vq);let s=B;mip.forEach((m,i)=>{pass(dn,m,s,u=>gl.uniform1f(u.first,i?0:1));s=m});gl.enable(gl.BLEND);gl.blendFunc(gl.ONE,gl.ONE);for(let i=mip.length-1;i>0;i--)pass(upp,mip[i-1],mip[i],u=>gl.uniform1f(u.k,.82));gl.disable(gl.BLEND);
  pass(fin,null,B,u=>{tex(1,mip[0].t);gl.uniform1i(u.bl,1);tex(2,night.t);gl.uniform1i(u.nt,2);tex(3,mip[2].t);gl.uniform1i(u.sm,3);gl.uniform1f(u.T,o.T);gl.uniform1f(u.bs,o.bloom);gl.uniform1f(u.ray,o.ray);gl.uniform2fv(u.lp,o.lp)})}}};
