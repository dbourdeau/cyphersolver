// Draws the medallion at night. Every photograph has a fixed cell in it, worked out from its number alone, so nothing has to be stored about places.
window.GL=(()=>{
const CW=1.42,R0=118,TAU=Math.PI*2,rings=[];let N=0,K=0,RO=0;
function layout(n){N=n;let s=0,k=0;while(s<n){const c=Math.floor(TAU*(R0+k+.5)/CW);rings.push([c,s]);s+=c;k++}K=k;RO=R0+k}
function ringOf(i){let a=0,b=K-1;while(a<b){const m=(a+b+1)>>1;rings[m][1]<=i?a=m:b=m-1}return a}
// centre of cell i, and the directions "up" (outwards) and "right" on the picture
function cell(i){const k=ringOf(i),[c,s]=rings[k],t=Math.PI/2+(i-s+.5)/c*TAU,r=R0+k+.5,x=Math.cos(t),y=Math.sin(t);return{x:x*r,y:y*r,t,k,up:[x,y],rt:[y,-x]}}
function pick(x,y){const r=Math.hypot(x,y),k=Math.floor(r-R0);if(k<0||k>=K)return -1;let a=(Math.atan2(y,x)-Math.PI/2)/TAU;a-=Math.floor(a);const[c,s]=rings[k],i=s+Math.floor(a*c);return i<N?i:-1}

const PAL=`
const vec3 LAPIS=vec3(.060,.135,.390),LAPD=vec3(.022,.050,.170),IVORY=vec3(.945,.895,.775),NIGHT=vec3(.040,.050,.100),LIGHT=vec3(1.,.74,.34),VERM=vec3(1.,.42,.45),INK=vec3(.085,.075,.095);
float h1(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h1(i),h1(i+vec2(1,0)),f.x),mix(h1(i+vec2(0,1)),h1(i+vec2(1,1)),f.x),f.y);}
// beaten gold: a slightly uneven mirror of a bright window that moves with the hand
vec3 gold(vec3 n,vec3 v,vec2 q){n=normalize(n+vec3(vn(q*3.)-.5,vn(q*3.+9.)-.5,0.)*.34+vec3(vn(q*17.)-.5,vn(q*17.+4.)-.5,0.)*.13);
 vec3 r=reflect(-v,n);float a=dot(r,uL);float s=smoothstep(.55,.99,a),m=smoothstep(-.35,.8,a);return mix(vec3(.30,.165,.030),vec3(.86,.585,.170),m)+vec3(1.,.90,.62)*s*.62+vec3(1.)*pow(max(a,0.),90.)*.7;}
vec3 tone(vec3 c){return pow(clamp(c,0.,1.),vec3(1./1.06));}
`;
const V0=`#version 300 es
out vec2 q;void main(){q=vec2(gl_VertexID&1,gl_VertexID>>1)*4.-1.;gl_Position=vec4(q,1.,1.);}`;
// ---- the ground: paper, medallion, pages
const CELL=`
uniform sampler2D uRing;uniform sampler2D uLight,uMarks;uniform int uN,uK,uW;uniform float uRO;
const float R0=${R0.toFixed(1)};
int idx(vec2 p,out vec2 f){float r=length(p);float kr=r-R0;int k=int(floor(kr));f=vec2(0);if(k<0||k>=uK)return -1;vec4 g=texelFetch(uRing,ivec2(k,0),0);float a=(atan(p.y,p.x)-1.5707963268)/6.28318530718;a-=floor(a);float c=a*g.x;int i=int(g.y)+int(floor(c));f=vec2(1.-fract(c),fract(kr));return i<uN?i:-1;}
ivec2 tx(int i){return ivec2(i%uW,i/uW);}
int mval(int i){return int(texelFetch(uMarks,tx(i),0).r*255.+.5);}
vec3 dye(int k){return k<6?vec3(.975,.920,.795):k<9?vec3(.985,.835,.560):k<11?vec3(.945,.740,.620):k<13?vec3(.660,.790,.860):k<14?vec3(.700,.820,.640):k<15?vec3(.890,.570,.360):vec3(.420,.590,.820);}
vec3 page(float L,int k){L=smoothstep(.30,.95,L);return mix(vec3(.070,.085,.190),dye(k),L*.92+.08);}
`;
const BAKE=`#version 300 es
precision highp float;precision highp int;precision highp sampler2D;in vec2 q;out vec4 o;const vec3 uL=vec3(0,0,1);${PAL}${CELL}
void main(){vec3 c=vec3(0);float m=0.,w=0.;for(int j=0;j<16;j++){vec2 s=vec2(j&3,j>>2)/4.-.375;vec2 p=(q+s*dFdx(q.x))*uRO,f;int i=idx(p,f);if(i<0){w+=1.;continue;}
 int k=mval(i);float h=h1(vec2(tx(i))*.37+.11);c+=page(texelFetch(uLight,tx(i),0).r,k&15)*(.035+1.25*pow(h,9.));m+=float((k>>4)&1)*.86;w+=1.;}
 o=vec4(sqrt(c/w),m/w);}`;
const GROUND=`#version 300 es
precision highp float;precision highp int;precision highp sampler2D;precision highp sampler2DArray;in vec2 q;out vec4 o;
uniform vec3 uEye,uL;uniform mat3 uB;uniform vec2 uT,uOff;uniform float uPx,uMark,uGrow,uTime,uLamp;uniform vec3 uLC;uniform float uLK;uniform float uTh[8];uniform int uFocus;uniform float uFocusA;
uniform sampler2D uBake,uSlot;uniform sampler2DArray uSheet;${PAL}${CELL}
float ln(float d,float w,float a){return 1.-smoothstep(w-a,w+a,abs(d));}
vec3 sky(vec3 d){vec2 s=d.xy/(1.+abs(d.z));vec3 c=NIGHT*(.75+.55*vn(s*3.+2.));c+=vec3(.10,.055,.115)*pow(vn(s*2.1+7.)*vn(s*5.3+1.),1.5)*1.5+vec3(.02,.06,.11)*pow(vn(s*2.7+21.),3.);
 for(int k=0;k<2;k++){float z=k==0?70.:150.;vec2 g=s*z+float(k)*13.,i=floor(g),f=fract(g)-.5;float h=h1(i+.5);vec2 j=vec2(h1(i+3.1),h1(i+8.7))-.5;float r=length(f-j*.7),tw=.7+.3*sin(uTime*(.6+h*2.)+h*60.);c+=mix(vec3(1.,.86,.66),vec3(.72,.82,1.),h1(i+5.))*step(.83,h)*exp(-r*r*(k==0?900.:420.))*tw*(k==0?.9:.5);}return c;}
void main(){vec3 rd=normalize(uB*vec3((q-uOff)*uT,-1.));vec3 V=-rd;vec3 c=sky(rd);if(rd.z>-.004){o=vec4(c,1);return;}
 float t=-uEye.z/rd.z;vec2 p=uEye.xy+rd.xy*t;float uw=t*uPx,uwr=uw/max(.25,-rd.z),r=length(p),a=max(uw,.02);
 // light spilling from the disc into the dark
 float lit=smoothstep(0.,1.,uGrow);c+=vec3(.42,.22,.075)*exp(-max(r-uRO,0.)/95.)*.55*lit+vec3(.10,.09,.20)*exp(-max(r-uRO,0.)/420.)*.5*lit;
 if(r<R0-.5){float e=r/R0;c=vec3(.016,.024,.062)+LIGHT*(.75*exp(-e*e*26.)+.16*exp(-e*3.5));}
 else if(r<uRO){
  vec2 f;int i=idx(p,f);vec3 near=LAPD*.35,far;float fb=smoothstep(.16,.30,uw);
  if(fb>0.){vec4 b=textureGrad(uBake,p/uRO*.5+.5,vec2(uw/uRO*.5,0),vec2(0,uwr/uRO*.5));far=b.rgb*b.rgb;far=pow(far,vec3(1.18))*vec3(1.22,1.06,1.12)*2.7;float l=dot(far,vec3(.33));far=mix(far,l*vec3(.13,.24,.62)+vec3(.0,.004,.018),uMark*.96);far+=LIGHT*pow(b.a,.9)*2.1*uMark;
   far*=1.+.35*exp(-(r-R0)/70.)+.55*exp((r-uRO)/16.);}
  if(fb<1.){
   if(i>=0){int mm=mval(i),m=mm>>4;bool tall=(m&8)!=0;float hx=tall?.255:.472;vec2 e=abs(f-.5);float ax=uw/1.42*.7,ay=uwr*.7;
    float in_=(1.-smoothstep(hx-ax,hx+ax*.3,e.x))*(1.-smoothstep(.46-ay,.46+ay*.3,e.y));
    vec2 u=vec2((f.x-.5)/(2.*hx)+.5,.5-(f.y-.5)/.92);u=clamp(u,.0,1.);
    float L=texelFetch(uLight,tx(i),0).r;int ch=i/4096;float sl=texelFetch(uSlot,ivec2(ch,0),0).r*255.;
    if(sl<250.){int j=i%4096;vec2 b=(vec2(j%64,j/64)*12.+.5+u*11.)/768.;float L2=textureGrad(uSheet,vec3(b,floor(sl+.5)),vec2(0),vec2(0)).r;L=mix(L2,L,smoothstep(.10,.22,uw));}
    vec3 pc=page(L,mm&15);float h=h1(vec2(tx(i))*.37+.11);pc*=vec3(1.04,.97,.86)*(.50+.55*h*h);
    float glw=exp(-max(max(e.x-hx,0.)*1.42,max(e.y-.46,0.))*34.);
    pc=mix(pc,pc*vec3(.10,.19,.52),uMark*.93*(1.-float(m&1)));if((m&1)!=0)pc=mix(pc,LIGHT*(.3+1.1*L),uMark*.8);
    near=mix(pc*.10*glw+LAPD*.25,pc,in_);if(i==uFocus)near=mix(near,LAPD*.3,uFocusA*in_);}}
  c=mix(near,far,fb);
  for(int k=0;k<8;k++)if(uTh[k]>0.){float w=clamp(uw*.6,.05,.55);c+=LIGHT*ln(r-uTh[k],w,a*.7)*.55;}
  if(uGrow<1.){float e=mix(R0,uRO+4.,uGrow),s=smoothstep(e-60.,e,r);c*=1.-s;c+=LIGHT*exp(-pow((r-e+22.)/20.,2.))*1.3*(1.-uGrow);}
 }
 // the lamp that is held over one page
 if(uLamp>0.){vec2 z=(p-uLC.xy)/uLC.z;c*=mix(1.,.03+uLK*exp(-dot(z,z)*1.5),uLamp);}
 o=vec4(c,1);}`;
// ---- things that stand on the ground
const OBJV=`#version 300 es
precision highp float;uniform mat4 uVP;uniform vec3 uO,uX,uY;uniform float uS;`;
const PAGEV=OBJV+`layout(location=0)in vec2 a;uniform vec2 uWH;uniform float uZ,uCurl;out vec2 u;out vec3 n;out vec3 w;
float hz(float x){float e=max(0.,abs(x)-.15);return uCurl*(e*e*1.3);}
void main(){u=vec2(a.x,1.-a.y);vec2 p=(a-.5)*uWH;float z=uZ+hz(a.x-.5)*uWH.x;float d=(hz(a.x-.49)-hz(a.x-.51))/.02;vec3 N=normalize(cross(uX,uY)-uX*d);n=N;w=uO+uX*p.x+uY*p.y+vec3(0,0,z);gl_Position=uVP*vec4(w,1);}`;
const PAGEF=`#version 300 es
precision highp float;in vec2 u;in vec3 n,w;out vec4 o;uniform vec3 uEye,uL;uniform sampler2D uTex,uHeat;uniform float uA,uHeatA,uScan,uBlank,uShade;uniform vec4 uRect;uniform float uRectA,uWash;${PAL}
void main(){float L=mix(texture(uTex,u).r,.93,uBlank);vec3 p=mix(vec3(.10,.085,.10),vec3(.960,.905,.785),smoothstep(.10,.97,L));
 vec2 lz=(u-.5)*vec2(1.,.8);float lamp=1.08-1.15*dot(lz,lz);float ik=1.-smoothstep(.42,.93,L);vec3 nt=vec3(.030,.038,.080)*(1.15-.9*dot(lz,lz))+vec3(1.,.66,.28)*ik*.42;float f=vn(u*vec2(420.,300.))*.5+vn(u*vec2(90.,70.))*.5;p*=.975+.05*f;
 float df=max(0.,dot(normalize(n),normalize(vec3(uL.xy*.5,1.))));p*=mix(.60,.95,df)*lamp*vec3(.93,.84,.72);p=mix(p,nt,uWash);
 if(uHeatA>0.){float h=texture(uHeat,u).r;float on=smoothstep(uScan+.02,uScan-.02,u.y);float e=smoothstep(.35,.65,h)*on*uHeatA;p=mix(p,p*vec3(1.02,.26,.24)+vec3(.10,.0,.01),e);float s=exp(-pow((u.y-uScan)*60.,2.))*step(uScan,1.)*uHeatA;p+=vec3(1.,.55,.5)*s*.8;}
 if(uRectA>0.){vec2 c=(uRect.xy+uRect.zw)*.5,h=(uRect.zw-uRect.xy)*.5,d=abs(u-c)-h;float out_=smoothstep(.0,.03,max(d.x*1.4,d.y));p=mix(p,p*vec3(.21,.20,.25),out_*uRectA*.86);}
 float sh=1.-uShade*.0;float eg=min(min(u.x,1.-u.x)*1.3,min(u.y,1.-u.y));p+=vec3(1.,.66,.30)*exp(-eg*260.)*.55;o=vec4(p*sh,uA);}`;
const SHF=`#version 300 es
precision highp float;in vec2 u;in vec3 n,w;out vec4 o;uniform float uA;uniform vec2 uWH;void main(){vec2 d=abs(u-.5)*1.28*uWH-uWH*.5;float e=length(max(d,0.))+min(max(d.x,d.y),0.);o=vec4(vec3(1.,.60,.24)*.55,uA*exp(-max(e,0.)*22.)*(1.-smoothstep(.06,.14,e)));}`;
// trees: one mesh, every vertex knows its tree's foot, its branch's start and when it is born
const TREEV=OBJV+`layout(location=0)in vec3 a;layout(location=1)in vec3 ax;layout(location=2)in vec4 t;layout(location=3)in vec3 nn;uniform float uG,uUp,uSh;uniform vec3 uL;out vec3 n,w;out float k;
vec3 st(vec3 p){float s=sin(uUp),c=cos(uUp);return vec3(p.x,p.y*c-p.z*s,p.y*s+p.z*c);}
void main(){float g=clamp((uG-t.z-t.w*1.0)*3.2,0.,1.);g=1.-pow(1.-g,3.);vec3 p=mix(ax,a,g);if(g<=0.)p=vec3(0);p=st(p);vec3 N=st(nn);float sway=sin(uG*2.1+t.x*9.+t.y*5.)*.0;
 p.xy+=t.xy;p.z+=.004;if(uSh>0.){vec3 l=normalize(vec3(-.50,.62,1.05));p.xy-=l.xy/l.z*p.z*uSh;p.z=.0022;}
 w=uO+uX*p.x+uY*p.y+vec3(0,0,p.z+uS);n=normalize(uX*N.x+uY*N.y+vec3(0,0,1)*N.z);k=nn.x==9.?1.:0.;gl_Position=uVP*vec4(w,1);}`;
const TREEF=`#version 300 es
precision highp float;in vec3 n,w;in float k;out vec4 o;uniform vec3 uEye,uL,uO;uniform float uSh,uA;uniform int uKind;${PAL}
void main(){if(uSh>0.){o=vec4(1.,.56,.20,uA*.62);return;}vec3 V=normalize(uEye-w),N=normalize(n);if(dot(N,V)<0.)N=-N;vec3 L=normalize(vec3(uL.xy*.6,1.));float d=max(0.,dot(N,L));vec3 c;
 float rim=pow(1.-max(dot(N,V),0.),2.);if(uKind==1)c=vec3(.62,1.,.86)*(.85+.5*d)+.35*rim;else c=vec3(1.,.66,.26)*(.66+.66*d)+vec3(1.,.82,.5)*rim*.6;o=vec4(c,uA);}`;
// pins and lettered plaques
const PINV=OBJV+`layout(location=0)in vec2 a;layout(location=1)in vec4 c;layout(location=2)in vec2 m;uniform float uG,uHot,uBeam,uPxl;uniform vec2 uRes;uniform vec4 uOn;out vec2 u;flat out float kd;out float al;
void main(){float g=clamp(uG*1.9-m.y*.9,0.,1.);g=1.-pow(1.-g,3.);float hot=c.w==uHot?1.:0.;al=g*uOn[int(m.x)];kd=m.x;u=a;vec4 b=uVP*vec4(c.xy+uO.xy,0,1),t=uVP*vec4(c.xy+uO.xy,uS*g,1);
 if(uBeam>.5){vec4 p=mix(b,t,a.y*.5+.5);p.xy+=vec2(a.x*(2.6+hot*1.5)*uPxl/uRes.x*2.*p.w,0);gl_Position=p;}else{t.xy+=a*(30.+14.*hot)*uPxl/uRes*2.*t.w;gl_Position=t;}if(al<=0.)gl_Position=vec4(2,2,2,1);}`;
const PINF=`#version 300 es
precision highp float;in vec2 u;flat in float kd;in float al;out vec4 o;uniform float uBeam;
void main(){vec3 c=kd<.5?vec3(.20,1.,.62):kd<1.5?vec3(1.,.34,.52):kd<2.5?vec3(1.,.70,.20):vec3(.38,.62,1.);if(uBeam>.5){float y=u.y*.5+.5;o=vec4(c*(1.-abs(u.x))*mix(.15,.9,y)*al,1);return;}
 vec2 p=u*30.;float d=kd<.5?max(abs(p.x)*.9+p.y*.5,-p.y)-4.4:kd<1.5?max(abs(p.x),abs(p.y))-5.6:kd<2.5?length(p)-6.6:abs(p.x)+abs(p.y)-8.2;float r=length(u);float k=1.-smoothstep(-.8,.8,d);float in_=1.-smoothstep(-.8,.8,d+3.2);
 vec3 q=c*k*.85+vec3(1)*in_*.55*k;q+=c*exp(-max(d,0.)*.20)*.34*(1.-smoothstep(.7,1.,r));o=vec4(q*al,1);}`;
// ornament, drawn in points of light
const PTV=`#version 300 es
precision highp float;layout(location=0)in vec3 a;layout(location=1)in vec3 c;layout(location=2)in vec4 m;uniform mat4 uVP;uniform vec2 uOrg;uniform float uForm,uPs,uT2,uMin,uA;uniform float uDome;out vec3 k;
void main(){float e=clamp(uForm*1.7-m.x*.7,0.,1.);e=1.-pow(1.-e,3.);vec3 p=a;if(m.z>.5)p.z*=uDome;float w=(1.-e)*(1.6+m.w*1.5),s=sin(w),q=cos(w);p.xy=mat2(q,s,-s,q)*p.xy*(1.+(1.-e)*(.5+m.w));p.z+=(1.-e)*(m.x-.35)*1100.+sin(uT2*.5+m.x*50.)*(m.z>1.5?9.:.7);
 gl_Position=uVP*vec4(p.xy-uOrg,p.z,1);float z=m.y*uPs/gl_Position.w;gl_PointSize=clamp(z,uMin,uMin*7.);float tw=.72+.28*sin(uT2*(.5+m.w*1.8)+m.x*80.);k=c*tw*uA*min(1.,.35+z/uMin)*smoothstep(0.,.25,e);}`;
const PTF=`#version 300 es
precision highp float;in vec3 k;out vec4 o;void main(){vec2 p=gl_PointCoord*2.-1.;float r=dot(p,p);if(r>1.)discard;o=vec4(k*(exp(-r*3.2)-.04),1);}`;
const DOWN=`#version 300 es
precision highp float;in vec2 q;out vec4 o;uniform sampler2D uTex;uniform float uCut;void main(){vec2 u=q*.5+.5,d=.5/vec2(textureSize(uTex,0));vec3 c=vec3(0);for(int i=0;i<4;i++)c+=min(texture(uTex,u+d*2.*vec2(i&1,i>>1)-d).rgb,vec3(6.));c*=.25;float l=max(c.r,max(c.g,c.b));if(uCut>0.)c*=smoothstep(uCut,uCut+.7,l)*.9+.02;o=vec4(c,1);}`;
const UPS=`#version 300 es
precision highp float;in vec2 q;out vec4 o;uniform sampler2D uTex;uniform float uCut;void main(){vec2 u=q*.5+.5,d=1./vec2(textureSize(uTex,0));vec3 c=texture(uTex,u).rgb*4.;c+=(texture(uTex,u+vec2(d.x,0)).rgb+texture(uTex,u-vec2(d.x,0)).rgb+texture(uTex,u+vec2(0,d.y)).rgb+texture(uTex,u-vec2(0,d.y)).rgb)*2.;c+=texture(uTex,u+d).rgb+texture(uTex,u-d).rgb+texture(uTex,u+vec2(d.x,-d.y)).rgb+texture(uTex,u+vec2(-d.x,d.y)).rgb;o=vec4(c/16.,1);}`;
const LAST=`#version 300 es
precision highp float;in vec2 q;out vec4 o;uniform sampler2D uTex,uBl;uniform vec2 uOff;uniform float uBloom;const vec3 uL=vec3(0,0,1);${PAL}
void main(){vec2 u=q*.5+.5;vec3 c=texture(uTex,u).rgb+texture(uBl,u).rgb*uBloom;vec2 v=q-uOff*.6;c*=1.-.13*dot(v,v);vec3 x=max(c-.72,0.);c=min(c,vec3(.72))+.28*x/(x+.32);o=vec4(c+(h1(gl_FragCoord.xy*.37)-.5)*.014,1);}`;
const TILEV=OBJV+`layout(location=0)in vec3 a;layout(location=1)in vec3 nn;layout(location=2)in vec4 c;layout(location=3)in vec4 m;uniform vec2 uWH;uniform float uSh;out vec3 n,w;out vec2 u;flat out vec4 mm;void main(){vec3 p=a*vec3(uWH,uWH.x*.20);float fl=c.w;float cs=cos(fl),sn=sin(fl);p=vec3(p.x*cs+p.z*sn,p.y,-p.x*sn+p.z*cs);vec3 N=vec3(nn.x*cs+nn.z*sn,nn.y,-nn.x*sn+nn.z*cs);p+=vec3(c.xy,c.z);if(uSh>0.){p.xy+=vec2(.30,-.42)*p.z*uSh;p.z=.0025;}
 w=uO+uX*p.x+uY*p.y+vec3(0,0,p.z+uS);n=uX*N.x+uY*N.y+vec3(0,0,1)*N.z;u=nn.z>.5?a.xy*vec2(1,-1)+.5:vec2(-1);mm=m;gl_Position=uVP*vec4(w,1);}`;
const TILEF=`#version 300 es
precision highp float;in vec3 n,w;in vec2 u;flat in vec4 mm;out vec4 o;uniform vec3 uEye,uL,uO;uniform sampler2D uTex;uniform float uSh,uA;${PAL}
void main(){if(uSh>0.){o=vec4(.0,.0,.01,uA*mm.w);return;}vec3 V=normalize(uEye-w),N=normalize(n),L=normalize(vec3(uL.xy*.7,1.));float d=max(0.,dot(N,L));vec3 g=vec3(.98,.66,.22)*(.60+.36*d),iv=vec3(.060,.078,.155)*(.55+.75*d)+vec3(.5,.6,1.)*pow(1.-max(dot(N,V),0.),3.)*.25,c=mix(iv,g,mm.y);
 if(u.x>=0.){float gi=mm.x;vec2 at=(vec2(mod(gi,8.),floor(gi/8.))+clamp(u,0.,1.))/vec2(8.,5.);float k=texture(uTex,at).r;vec2 e=abs(u-.5);float fr=smoothstep(.445,.452,max(e.x,e.y))-smoothstep(.472,.479,max(e.x,e.y));c=mix(c,mix(vec3(.62,.45,.20),vec3(.45,.24,.03),mm.y),fr*.8);c=mix(c,mix(vec3(1.,.93,.80),mix(vec3(.10,.05,.02),vec3(.55,.0,.06),mm.z),mm.y),k);}else c*=mix(vec3(.72,.62,.44),vec3(.9),mm.y);
 o=vec4(c,uA*mm.w);}`;

let g,cv,P={},tex={},buf={},Q={w:1,h:1},ready=false,bakeN=4096,hdr=false,F=null;
const S={cam:null,mark:0,grow:1,dim:1,focus:-1,focusA:0,lamp:0,lc:[0,0,1],lk:.8,form:1,orn:1,dome:1,on:[1,1,1,1],px:1,light:[.3,.5,.81],pages:[],trees:[],pins:0,pinHot:-1,tiles:null,th:[]};
function prog(v,f){const p=g.createProgram();for(const[t,s]of[[g.VERTEX_SHADER,v],[g.FRAGMENT_SHADER,f]]){const h=g.createShader(t);g.shaderSource(h,s);g.compileShader(h);if(!g.getShaderParameter(h,g.COMPILE_STATUS)&&!g.isContextLost())throw Error(g.getShaderInfoLog(h));g.attachShader(p,h)}g.linkProgram(p);if(!g.getProgramParameter(p,g.LINK_STATUS))throw Error(g.getProgramInfoLog(p));const u={};for(let i=0,n=g.getProgramParameter(p,g.ACTIVE_UNIFORMS);i<n;i++){const a=g.getActiveUniform(p,i).name.replace('[0]','');u[a]=g.getUniformLocation(p,a)}return{p,u}}
function T(w,h,ifmt,fmt,type,data,flt){const t=g.createTexture();g.bindTexture(g.TEXTURE_2D,t);g.pixelStorei(g.UNPACK_ALIGNMENT,1);data&&data.nodeType||data instanceof ImageBitmap?g.texImage2D(g.TEXTURE_2D,0,ifmt,fmt,type,data):g.texImage2D(g.TEXTURE_2D,0,ifmt,w,h,0,fmt,type,data||null);for(const[k,v]of[[g.TEXTURE_MIN_FILTER,flt],[g.TEXTURE_MAG_FILTER,flt===g.LINEAR_MIPMAP_LINEAR?g.LINEAR:flt],[g.TEXTURE_WRAP_S,g.CLAMP_TO_EDGE],[g.TEXTURE_WRAP_T,g.CLAMP_TO_EDGE]])g.texParameteri(g.TEXTURE_2D,k,v);return t}
function init(c){cv=c;g=c.getContext('webgl2',{antialias:false,alpha:false,depth:false,powerPreference:'high-performance'});if(!g)return false;
 P.bake=prog(V0,BAKE);P.ground=prog(V0,GROUND);P.page=prog(PAGEV,PAGEF);P.shadow=prog(PAGEV,SHF);P.tree=prog(TREEV,TREEF);P.pin=prog(PINV,PINF);P.pt=prog(PTV,PTF);P.down=prog(V0,DOWN);P.ups=prog(V0,UPS);P.last=prog(V0,LAST);hdr=!!g.getExtension('EXT_color_buffer_float')&&!!g.getExtension('EXT_float_blend')|!!g.getExtension('EXT_color_buffer_float');P.tile=prog(TILEV,TILEF);
 buf.none=g.createVertexArray();
 // page sheet
 const a=[],X=40,Y=8;for(let y=0;y<Y;y++)for(let x=0;x<X;x++)for(const[i,j]of[[0,0],[1,0],[0,1],[0,1],[1,0],[1,1]])a.push((x+i)/X,(y+j)/Y);buf.sheet=vao([[new Float32Array(a),2,0]]);buf.sheetN=a.length/2;return true}
function vao(list,dyn){const v=g.createVertexArray();g.bindVertexArray(v);v.b=[];list.forEach(([d,n,div],i)=>{const b=g.createBuffer();g.bindBuffer(g.ARRAY_BUFFER,b);g.bufferData(g.ARRAY_BUFFER,d,dyn&&div?g.DYNAMIC_DRAW:g.STATIC_DRAW);g.enableVertexAttribArray(i);g.vertexAttribPointer(i,n,g.FLOAT,false,0,0);if(div)g.vertexAttribDivisor(i,1);v.b.push(b)});g.bindVertexArray(null);return v}
const SL=matchMedia('(max-width:700px)').matches?28:56;
function data(light,marks,w,h,th){S.th=th;tex.W=w;tex.light=T(0,0,g.R8,g.RED,g.UNSIGNED_BYTE,light,g.NEAREST);tex.marks=T(0,0,g.R8,g.RED,g.UNSIGNED_BYTE,marks,g.NEAREST);
 const r=new Float32Array(1024*4);rings.forEach(([c,s],k)=>{r[k*4]=c;r[k*4+1]=s});tex.ring=T(1024,1,g.RGBA32F,g.RGBA,g.FLOAT,r,g.NEAREST);
 tex.slotD=new Uint8Array(1024).fill(255);tex.slot=T(1024,1,g.R8,g.RED,g.UNSIGNED_BYTE,tex.slotD,g.NEAREST);
 tex.sheet=g.createTexture();g.bindTexture(g.TEXTURE_2D_ARRAY,tex.sheet);g.texStorage3D(g.TEXTURE_2D_ARRAY,1,g.R8,768,768,SL);for(const k of[g.TEXTURE_MIN_FILTER,g.TEXTURE_MAG_FILTER])g.texParameteri(g.TEXTURE_2D_ARRAY,k,g.LINEAR);for(const k of[g.TEXTURE_WRAP_S,g.TEXTURE_WRAP_T])g.texParameteri(g.TEXTURE_2D_ARRAY,k,g.CLAMP_TO_EDGE);
 bakeN=Math.min(g.getParameter(g.MAX_TEXTURE_SIZE),SL<50?2048:4096);tex.bake=T(bakeN,bakeN,g.RGBA8,g.RGBA,g.UNSIGNED_BYTE,null,g.LINEAR_MIPMAP_LINEAR);const ax=g.getExtension('EXT_texture_filter_anisotropic');if(ax)g.texParameterf(g.TEXTURE_2D,ax.TEXTURE_MAX_ANISOTROPY_EXT,8);
 const fb=g.createFramebuffer();g.bindFramebuffer(g.FRAMEBUFFER,fb);g.framebufferTexture2D(g.FRAMEBUFFER,g.COLOR_ATTACHMENT0,g.TEXTURE_2D,tex.bake,0);g.viewport(0,0,bakeN,bakeN);g.disable(g.DEPTH_TEST);g.disable(g.BLEND);g.useProgram(P.bake.p);cellU(P.bake.u);g.bindVertexArray(buf.none);
 // in strips, so that a slow card does not stop on one long job
 g.enable(g.SCISSOR_TEST);for(let y=0;y<bakeN;y+=512){g.scissor(0,y,bakeN,512);g.drawArrays(g.TRIANGLES,0,3)}g.disable(g.SCISSOR_TEST);g.bindFramebuffer(g.FRAMEBUFFER,null);g.deleteFramebuffer(fb);g.bindTexture(g.TEXTURE_2D,tex.bake);g.generateMipmap(g.TEXTURE_2D);ready=true}
function bind(u,k,t,tg){g.activeTexture(g.TEXTURE0+k);g.bindTexture(tg||g.TEXTURE_2D,t);g.uniform1i(u,k)}
function cellU(u){bind(u.uRing,0,tex.ring);bind(u.uLight,1,tex.light);bind(u.uMarks,2,tex.marks);g.uniform1i(u.uN,N);g.uniform1i(u.uK,K);g.uniform1i(u.uW,tex.W);g.uniform1f(u.uRO,RO)}
// ---- thumbnails, fetched only for what is in view
const lay=Array(SL).fill(null),busy=new Set,dead=new Set;let tick=0;
function want(list){tick++;let n=0;for(const c of list){const l=lay.findIndex(x=>x&&x.c===c);if(l>=0){lay[l].t=tick;continue}if(busy.has(c)||dead.has(c)||busy.size>5||++n>6)continue;busy.add(c);
  fetch(`t/${c}.webp`).then(r=>{if(!r.ok)throw 0;return r.blob()}).then(b=>createImageBitmap(b)).then(im=>{let k=lay.findIndex(x=>!x);if(k<0){k=0;lay.forEach((x,i)=>{if(x.t<lay[k].t)k=i});tex.slotD[lay[k].c]=255}lay[k]={c,t:tick};tex.slotD[c]=k;g.activeTexture(g.TEXTURE9);g.bindTexture(g.TEXTURE_2D_ARRAY,tex.sheet);g.pixelStorei(g.UNPACK_ALIGNMENT,1);g.texSubImage3D(g.TEXTURE_2D_ARRAY,0,0,0,k,768,768,1,g.RED,g.UNSIGNED_BYTE,im);g.bindTexture(g.TEXTURE_2D,tex.slot);g.texSubImage2D(g.TEXTURE_2D,0,0,0,1024,1,g.RED,g.UNSIGNED_BYTE,tex.slotD);S.dirty=1}).catch(()=>dead.add(c)).finally(()=>busy.delete(c))}}
// ---- camera
const sub=(a,b)=>[a[0]-b[0],a[1]-b[1],a[2]-b[2]],crs=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],nrm=a=>{const l=Math.hypot(...a)||1;return a.map(x=>x/l)},dt=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2];
function camera(c,w,h){const f=1/Math.tan(c.fov/2),as=w/h,cp=Math.cos(c.pitch),sp=Math.sin(c.pitch),up=[Math.cos(c.up),Math.sin(c.up)],tz=c.z||0;
 const eye=[-up[0]*sp*c.d,-up[1]*sp*c.d,tz+cp*c.d],F=nrm(sub([0,0,tz],eye)),R=[up[1],-up[0],0],U=crs(R,F);const ny=.02*c.d,fa=c.d*9+60;const ox=c.ox||0,oy=c.oy||0;
 const V=[R[0],U[0],-F[0],0,R[1],U[1],-F[1],0,R[2],U[2],-F[2],0,-dt(R,eye),-dt(U,eye),dt(F,eye),1];const Pm=[f/as,0,0,0,0,f,0,0,-ox,-oy,(fa+ny)/(ny-fa),-1,0,0,2*fa*ny/(ny-fa),0];
 const M=new Float32Array(16);for(let i=0;i<4;i++)for(let j=0;j<4;j++)M[i*4+j]=Pm[j]*V[i*4]+Pm[4+j]*V[i*4+1]+Pm[8+j]*V[i*4+2]+Pm[12+j]*V[i*4+3];
 return{org:[c.x,c.y],eyeR:eye,eye:[eye[0]+c.x,eye[1]+c.y,eye[2]],M,B:new Float32Array([...R,...U,-F[0],-F[1],-F[2]]),T:[as/f,1/f],off:[ox,oy],px:2/f/h,R,U,F}}
