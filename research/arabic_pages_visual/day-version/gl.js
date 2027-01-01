// Draws the medallion. Every photograph has a fixed cell in it, worked out from its number alone, so nothing has to be stored about places.
window.GL=(()=>{
const CW=1.42,R0=118,TAU=Math.PI*2,rings=[];let N=0,K=0,RO=0;
function layout(n){N=n;let s=0,k=0;while(s<n){const c=Math.floor(TAU*(R0+k+.5)/CW);rings.push([c,s]);s+=c;k++}K=k;RO=R0+k}
function ringOf(i){let a=0,b=K-1;while(a<b){const m=(a+b+1)>>1;rings[m][1]<=i?a=m:b=m-1}return a}
// centre of cell i, and the directions "up" (outwards) and "right" on the picture
function cell(i){const k=ringOf(i),[c,s]=rings[k],t=Math.PI/2+(i-s+.5)/c*TAU,r=R0+k+.5,x=Math.cos(t),y=Math.sin(t);return{x:x*r,y:y*r,t,k,up:[x,y],rt:[y,-x]}}
function pick(x,y){const r=Math.hypot(x,y),k=Math.floor(r-R0);if(k<0||k>=K)return -1;let a=(Math.atan2(y,x)-Math.PI/2)/TAU;a-=Math.floor(a);const[c,s]=rings[k],i=s+Math.floor(a*c);return i<N?i:-1}

const PAL=`
const vec3 LAPIS=vec3(.060,.135,.390),LAPD=vec3(.022,.050,.170),IVORY=vec3(.945,.895,.775),VERM=vec3(.690,.155,.075),INK=vec3(.085,.075,.095);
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
void main(){vec3 c=vec3(0);float m=0.,w=0.;for(int j=0;j<16;j++){vec2 s=vec2(j&3,j>>2)/4.-.375;vec2 p=(q+s*dFdx(q.x))*uRO,f;int i=idx(p,f);if(i<0){c+=LAPD;w+=1.;continue;}
 int k=mval(i);c+=mix(LAPD,page(texelFetch(uLight,tx(i),0).r,k&15),.86);m+=float((k>>4)&1)*.86;w+=1.;}
 o=vec4(sqrt(c/w),m/w);}`;
const GROUND=`#version 300 es
precision highp float;precision highp int;precision highp sampler2D;precision highp sampler2DArray;in vec2 q;out vec4 o;
uniform vec3 uEye,uL;uniform mat3 uB;uniform vec2 uT,uOff;uniform float uPx,uMark,uGrow,uTime,uDim;uniform float uTh[8];uniform int uFocus;uniform float uFocusA;
uniform sampler2D uBake,uSlot;uniform sampler2DArray uSheet;${PAL}${CELL}
float ln(float d,float w,float a){return 1.-smoothstep(w-a,w+a,abs(d));}
vec2 fold(vec2 p,float n){float s=6.28318530718/n,a=atan(p.x,p.y);a=mod(a+.5*s,s)-.5*s;return length(p)*vec2(sin(a),cos(a));}
float fam(vec2 p,float r,float c,float st){if(r<=c)return c-r;float a=atan(p.y,p.x),d=acos(c/r);float m1=round((a+d)/st)*st,m2=round((a-d)/st)*st;return min(abs(r*cos(a-m1)-c),abs(r*cos(a-m2)-c));}
// star strapwork of the middle
vec3 heart(vec2 p,vec3 V,float uw){float r=length(p)/R0;float a=uw/R0*.8;vec2 f=fold(p/R0,16.);float x=abs(f.x),y=f.y;
 float l=0.;vec2 d1=vec2(cos(.98),sin(.98)),d2=vec2(cos(.42),sin(.42)),d3=vec2(cos(1.3),sin(1.3));
 l=max(l,ln(dot(vec2(x,y),d1)-.445,.0065,a));l=max(l,ln(dot(vec2(x,y),d2)-.235,.0065,a)*step(r,.80));l=max(l,ln(dot(vec2(x,y),d3)-.700,.0065,a)*step(r,.86));
 l=max(l,ln(r-.86,.008,a));l=max(l,ln(r-.965,.012,a));l=max(l,ln(r-.20,.006,a));
 float st=step(dot(vec2(x,y),d1),.445),s2=step(dot(vec2(x,y),d2),.235);vec3 c=mix(LAPIS,LAPD,s2*.55);c=mix(c,VERM,st*(1.-s2)*.92);if(r>.86)c=LAPD;
 float dot_=1.-smoothstep(.016-a,.016+a,length(vec2(x,y-.785)));dot_=max(dot_,1.-smoothstep(.010-a,.010+a,length(fold(p/R0,48.)-vec2(0,.912))));
 float ro=1.-smoothstep(.0-a,a,length(vec2(x,y))-.115-.030*cos(16.*atan(p.y,p.x)));
 float g=max(max(l,dot_),ro*.999);c*=.86+.28*vn(p*.9);vec3 n=vec3(0,0,1);if(ro>.5)n=normalize(vec3(p/R0*2.2*(vn(p*.3)+.3),1.));return mix(c,gold(n,V,p*.16),g);}
vec3 paper(vec2 p,float uw){vec2 s=p*.02;float f=vn(s*3.)*.5+vn(s*9.)*.3+vn(s*31.)*.2;vec3 c=IVORY*(.955+.07*f);float fib=smoothstep(.80,.97,vn(vec2(p.x*.05+vn(p*.03)*3.,p.y*.55)))*.030;return c-fib*(1.-smoothstep(.5,3.,uw));}
void main(){vec3 rd=normalize(uB*vec3((q-uOff)*uT,-1.));vec3 V=-rd;if(rd.z>-.004){o=vec4(tone(IVORY*.97*uDim),1);return;}
 float t=-uEye.z/rd.z;vec2 p=uEye.xy+rd.xy*t;float uw=t*uPx;float uwr=uw/max(.25,-rd.z);float r=length(p);vec3 c;
 float R1=uRO+5.,a=max(uw,.02);
 if(r<R0-.5)c=heart(p,V,uw);
 else if(r<uRO){
  vec2 f;int i=idx(p,f);vec3 near=LAPD,far;float mk=0.;
  float fb=smoothstep(.16,.30,uw);
  if(fb>0.){vec4 b=textureGrad(uBake,p/uRO*.5+.5,vec2(uw/uRO*.5,0),vec2(0,uwr/uRO*.5));far=b.rgb*b.rgb;far=mix(far,far*vec3(.10,.17,.46)+vec3(.0,.006,.03),uMark*.93);far=mix(far,gold(vec3(0,0,1),V,p*.05)*1.25,min(1.,pow(b.a,.80)*1.25)*uMark);}
  if(fb<1.){
   if(i>=0){int mm=mval(i),m=mm>>4;bool tall=(m&8)!=0;float hx=tall?.255:.472;vec2 e=abs(f-.5);float ax=uw/1.42*.7,ay=uwr*.7;
    float in_=(1.-smoothstep(hx-ax,hx+ax*.3,e.x))*(1.-smoothstep(.46-ay,.46+ay*.3,e.y));
    vec2 sh=f-.5+vec2(.018,.030);float s=(1.-smoothstep(hx-.01,hx+.045,abs(sh.x)))*(1.-smoothstep(.45,.505,abs(sh.y)));
    vec2 u=vec2((f.x-.5)/(2.*hx)+.5,.5-(f.y-.5)/.92);u=clamp(u,.0,1.);
    float L=texelFetch(uLight,tx(i),0).r;int ch=i/4096;float sl=texelFetch(uSlot,ivec2(ch,0),0).r*255.;
    if(sl<250.){int j=i%4096;vec2 b=(vec2(j%64,j/64)*12.+.5+u*11.)/768.;float L2=textureGrad(uSheet,vec3(b,floor(sl+.5)),vec2(0),vec2(0)).r;L=mix(L2,L,smoothstep(.10,.22,uw));}
    vec3 pc=page(L,mm&15);float tilt=(h1(vec2(tx(i)))-.5)*.10;pc*=.97+tilt;
    pc=mix(pc,pc*vec3(.10,.17,.46),uMark*.93*(1.-float(m&1)));if((m&1)!=0)pc=mix(pc,gold(vec3(0,0,1),V,p*.9)*(.35+.75*L),uMark*.94);
    near=mix(mix(LAPD,LAPIS,.35)*(1.-.62*s),pc,in_);
    if(i==uFocus)near=mix(near,LAPD*.55,uFocusA*in_);
   }
   }
  c=mix(near,far,fb);
  float sa=smoothstep(.40,1.15,uw)*(1.-.88*uMark);if(sa>0.){float st=6.28318530718/16.,W=uRO-4.,d=1e9;d=min(d,fam(p,r,W*.8315,st));d=min(d,fam(p,r,W*.5556,st));d=min(d,fam(p,r,W*.1951,st));
   float q=uw*.7;float in_=1.-smoothstep(6.2-q,6.2+q,d),go=ln(d-6.6,1.7,q);float sh=(1.-smoothstep(5.,17.,d))*.42;c*=1.-sh*sa;c=mix(c,LAPIS*(.85+.3*vn(p*.1)),in_*sa);c=mix(c,gold(normalize(vec3(p/r*.16,1.)),V,p*.07),go*sa);c=mix(c,gold(vec3(0,0,1),V,p*.2),ln(d,.55,q)*sa*.9);}
  for(int k=0;k<8;k++)if(uTh[k]>0.){float w=clamp(uw*.75,.05,.55);float g=ln(r-uTh[k],w,a*.7);c=mix(c,gold(vec3(0,0,1),V,p*.3),g*.95);}
  if(uGrow<1.){float e=mix(R0,uRO+4.,uGrow);float s=smoothstep(e-26.,e,r);c=mix(c,LAPIS*(.9+.2*vn(p*.1)),s);c=mix(c,gold(vec3(0,0,1),V,p*.1),ln(r-e+13.,7.,3.)*(1.-uGrow)*.8);}
  }
 else{ // rim, petals, rays
  float n=32.;vec2 f=fold(p,n);float s=6.28318530718/n;
  float pr=uRO+10.;float half_=pr*tan(s*.5);float cy=pr+8.;float R=half_*1.06;float dp=length(f-vec2(0,cy))-R;float body=min(r-pr,dp);if(r<pr)body=-1.;
  c=paper(p,uw);
  float shd=1.-smoothstep(-6.,46.,min(r-pr,length(fold(p-vec2(7.,-11.),n)-vec2(0,cy))-R));c*=1.-.30*shd;
  // rays
  vec2 g=fold(p,n);float rr=r-(cy+R);float ray=ln(g.x,.9*(1.-smoothstep(40.,150.,rr)),a*.7)*step(-4.,rr)*step(rr,150.);
  float bead=max(1.-smoothstep(4.4-a,4.4+a,length(g-vec2(0,cy+R+62.))),1.-smoothstep(2.6-a,2.6+a,length(g-vec2(0,cy+R+104.))));
  float pet=1.-smoothstep(7.5-a,7.5+a,length(vec2(g.x*1.9,abs(g.y-(cy+R+26.))*.72))+0.);
  vec2 g2=fold(vec2(p.x*cos(s*.5)-p.y*sin(s*.5),p.x*sin(s*.5)+p.y*cos(s*.5)),n);float ry2=ln(g2.x,.7,a*.7)*step(0.,r-pr)*step(r,cy+R+70.)*step(.5,dp);bead=max(bead,1.-smoothstep(3.-a,3.+a,length(g2-vec2(0,cy+R+70.))));
  c=mix(c,LAPIS,clamp(ray+bead+ry2+pet,0.,1.)*.93);
  float ib=1.-smoothstep(-a*.6,a*.6,body);vec3 b=LAPIS*(.84+.3*vn(p*.10));
  // flower in every petal
  vec2 z=f-vec2(0,cy+R*.16);float an=atan(z.y,z.x),lz=length(z)/R;float fl=lz-.30-.13*cos(5.*(an-1.5708));b=mix(b,VERM,1.-smoothstep(-a/R,a/R,fl));float gld=ln(fl,.022,a/R*.7);gld=max(gld,1.-smoothstep(.085-a/R,.085+a/R,lz));
  gld=max(gld,ln(dp+R*.17,.55,a*.7)*step(pr+3.,r));gld=max(gld,1.-smoothstep(1.5-a,1.5+a,length(vec2(abs(f.x)-R*.56,f.y-cy-R*.18))));
  gld=max(gld,ln(body,1.9,a*.7)*step(pr-2.5,r));gld=max(gld,ln(r-(uRO+5.),3.4,a*.7));gld*=ib;
  c=mix(c,b,ib);float ed=(r-(uRO+5.))/3.4;vec2 rn=p/r;vec3 nn=normalize(vec3(rn*ed*.55*step(abs(ed),1.),1.));c=mix(c,gold(nn,V,p*.10),max(gld,ln(body,1.9,a*.7)*step(pr-2.5,r)*step(uRO+9.,r)));
 }
 c*=uDim;float vg=dot(q-uOff*.5,q-uOff*.5);c*=1.-.07*vg;o=vec4(tone(c)+(h1(gl_FragCoord.xy*.37)-.5)*.010,1);}`;
// ---- things that stand on the ground
const OBJV=`#version 300 es
precision highp float;uniform mat4 uVP;uniform vec3 uO,uX,uY;uniform float uS;`;
const PAGEV=OBJV+`layout(location=0)in vec2 a;uniform vec2 uWH;uniform float uZ,uCurl;out vec2 u;out vec3 n;out vec3 w;
float hz(float x){float e=max(0.,abs(x)-.15);return uCurl*(e*e*1.3);}
void main(){u=vec2(a.x,1.-a.y);vec2 p=(a-.5)*uWH;float z=uZ+hz(a.x-.5)*uWH.x;float d=(hz(a.x-.49)-hz(a.x-.51))/.02;vec3 N=normalize(cross(uX,uY)-uX*d);n=N;w=uO+uX*p.x+uY*p.y+vec3(0,0,z);gl_Position=uVP*vec4(w,1);}`;
const PAGEF=`#version 300 es
precision highp float;in vec2 u;in vec3 n,w;out vec4 o;uniform vec3 uEye,uL;uniform sampler2D uTex,uHeat;uniform float uA,uHeatA,uScan,uBlank,uShade;uniform vec4 uRect;uniform float uRectA,uWash;${PAL}
void main(){float L=mix(texture(uTex,u).r,.93,uBlank);vec3 p=mix(vec3(.10,.085,.10),vec3(.960,.905,.785),smoothstep(.10,.97,L));
 p=mix(p,vec3(.960,.905,.785),uWash*.66);float f=vn(u*vec2(420.,300.))*.5+vn(u*vec2(90.,70.))*.5;p*=.975+.05*f;
 float df=max(0.,dot(normalize(n),normalize(vec3(uL.xy*.5,1.))));p*=mix(.66,.985,df);
 if(uHeatA>0.){float h=texture(uHeat,u).r;float on=smoothstep(uScan+.02,uScan-.02,u.y);float e=smoothstep(.35,.65,h)*on*uHeatA;p=mix(p,p*vec3(1.,.47,.30),e);float s=exp(-pow((u.y-uScan)*60.,2.))*step(uScan,1.)*uHeatA;p=mix(p,p*vec3(1.02,.78,.35),s*.9);}
 if(uRectA>0.){vec2 c=(uRect.xy+uRect.zw)*.5,h=(uRect.zw-uRect.xy)*.5,d=abs(u-c)-h;float out_=smoothstep(.0,.03,max(d.x*1.4,d.y));p=mix(p,p*vec3(.56,.58,.70),out_*uRectA*.78);}
 float sh=1.-uShade*.0;o=vec4(tone(p*sh),uA);}`;
const SHF=`#version 300 es
precision highp float;in vec2 u;in vec3 n,w;out vec4 o;uniform float uA;uniform vec2 uWH;void main(){vec2 d=abs(u-.5)*1.28*uWH-uWH*.5;float e=length(max(d,0.))+min(max(d.x,d.y),0.);o=vec4(.02,.03,.09,uA*(1.-smoothstep(-.07,.10,e)));}`;
// trees: one mesh, every vertex knows its tree's foot, its branch's start and when it is born
const TREEV=OBJV+`layout(location=0)in vec3 a;layout(location=1)in vec3 ax;layout(location=2)in vec4 t;layout(location=3)in vec3 nn;uniform float uG,uUp,uSh;uniform vec3 uL;out vec3 n,w;out float k;
vec3 st(vec3 p){float s=sin(uUp),c=cos(uUp);return vec3(p.x,p.y*c-p.z*s,p.y*s+p.z*c);}
void main(){float g=clamp((uG-t.z-t.w*1.0)*3.2,0.,1.);g=1.-pow(1.-g,3.);vec3 p=mix(ax,a,g);if(g<=0.)p=vec3(0);p=st(p);vec3 N=st(nn);float sway=sin(uG*2.1+t.x*9.+t.y*5.)*.0;
 p.xy+=t.xy;p.z+=.004;if(uSh>0.){vec3 l=normalize(vec3(-.50,.62,1.05));p.xy-=l.xy/l.z*p.z*uSh;p.z=.0022;}
 w=uO+uX*p.x+uY*p.y+vec3(0,0,p.z+uS);n=normalize(uX*N.x+uY*N.y+vec3(0,0,1)*N.z);k=nn.x==9.?1.:0.;gl_Position=uVP*vec4(w,1);}`;
const TREEF=`#version 300 es
precision highp float;in vec3 n,w;in float k;out vec4 o;uniform vec3 uEye,uL,uO;uniform float uSh,uA;uniform int uKind;${PAL}
void main(){if(uSh>0.){o=vec4(.06,.07,.16,uA);return;}vec3 V=normalize(uEye-w),N=normalize(n);if(dot(N,V)<0.)N=-N;vec3 L=normalize(vec3(uL.xy*.6,1.));float d=max(0.,dot(N,L));vec3 c;
 if(uKind==1)c=gold(N,V,(w.xy-uO.xy)*40.)*(.72+.4*d);else{c=vec3(.050,.046,.066)+vec3(.13,.115,.14)*d;c+=vec3(.9,.8,.62)*pow(max(0.,dot(N,normalize(L+V))),42.)*.28;}o=vec4(tone(c),uA);}`;
// pins and lettered plaques
const PINV=OBJV+`layout(location=0)in vec3 a;layout(location=1)in vec3 nn;layout(location=2)in vec4 c;layout(location=3)in vec2 m;uniform float uG;uniform float uHot;out vec3 n,w;flat out float kd;void main(){float g=clamp(uG*1.9-m.y*.9,0.,1.);g=1.-pow(1.-g,3.);float s=uS*g*(c.w==uHot?1.45:1.);vec3 p=a*s;p.z+=(1.-g)*uS*3.;if(g<=0.)p=vec3(0,0,-9);w=vec3(c.xy+uO.xy,0)+p;n=nn;kd=a.z>.62?m.x:-1.;gl_Position=uVP*vec4(w,1);}`;
const PINF=`#version 300 es
precision highp float;in vec3 n,w;flat in float kd;out vec4 o;uniform vec3 uEye,uL;${PAL}
void main(){vec3 V=normalize(uEye-w),N=normalize(n),L=normalize(vec3(uL.xy*.7,1.));float d=max(0.,dot(N,L));vec3 c=kd<-.5?gold(N,V,n.xy*3.)*.9:kd<.5?vec3(.050,.33,.21):kd<1.5?vec3(.72,.13,.06):kd<2.5?vec3(.90,.60,.12):vec3(.50,.74,.98);
 if(kd>-.5){c*=.42+.75*d;c+=vec3(1.)*pow(max(0.,dot(N,normalize(L+V))),55.)*.75;}o=vec4(tone(c),1);}`;
const TILEV=OBJV+`layout(location=0)in vec3 a;layout(location=1)in vec3 nn;layout(location=2)in vec4 c;layout(location=3)in vec4 m;uniform vec2 uWH;uniform float uSh;out vec3 n,w;out vec2 u;flat out vec4 mm;void main(){vec3 p=a*vec3(uWH,uWH.x*.20);float fl=c.w;float cs=cos(fl),sn=sin(fl);p=vec3(p.x*cs+p.z*sn,p.y,-p.x*sn+p.z*cs);vec3 N=vec3(nn.x*cs+nn.z*sn,nn.y,-nn.x*sn+nn.z*cs);p+=vec3(c.xy,c.z);if(uSh>0.){p.xy+=vec2(.30,-.42)*p.z*uSh;p.z=.0025;}
 w=uO+uX*p.x+uY*p.y+vec3(0,0,p.z+uS);n=uX*N.x+uY*N.y+vec3(0,0,1)*N.z;u=nn.z>.5?a.xy*vec2(1,-1)+.5:vec2(-1);mm=m;gl_Position=uVP*vec4(w,1);}`;
const TILEF=`#version 300 es
precision highp float;in vec3 n,w;in vec2 u;flat in vec4 mm;out vec4 o;uniform vec3 uEye,uL,uO;uniform sampler2D uTex;uniform float uSh,uA;${PAL}
void main(){if(uSh>0.){o=vec4(.05,.06,.15,uA*mm.w);return;}vec3 V=normalize(uEye-w),N=normalize(n),L=normalize(vec3(uL.xy*.7,1.));float d=max(0.,dot(N,L));vec3 g=gold(N,V,(w.xy-uO.xy)*30.)*(.75+.35*d),iv=vec3(.965,.925,.825)*(.60+.48*d),c=mix(iv,g,mm.y);
 if(u.x>=0.){float gi=mm.x;vec2 at=(vec2(mod(gi,8.),floor(gi/8.))+clamp(u,0.,1.))/vec2(8.,5.);float k=texture(uTex,at).r;vec2 e=abs(u-.5);float fr=smoothstep(.445,.452,max(e.x,e.y))-smoothstep(.472,.479,max(e.x,e.y));c=mix(c,mix(vec3(.62,.44,.15),vec3(.35,.20,.03),mm.y),fr*.8);c=mix(c,mix(INK,mix(vec3(.05,.07,.25),VERM,mm.z),mm.y),k);}else c*=mix(vec3(.72,.62,.44),vec3(.9),mm.y);
 o=vec4(tone(c),uA*mm.w);}`;

let g,cv,P={},tex={},buf={},Q={w:1,h:1},ready=false,bakeN=4096;
const S={cam:null,mark:0,grow:1,dim:1,focus:-1,focusA:0,light:[.3,.5,.81],pages:[],trees:[],pins:0,pinHot:-1,tiles:null,th:[]};
function prog(v,f){const p=g.createProgram();for(const[t,s]of[[g.VERTEX_SHADER,v],[g.FRAGMENT_SHADER,f]]){const h=g.createShader(t);g.shaderSource(h,s);g.compileShader(h);if(!g.getShaderParameter(h,g.COMPILE_STATUS)&&!g.isContextLost())throw Error(g.getShaderInfoLog(h));g.attachShader(p,h)}g.linkProgram(p);if(!g.getProgramParameter(p,g.LINK_STATUS))throw Error(g.getProgramInfoLog(p));const u={};for(let i=0,n=g.getProgramParameter(p,g.ACTIVE_UNIFORMS);i<n;i++){const a=g.getActiveUniform(p,i).name.replace('[0]','');u[a]=g.getUniformLocation(p,a)}return{p,u}}
function T(w,h,ifmt,fmt,type,data,flt){const t=g.createTexture();g.bindTexture(g.TEXTURE_2D,t);g.pixelStorei(g.UNPACK_ALIGNMENT,1);data&&data.nodeType||data instanceof ImageBitmap?g.texImage2D(g.TEXTURE_2D,0,ifmt,fmt,type,data):g.texImage2D(g.TEXTURE_2D,0,ifmt,w,h,0,fmt,type,data||null);for(const[k,v]of[[g.TEXTURE_MIN_FILTER,flt],[g.TEXTURE_MAG_FILTER,flt===g.LINEAR_MIPMAP_LINEAR?g.LINEAR:flt],[g.TEXTURE_WRAP_S,g.CLAMP_TO_EDGE],[g.TEXTURE_WRAP_T,g.CLAMP_TO_EDGE]])g.texParameteri(g.TEXTURE_2D,k,v);return t}
function init(c){cv=c;g=c.getContext('webgl2',{antialias:true,alpha:false,powerPreference:'high-performance'});if(!g)return false;
 P.bake=prog(V0,BAKE);P.ground=prog(V0,GROUND);P.page=prog(PAGEV,PAGEF);P.shadow=prog(PAGEV,SHF);P.tree=prog(TREEV,TREEF);P.pin=prog(PINV,PINF);P.tile=prog(TILEV,TILEF);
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
function draw(w,h,time){Q.w=w;Q.h=h;S.v=camera(S.cam,w,h);if(!ready)return;g.viewport(0,0,w,h);g.clear(g.DEPTH_BUFFER_BIT|g.STENCIL_BUFFER_BIT);g.disable(g.DEPTH_TEST);g.disable(g.BLEND);
 let u=P.ground.u;g.useProgram(P.ground.p);cellU(u);common(u);g.uniform3fv(u.uEye,S.v.eye);g.uniformMatrix3fv(u.uB,false,S.v.B);g.uniform2fv(u.uT,S.v.T);g.uniform2fv(u.uOff,S.v.off);g.uniform1f(u.uPx,S.v.px);g.uniform1f(u.uMark,S.mark);g.uniform1f(u.uGrow,S.grow);g.uniform1f(u.uDim,S.dim);g.uniform1fv(u.uTh,S.th.concat(Array(8).fill(0)).slice(0,8));g.uniform1i(u.uFocus,S.focus);g.uniform1f(u.uFocusA,S.focusA);bind(u.uBake,3,tex.bake);bind(u.uSlot,4,tex.slot);bind(u.uSheet,5,tex.sheet,g.TEXTURE_2D_ARRAY);g.bindVertexArray(buf.none);g.drawArrays(g.TRIANGLES,0,3);
 g.enable(g.BLEND);g.blendFunc(g.SRC_ALPHA,g.ONE_MINUS_SRC_ALPHA);g.enable(g.DEPTH_TEST);g.depthFunc(g.LEQUAL);
 for(const p of S.pages)if(p.a>0&&(p.tex||p.blank)){const wh=[p.w,p.h];for(const s of[1,0]){const q=s?P.shadow:P.page;u=q.u;g.useProgram(q.p);common(u);frame(u,p.at);g.uniform1f(u.uA,s?p.a*.42*p.lift:p.a);g.uniform2f(u.uWH,...(s?[p.w*1.28,p.h*1.28]:wh));g.uniform1f(u.uCurl,s?0:p.curl);g.uniform1f(u.uZ,s?.0006:p.z);
   if(s){g.uniform2f(u.uWH,p.w*1.28,p.h*1.28);g.depthMask(false);const o={...p.at,x:p.at.x+(.03+p.z*.3)*p.lift,y:p.at.y-(.04+p.z*.4)*p.lift};frame(u,o)}else{g.uniform1f(u.uBlank,p.blank?1:0);g.uniform1f(u.uWash,p.wash||0);bind(u.uTex,6,p.tex||tex.light);bind(u.uHeat,7,p.heat||tex.light);g.uniform1f(u.uHeatA,p.heat?p.heatA||0:0);g.uniform1f(u.uScan,p.scan??1.1);g.uniform4fv(u.uRect,p.rect||[0,0,1,1]);g.uniform1f(u.uRectA,p.rect?p.rectA||0:0)}
   g.bindVertexArray(buf.sheet);g.drawArrays(g.TRIANGLES,0,buf.sheetN);g.depthMask(true)}}
 for(const t of S.trees)if(t.a>0&&t.g>0){u=P.tree.u;g.useProgram(P.tree.p);common(u);frame(u,t.at);g.uniform1f(u.uS,t.z||0);g.uniform1f(u.uG,t.g);g.uniform1f(u.uUp,t.up);g.bindVertexArray(t.vao);
   g.enable(g.STENCIL_TEST);g.stencilFunc(g.EQUAL,0,255);g.stencilOp(g.KEEP,g.KEEP,g.INCR);g.depthMask(false);g.uniform1f(u.uSh,1);g.uniform1f(u.uA,.27*t.a*Math.min(1,t.up*1.4));g.drawArrays(g.TRIANGLES,0,t.n);g.depthMask(true);g.disable(g.STENCIL_TEST);
   g.uniform1f(u.uSh,0);g.uniform1f(u.uA,t.a);g.uniform1i(u.uKind,0);g.drawArrays(g.TRIANGLES,0,t.ng);g.uniform1i(u.uKind,1);g.drawArrays(g.TRIANGLES,t.ng,t.n-t.ng)}
 if(S.tiles&&S.tiles.a>0){const t=S.tiles;u=P.tile.u;g.useProgram(P.tile.p);common(u);frame(u,t.at);g.uniform1f(u.uS,t.z||0);g.uniform2fv(u.uWH,t.wh);g.uniform1f(u.uA,t.a);bind(u.uTex,6,t.tex);g.bindVertexArray(t.vao);g.bindBuffer(g.ARRAY_BUFFER,t.vao.b[2]);g.bufferSubData(g.ARRAY_BUFFER,0,t.pos);g.bindBuffer(g.ARRAY_BUFFER,t.vao.b[3]);g.bufferSubData(g.ARRAY_BUFFER,0,t.st);
   g.enable(g.STENCIL_TEST);g.stencilFunc(g.EQUAL,0,255);g.stencilOp(g.KEEP,g.KEEP,g.INCR);g.depthMask(false);g.uniform1f(u.uSh,1);g.uniform1f(u.uA,.30*t.a);g.drawArraysInstanced(g.TRIANGLES,0,36,t.n);g.depthMask(true);g.disable(g.STENCIL_TEST);g.uniform1f(u.uSh,0);g.uniform1f(u.uA,t.a);g.drawArraysInstanced(g.TRIANGLES,0,36,t.n)}
 if(S.pins>0&&buf.pin){u=P.pin.u;g.useProgram(P.pin.p);common(u);g.uniform3fv(u.uO,[-S.v.org[0],-S.v.org[1],0]);g.uniform1f(u.uS,S.pinS);g.uniform1f(u.uG,S.pins);g.uniform1f(u.uHot,S.pinHot);g.disable(g.BLEND);g.bindVertexArray(buf.pin);g.drawArraysInstanced(g.TRIANGLES,0,buf.pinN,buf.pinC)}}
// ---- builders
function pins(list){const a=[],n=[];const tri=(p,q)=>{p.forEach((x,i)=>{a.push(...x);n.push(...q[i])})};const M=10;for(let i=0;i<M;i++){const A=i/M*TAU,B=(i+1)/M*TAU,c=[[Math.cos(A),Math.sin(A)],[Math.cos(B),Math.sin(B)]];const r=.055;tri([[0,0,0],[c[0][0]*r,c[0][1]*r,.62],[c[1][0]*r,c[1][1]*r,.62]],[[...c[0],0],[...c[0],0],[...c[1],0]]);}
 const U=14,W=9,R=.24,pt=(i,j)=>{const t=j/W*Math.PI,f=i/U*TAU;return[Math.sin(t)*Math.cos(f),Math.sin(t)*Math.sin(f),Math.cos(t)]};for(let i=0;i<U;i++)for(let j=0;j<W;j++){const q=[pt(i,j),pt(i,j+1),pt(i+1,j),pt(i+1,j),pt(i,j+1),pt(i+1,j+1)];for(const s of q){a.push(s[0]*R,s[1]*R,.86+s[2]*R);n.push(...s)}}
 const c=[],m=[];list.forEach((p,i)=>{c.push(p.x,p.y,0,i);m.push(p.kind,p.r)});buf.pin=vao([[new Float32Array(a),3,0],[new Float32Array(n),3,0],[new Float32Array(c),4,1],[new Float32Array(m),2,1]]);buf.pinN=a.length/3;buf.pinC=list.length}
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
return{S,CW,R0,layout,cell,pick,ringOf,init,data,draw,want,project,onGround,ray,pins,grove,tiles,image,free,get RO(){return RO},get N(){return N},get K(){return K},get rings(){return rings},get gl(){return g}}})();