function project(q){const p=[q[0]-S.v.org[0],q[1]-S.v.org[1],q[2]];const m=S.v.M,w=m[3]*p[0]+m[7]*p[1]+m[11]*p[2]+m[15];return[(m[0]*p[0]+m[4]*p[1]+m[8]*p[2]+m[12])/w*.5+.5,.5-(m[1]*p[0]+m[5]*p[1]+m[9]*p[2]+m[13])/w*.5,w]}
function ray(x,y){const v=S.v,a=(x*2-1-v.off[0])*v.T[0],b=(1-y*2-v.off[1])*v.T[1],B=v.B;return{o:v.eye,d:nrm([B[0]*a+B[3]*b-B[6],B[1]*a+B[4]*b-B[7],B[2]*a+B[5]*b-B[8]])}}
function onGround(x,y,z=0){const r=ray(x,y);if(r.d[2]>-1e-4)return null;const t=(z-r.o[2])/r.d[2];return[r.o[0]+r.d[0]*t,r.o[1]+r.d[1]*t]}
function common(u){g.uniformMatrix4fv(u.uVP,false,S.v.M);g.uniform3fv(u.uEye,S.v.eyeR);g.uniform3fv(u.uL,S.light)}
function frame(u,o){g.uniform3fv(u.uO,[o.x-S.v.org[0],o.y-S.v.org[1],0]);g.uniform3fv(u.uX,[...o.rt,0]);g.uniform3fv(u.uY,[...o.up,0])}
function draw(w,h,time){Q.w=w;Q.h=h;S.v=camera(S.cam,w,h);if(!ready)return;target(w,h);g.bindFramebuffer(g.FRAMEBUFFER,F.ms);g.viewport(0,0,w,h);g.depthMask(true);g.clear(g.DEPTH_BUFFER_BIT|g.STENCIL_BUFFER_BIT);g.disable(g.DEPTH_TEST);g.disable(g.BLEND);
 let u=P.ground.u;g.useProgram(P.ground.p);cellU(u);common(u);g.uniform3fv(u.uEye,S.v.eye);g.uniformMatrix3fv(u.uB,false,S.v.B);g.uniform2fv(u.uT,S.v.T);g.uniform2fv(u.uOff,S.v.off);g.uniform1f(u.uPx,S.v.px);g.uniform1f(u.uMark,S.mark);g.uniform1f(u.uGrow,S.grow);g.uniform1f(u.uLamp,S.lamp);g.uniform3fv(u.uLC,S.lc);g.uniform1f(u.uLK,S.lk);g.uniform1f(u.uTime,time);g.uniform1fv(u.uTh,S.th.concat(Array(8).fill(0)).slice(0,8));g.uniform1i(u.uFocus,S.focus);g.uniform1f(u.uFocusA,S.focusA);bind(u.uBake,3,tex.bake);bind(u.uSlot,4,tex.slot);bind(u.uSheet,5,tex.sheet,g.TEXTURE_2D_ARRAY);g.bindVertexArray(buf.none);g.drawArrays(g.TRIANGLES,0,3);
 g.enable(g.BLEND);g.blendFunc(g.SRC_ALPHA,g.ONE_MINUS_SRC_ALPHA);g.enable(g.DEPTH_TEST);g.depthFunc(g.LEQUAL);
 for(const p of S.pages)if(p.a>0&&(p.tex||p.blank)){const wh=[p.w,p.h];for(const s of[1,0]){const q=s?P.shadow:P.page;u=q.u;g.useProgram(q.p);common(u);frame(u,p.at);g.uniform1f(u.uA,s?p.a*.42*p.lift:p.a);g.uniform2f(u.uWH,...(s?[p.w*1.28,p.h*1.28]:wh));g.uniform1f(u.uCurl,s?0:p.curl);g.uniform1f(u.uZ,s?.0006:p.z);
   if(s){g.uniform2f(u.uWH,p.w*1.28,p.h*1.28);g.depthMask(false);const o={...p.at,x:p.at.x+(.03+p.z*.3)*p.lift,y:p.at.y-(.04+p.z*.4)*p.lift};frame(u,o)}else{g.uniform1f(u.uBlank,p.blank?1:0);g.uniform1f(u.uWash,p.wash||0);bind(u.uTex,6,p.tex||tex.light);bind(u.uHeat,7,p.heat||tex.light);g.uniform1f(u.uHeatA,p.heat?p.heatA||0:0);g.uniform1f(u.uScan,p.scan??1.1);g.uniform4fv(u.uRect,p.rect||[0,0,1,1]);g.uniform1f(u.uRectA,p.rect?p.rectA||0:0)}
   g.bindVertexArray(buf.sheet);g.drawArrays(g.TRIANGLES,0,buf.sheetN);g.depthMask(true)}}
 for(const t of S.trees)if(t.a>0&&t.g>0){u=P.tree.u;g.useProgram(P.tree.p);common(u);frame(u,t.at);g.uniform1f(u.uS,t.z||0);g.uniform1f(u.uG,t.g);g.uniform1f(u.uUp,t.up);g.bindVertexArray(t.vao);
   g.enable(g.STENCIL_TEST);g.stencilFunc(g.EQUAL,0,255);g.stencilOp(g.KEEP,g.KEEP,g.INCR);g.depthMask(false);g.uniform1f(u.uSh,1);g.uniform1f(u.uA,.27*t.a*Math.min(1,t.up*1.4));g.drawArrays(g.TRIANGLES,0,t.n);g.depthMask(true);g.disable(g.STENCIL_TEST);
   g.uniform1f(u.uSh,0);g.uniform1f(u.uA,t.a);g.uniform1i(u.uKind,0);g.drawArrays(g.TRIANGLES,0,t.ng);g.uniform1i(u.uKind,1);g.drawArrays(g.TRIANGLES,t.ng,t.n-t.ng)}
 if(S.tiles&&S.tiles.a>0){const t=S.tiles;u=P.tile.u;g.useProgram(P.tile.p);common(u);frame(u,t.at);g.uniform1f(u.uS,t.z||0);g.uniform2fv(u.uWH,t.wh);g.uniform1f(u.uA,t.a);bind(u.uTex,6,t.tex);g.bindVertexArray(t.vao);g.bindBuffer(g.ARRAY_BUFFER,t.vao.b[2]);g.bufferSubData(g.ARRAY_BUFFER,0,t.pos);g.bindBuffer(g.ARRAY_BUFFER,t.vao.b[3]);g.bufferSubData(g.ARRAY_BUFFER,0,t.st);
   g.enable(g.STENCIL_TEST);g.stencilFunc(g.EQUAL,0,255);g.stencilOp(g.KEEP,g.KEEP,g.INCR);g.depthMask(false);g.uniform1f(u.uSh,1);g.uniform1f(u.uA,.30*t.a);g.drawArraysInstanced(g.TRIANGLES,0,36,t.n);g.depthMask(true);g.disable(g.STENCIL_TEST);g.uniform1f(u.uSh,0);g.uniform1f(u.uA,t.a);g.drawArraysInstanced(g.TRIANGLES,0,36,t.n)}
 g.disable(g.DEPTH_TEST);g.blendFunc(g.ONE,g.ONE);
 if(S.orn>.01&&buf.orn){u=P.pt.u;g.useProgram(P.pt.p);g.uniformMatrix4fv(u.uVP,false,S.v.M);g.uniform2f(u.uOrg,S.v.org[0],S.v.org[1]);g.uniform1f(u.uForm,S.form);g.uniform1f(u.uPs,h/(2*S.v.T[1]));g.uniform1f(u.uT2,time);g.uniform1f(u.uMin,1.5*S.px);g.uniform1f(u.uA,S.orn);g.uniform1f(u.uDome,S.dome);g.bindVertexArray(buf.orn);g.drawArrays(g.POINTS,0,buf.ornN)}
 if(S.pins>0&&buf.pin){u=P.pin.u;g.useProgram(P.pin.p);common(u);g.uniform3fv(u.uO,[-S.v.org[0],-S.v.org[1],0]);g.uniform1f(u.uS,S.pinS);g.uniform1f(u.uG,S.pins);g.uniform1f(u.uHot,S.pinHot);g.uniform4fv(u.uOn,S.on);g.uniform1f(u.uPxl,S.px);g.uniform2f(u.uRes,w,h);g.bindVertexArray(buf.pin);for(const b of[1,0]){g.uniform1f(u.uBeam,b);g.drawArraysInstanced(g.TRIANGLES,0,6,buf.pinC)}}
 glow(w,h)}
function target(w,h){if(F&&F.w===w&&F.h===h)return;if(F){F.t.forEach(x=>{g.deleteTexture(x.t);g.deleteFramebuffer(x.f)});g.deleteFramebuffer(F.ms);g.deleteRenderbuffer(F.c);g.deleteRenderbuffer(F.d)}
 const I=hdr?g.RGBA16F:g.RGBA8,Y=hdr?g.HALF_FLOAT:g.UNSIGNED_BYTE,mk=(a,b)=>{const t=T(a,b,I,g.RGBA,Y,null,g.LINEAR),f=g.createFramebuffer();g.bindFramebuffer(g.FRAMEBUFFER,f);g.framebufferTexture2D(g.FRAMEBUFFER,g.COLOR_ATTACHMENT0,g.TEXTURE_2D,t,0);return{t,f,w:a,h:b}};g.activeTexture(g.TEXTURE9);F={w,h,t:[mk(w,h)]};for(let k=1;k<7;k++)F.t.push(mk(Math.max(2,w>>k),Math.max(2,h>>k)));
 const n=Math.min(4,g.getParameter(g.MAX_SAMPLES));F.ms=g.createFramebuffer();g.bindFramebuffer(g.FRAMEBUFFER,F.ms);F.c=g.createRenderbuffer();g.bindRenderbuffer(g.RENDERBUFFER,F.c);g.renderbufferStorageMultisample(g.RENDERBUFFER,n,I,w,h);g.framebufferRenderbuffer(g.FRAMEBUFFER,g.COLOR_ATTACHMENT0,g.RENDERBUFFER,F.c);F.d=g.createRenderbuffer();g.bindRenderbuffer(g.RENDERBUFFER,F.d);g.renderbufferStorageMultisample(g.RENDERBUFFER,n,g.DEPTH24_STENCIL8,w,h);g.framebufferRenderbuffer(g.FRAMEBUFFER,g.DEPTH_STENCIL_ATTACHMENT,g.RENDERBUFFER,F.d)}
function glow(w,h){g.bindFramebuffer(g.READ_FRAMEBUFFER,F.ms);g.bindFramebuffer(g.DRAW_FRAMEBUFFER,F.t[0].f);g.blitFramebuffer(0,0,w,h,0,0,w,h,g.COLOR_BUFFER_BIT,g.NEAREST);g.disable(g.BLEND);g.bindVertexArray(buf.none);let u=P.down.u;g.useProgram(P.down.p);
 for(let k=1;k<7;k++){const a=F.t[k];g.bindFramebuffer(g.FRAMEBUFFER,a.f);g.viewport(0,0,a.w,a.h);bind(u.uTex,6,F.t[k-1].t);g.uniform1f(u.uCut,k===1?.62:0);g.drawArrays(g.TRIANGLES,0,3)}
 u=P.ups.u;g.useProgram(P.ups.p);g.enable(g.BLEND);g.blendFunc(g.ONE,g.ONE);for(let k=5;k>0;k--){const a=F.t[k];g.bindFramebuffer(g.FRAMEBUFFER,a.f);g.viewport(0,0,a.w,a.h);bind(u.uTex,6,F.t[k+1].t);g.drawArrays(g.TRIANGLES,0,3)}g.disable(g.BLEND);
 g.bindFramebuffer(g.FRAMEBUFFER,null);g.viewport(0,0,w,h);u=P.last.u;g.useProgram(P.last.p);bind(u.uTex,6,F.t[0].t);bind(u.uBl,7,F.t[1].t);g.uniform2fv(u.uOff,S.v.off);g.uniform1f(u.uBloom,.30);g.drawArrays(g.TRIANGLES,0,3)}
// ---- builders
function pins(list){const c=[],m=[];list.forEach((p,i)=>{c.push(p.x,p.y,0,i);m.push(p.kind,p.r)});buf.pin=vao([[new Float32Array([-1,-1,1,-1,-1,1,-1,1,1,-1,1,1]),2,0],[new Float32Array(c),4,1],[new Float32Array(m),2,1]]);buf.pinC=list.length}
// petals, rays, a vault of sixteen-pointed stars and a rosette: some eighty thousand points
function ornament(few){let k=77;const rn=()=>(k=k*16807%2147483647)/2147483647,gs=()=>rn()+rn()-1;const A=[],C=[],M=[],GO=[1,.70,.30],CR=[1,.90,.70],RO_=[1,.34,.42],BL=[.50,.68,1];
 const put=(x,y,z,c,s=3,g=0,b=1)=>{A.push(x,y,z);const q=b*(.7+rn()*.6);C.push(c[0]*q,c[1]*q,c[2]*q);M.push(rn(),s*(.7+rn()*.7),g,rn())};const pol=(r,t,z,...o)=>put(r*Math.cos(t),r*Math.sin(t),z,...o);const q=few?.5:1,each=(n,f)=>{n=Math.round(n*q);for(let i=0;i<n;i++)f((i+rn()*.8)/n,i)};
 // rim
 for(const[r,n,c,b]of[[RO+3,5200,CR,1.1],[RO+9,3600,GO,.9]])each(n,u=>pol(r+gs()*.8,u*TAU,0,c,3,0,b));
 // two rows of petals
 const P=32,half=Math.PI/P;for(let i=0;i<P;i++){const t0=i/P*TAU,R1=RO+12,w=R1*Math.tan(half)*1.02;
  const arch=(H,W,o,c,n,b,s)=>each(n,u=>{const v=u*2-1,x=v*W,y=H*Math.pow(1-Math.pow(Math.abs(v),2.3),.62);const X=R1+o+y+gs()*.7,Y=x+gs()*.7,t=t0+half;put(X*Math.cos(t)-Y*Math.sin(t),X*Math.sin(t)+Y*Math.cos(t),y*.22,c,s||3,0,b)});
  arch(70,w,0,GO,330,1);arch(56,w*.80,2,CR,150,.6,2.4);
  {const t=t0;each(150,u=>{const v=u*2-1,x=v*w*.62,y=34+84*Math.pow(1-Math.abs(v),.8);const X=R1+y+gs(),Y=x+gs();put(X*Math.cos(t)-Y*Math.sin(t),X*Math.sin(t)+Y*Math.cos(t),y*.22,BL,3,0,.62)})}
  // flower
  {const t=t0+half,cx=R1+27;each(190,u=>{const a=u*TAU,r=(13+6*Math.cos(5*a))*(rn()<.55?1:Math.sqrt(rn()));const X=cx+r*Math.cos(a),Y=r*Math.sin(a);put(X*Math.cos(t)-Y*Math.sin(t),X*Math.sin(t)+Y*Math.cos(t),7,RO_,3,0,1.05)});each(14,()=>{const X=cx+gs()*3,Y=gs()*3;put(X*Math.cos(t)-Y*Math.sin(t),X*Math.sin(t)+Y*Math.cos(t),8,CR,4,0,1.3)})}
  // rays with beads
  for(const[t,a,b,c]of[[t0+half,84,210,GO],[t0,122,176,BL]]){each(70,u=>pol(R1+a+(b-a)*u,t+gs()*.0006,16*(1-u)+gs()*2,c,2.6,0,.85*(1-u*.7)));for(const z of[a+(b-a)*.34,a+(b-a)*.68])each(34,()=>{const d=rn()*TAU,r=4.6*Math.sqrt(rn()),X=R1+z+r*Math.cos(d),Y=r*Math.sin(d);put(X*Math.cos(t)-Y*Math.sin(t),X*Math.sin(t)+Y*Math.cos(t),10,CR,3,0,.9)})}}
 // the vault: star polygons lifted into a dome
 const W=RO-2,H=W*.40,dz=r=>H*Math.sqrt(Math.max(0,1-Math.pow(r/W,2)));for(const[m,c,b]of[[3,GO,1.9],[5,CR,1.35],[7,BL,2.0]])for(let i=0;i<16;i++){const a=i/16*TAU,e=a+m/16*TAU,x0=W*Math.cos(a),y0=W*Math.sin(a),x1=W*Math.cos(e),y1=W*Math.sin(e),L=Math.hypot(x1-x0,y1-y0),nx=(y0-y1)/L,ny=(x1-x0)/L;for(const sd of[-1,1])each(L/6.5,u=>{const o=sd*3.4+gs()*.8,x=x0+(x1-x0)*u+nx*o,y=y0+(y1-y0)*u+ny*o;put(x,y,dz(Math.hypot(x,y)),c,4.4,1,b)})}
 // rosette in the middle
 for(const[r,n,c]of[[R0-4,1500,CR],[R0-13,900,GO]])each(n,u=>pol(r+gs()*.5,u*TAU,1,c,2.6,0,.9));const ra=R0-16;for(const[m,c]of[[5,GO],[7,RO_],[3,BL]])for(let i=0;i<16;i++){const a=i/16*TAU,e=a+m/16*TAU;each(110,u=>put(mix_(ra*Math.cos(a),ra*Math.cos(e),u)+gs()*.4,mix_(ra*Math.sin(a),ra*Math.sin(e),u)+gs()*.4,3,c,2.3,0,.75))}
 // dust in the air, and a thinning cloud outside
 each(2600,()=>{const r=W*Math.sqrt(rn())*1.05,t=rn()*TAU;pol(r,t,20+rn()*H*1.3,rn()<.3?BL:GO,3,2,.55)});each(6500,()=>{const r=RO+80+Math.pow(rn(),1.9)*1500,t=rn()*TAU;pol(r,t,gs()*170*(r/RO),rn()<.35?BL:rn()<.2?RO_:GO,3,2,.62)});
 buf.orn=vao([[new Float32Array(A),3,0],[new Float32Array(C),3,0],[new Float32Array(M),4,0]]);buf.ornN=A.length/3}
const mix_=(a,b,t)=>a+(b-a)*t;
// trees: [{x,y,h,lean,r,l}] in the units and axes of the page
function grove(list){const ink=[],gd=[];const out=(arr,a,ax,t,n)=>arr.push([a,ax,t,n]);
 const tube=(arr,pts,r0,r1,foot,born,span)=>{const M=6,Rg=pts.map((p,i)=>{const q=pts[Math.min(i+1,pts.length-1)],o=pts[Math.max(i-1,0)],d=nrm(sub(q,o));const s=nrm(crs(d,Math.abs(d[2])<.9?[0,0,1]:[1,0,0])),b=crs(d,s),r=r0+(r1-r0)*i/(pts.length-1);return Array.from({length:M+1},(_,k)=>{const A=k/M*TAU,n=[0,1,2].map(j=>s[j]*Math.cos(A)+b[j]*Math.sin(A));return{p:p.map((x,j)=>x+n[j]*r),n}})});
  for(let i=0;i<pts.length-1;i++)for(let k=0;k<M;k++){for(const[a,b]of[[i,k],[i+1,k],[i,k+1],[i,k+1],[i+1,k],[i+1,k+1]]){const v=Rg[a][b];out(arr,v.p,pts[a?Math.max(0,a-1):0],[foot[0],foot[1],foot[2],born+span*a/pts.length],v.n)}}};
 const blob=(c,r,foot,born,dir)=>{const U=7,W=5,side=nrm(crs(dir,[0,0,1])),b=crs(dir,side);const pt=(i,j)=>{const t=j/W*Math.PI,f=i/U*TAU;const q=[Math.sin(t)*Math.cos(f)*.55,Math.sin(t)*Math.sin(f)*.34,-Math.cos(t)*1.25];const n=[0,1,2].map(k=>side[k]*q[0]+b[k]*q[1]+dir[k]*q[2]);return{p:n.map((x,k)=>c[k]+x*r),n:nrm(n)}};for(let i=0;i<U;i++)for(let j=0;j<W;j++)for(const[a,e]of[[0,0],[0,1],[1,0],[1,0],[0,1],[1,1]]){const v=pt(i+a,j+e);out(gd,v.p,c,[...foot,born],v.n)}};
 list.forEach((t,q)=>{const h=t.h,f=[t.x,t.y,t.delay??q*.05],ln=t.lean||0,tr=y=>[ln*y+Math.sin(y/h*3+q)*h*.012,y,Math.sin(y/h*2.4+q*2)*h*.02];tube(ink,[0,.2,.4,.6,.8,1].map(k=>tr(k*h)),h*.040,h*.020,f,0,.35);blob(tr(h*1.03),h*.050,f,.42,nrm([ln,1,0]));
  for(const[n,sd]of[[t.r,1],[t.l,-1]])for(let i=0;i<n;i++){const y=h*(n===1?.66:.93-(n>5?.74:.60)*i/(n-1||1)*Math.min(1,.42+n*.11)),L=h*(n>5?.30:.34)*(1+.10*Math.sin(i*2.3+q)),o=tr(y),zz=Math.sin(i*2.1+q*1.7+(sd>0?0:1.6))*.34;const B=[0,.34,.68,1].map(k=>[o[0]+sd*L*(k*.95),o[1]+L*(.42*k+.34*k*k),o[2]+L*zz*k]);const b=.20+.05*i;tube(ink,B,h*.021,h*.010,f,b,.16);blob(B[3],h*.036,f,b+.24,nrm(sub(B[3],B[2])))}});
 const all=ink.concat(gd),A=new Float32Array(all.length*3),X=new Float32Array(all.length*3),Tt=new Float32Array(all.length*4),Nn=new Float32Array(all.length*3);all.forEach((v,i)=>{A.set(v[0],i*3);X.set(v[1],i*3);Tt.set(v[2],i*4);Nn.set(v[3],i*3)});return{vao:vao([[A,3,0],[X,3,0],[Tt,4,0],[Nn,3,0]]),n:all.length,ng:ink.length,a:1,g:0,up:0}}
function free(t){if(t&&t.vao){t.vao.b.forEach(b=>g.deleteBuffer(b));g.deleteVertexArray(t.vao)}}
function tiles(n,glyph){const a=[],m=[];for(const[d,s]of[[0,1],[0,-1],[1,1],[1,-1],[2,1],[2,-1]])for(const[i,j]of[[-1,-1],[1,-1],[-1,1],[-1,1],[1,-1],[1,1]]){const p=[0,0,0],e=[0,0,0];e[d]=s;p[d]=s*.5;p[(d+1)%3]=i*.5;p[(d+2)%3]=j*.5;a.push(...p);m.push(...e)}const pos=new Float32Array(n*4),st=new Float32Array(n*4);return{n,pos,st,a:1,tex:T(0,0,g.R8,g.RED,g.UNSIGNED_BYTE,glyph,g.LINEAR_MIPMAP_LINEAR),vao:vao([[new Float32Array(a),3,0],[new Float32Array(m),3,0],[pos,4,1],[st,4,1]],1),mip:g.generateMipmap(g.TEXTURE_2D)}}
function image(im,heat){const t=T(0,0,g.R8,g.RED,g.UNSIGNED_BYTE,im,g.LINEAR_MIPMAP_LINEAR);g.generateMipmap(g.TEXTURE_2D);const ax=g.getExtension('EXT_texture_filter_anisotropic');if(ax)g.texParameterf(g.TEXTURE_2D,ax.TEXTURE_MAX_ANISOTROPY_EXT,8);return t}
return{S,CW,R0,ornament,layout,cell,pick,ringOf,init,data,draw,want,project,onGround,ray,pins,grove,tiles,image,free,get RO(){return RO},get N(){return N},get K(){return K},get rings(){return rings},get gl(){return g}}})();
