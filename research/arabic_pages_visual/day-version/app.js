(()=>{
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)],S=GL.S,still=matchMedia('(prefers-reduced-motion:reduce)').matches,small=()=>innerWidth<=760;
const clamp=(x,a,b)=>Math.min(b,Math.max(a,x)),mix=(a,b,t)=>a+(b-a)*t,ease=t=>t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2,esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const AB='ابجدهوزحطيكلمنسعفصقرشتثخذضظغىءةآ',WORD=['ابجد','هوز','حطي','كلمن','سعفص','قرشت','ثخذ','ضظغ'];
const rule=c=>{for(let i=0;i<8;i++){const j=WORD[i].indexOf(c);if(j>=0)return[i+1,j+1]}return null};
let VOL,cv=$('#gl'),now=0,free=false,step=null,READY_T=0;
// ---------- pictures: size, and the part each step looks at (in pixels of the picture)
const PIC={2405:[1400,994,'btv1b110016405',185],5097:[1400,985,'btv1b10031948k',21],44:[1400,1090,'btv1b11000425g',186],63:[1400,1134,'btv1b11000396f',140],1224:[1400,1097,'btv1b110011247',223],2828:[1400,1028,'btv1b11001776g',83],2340:[1400,1159,'btv1b11002259f',201],6139:[1400,1055,'btv1b10031478x',77],2685:[1400,986,'btv1b10884379s',82],4940:[1400,992,'btv1b10031844d',46]};
const OPEN=[['2340','The script a famous alchemist could not read','About 68 signs. Al-Jildaki, who wrote in the 14th century, could not work them out. He left a gap for the answer. In this 16th-century copy it is still blank.',[225,165,655,390],13164],
['6139','Signs copied from a tablet','The writer says the signs had a translation above them on the tablet. Then he leaves it out.',[775,610,1220,705],13165],
['2685','How to walk on water','The recipe says you can walk on water if you smear your feet with something. What that is stands in signs.',[765,505,1195,630],13166],
['4940','A copyist’s name, 1842','Fourteen signs at the end of a book. The first eleven may say Abd al-Rahman ibn, “son of”, but nothing proves it yet.',[725,705,1215,800],13167]];
// ---------- where a picture lies
const volAt=i=>{let a=0,b=VOL.vols.length-1;while(a<b){const m=(a+b+1)>>1;VOL.vols[m][2]<=i?a=m:b=m-1}return VOL.vols[a]};
function viewOf(v,i){const j=i-v[2],o=VOL.odd[v[1]];let s=v[3],k=0;if(o)for(const[p,q]of o){if(p<=j){k=p;s=q}}return s+j-k}
function indexOf(ark,view){const v=VOL.vols.find(x=>x[1]===ark);let i=v[2]+view-v[3];while(viewOf(v,i)>view)i--;while(viewOf(v,i)<view)i++;return i}
const pages={};
function page(k){if(pages[k])return pages[k];const[w,h,ark,v]=PIC[k],i=indexOf(ark,v),W=1.34;const p=pages[k]={k,i,at:GL.cell(i),w:W,h:W*h/w,px:w,py:h,a:0,lift:0,z:.0012,curl:0,scan:-.05,heatA:0,rectA:0};
 p.pt=(x,y)=>[(x/w-.5)*p.w,(.5-y/h)*p.h];p.world=(x,y)=>{const[a,b]=p.pt(x,y);return[p.at.x+p.at.rt[0]*a+p.at.up[0]*b,p.at.y+p.at.rt[1]*a+p.at.up[1]*b]};
 pic('img/'+k+'.webp').then(im=>{p.tex=GL.image(im)}).catch(()=>{});if(k==='1224')pic('img/1224-marks.webp').then(im=>{p.heat=GL.image(im)}).catch(()=>{});return p}
const pic=u=>fetch(u).then(r=>{if(!r.ok)throw Error(u);return r.blob()}).then(b=>createImageBitmap(b,{premultiplyAlpha:'none',colorSpaceConversion:'none'}));
// ---------- camera
const FOV=.62,T=Math.tan(FOV/2);
function free_(){ // the part of the window the card leaves open
 if(free)return{ox:0,oy:0,fx:1,fy:1};if(small()){const c=step&&$('#'+step.id+' .card'),h=c?Math.min(c.offsetHeight+30,innerHeight*.62):innerHeight*.45,f=h/innerHeight;return{ox:0,oy:f-.02,fx:.94,fy:Math.max(.3,1-f-.08)}}
 const c=step&&$('#'+step.id+' .card'),L=c?(c.offsetWidth+Math.max(28,innerWidth*.05)+20)/innerWidth:.3;return{ox:L*.96,oy:0,fx:Math.max(.35,1-L-.05),fy:.86}}
function look(x,y,w,h,o={}){const f=free_(),as=innerWidth/innerHeight;return{x,y,d:Math.max(w/(2*T*as*f.fx),h/(2*T*f.fy)),pitch:o.pitch||0,up:o.up??Math.PI/2,z:0,ox:f.ox,oy:f.oy,fov:FOV}}
function lookRect(p,r,o={}){const c=p.world((r[0]+r[2])/2,(r[1]+r[3])/2),k=p.w/p.px,m=o.m||1.12;return look(c[0],c[1],(r[2]-r[0])*k*m,(r[3]-r[1])*k*m,{up:p.at.t+(o.turn||0),pitch:o.pitch??.16})}
const whole=()=>look(0,0,(GL.RO+190)*2,(GL.RO+(small()?120:95))*2,{pitch:.42});
// smooth and efficient zooming and panning (van Wijk and Nuij 2003)
function flight(a,b){const r=1.25,w0=a.d,w1=b.d,dx=b.x-a.x,dy=b.y-a.y,u1=Math.hypot(dx,dy);let Sx,f;if(u1<1e-4*w0||u1<1e-6){Sx=Math.abs(Math.log(w1/w0))/r;const k=w1<w0?-1:1;f=s=>[0,w0*Math.exp(k*r*s)]}else{const b0=(w1*w1-w0*w0+r**4*u1*u1)/(2*w0*r*r*u1),b1=(w1*w1-w0*w0-r**4*u1*u1)/(2*w1*r*r*u1),L=x=>x>0?-Math.log(x+Math.sqrt(x*x+1)):Math.log(-x+Math.sqrt(x*x+1)),r0=L(b0),r1=L(b1);Sx=(r1-r0)/r;f=s=>[w0/(r*r)*(Math.cosh(r0)*Math.tanh(r*s+r0)-Math.sinh(r0))/u1,w0*Math.cosh(r0)/Math.cosh(r*s+r0)]}
 let du=b.up-a.up;du=Math.atan2(Math.sin(du),Math.cos(du));return{T:still?0:clamp(Sx*.42,1.1,5.2),at:e=>{const[u,d]=f(Sx*e);return{x:a.x+dx*u,y:a.y+dy*u,d:e>=1?b.d:d,pitch:mix(a.pitch,b.pitch,e),up:a.up+du*e,z:0,ox:mix(a.ox,b.ox,e),oy:mix(a.oy,b.oy,e),fov:FOV}}}}
let base,fl=null,flT=0,arrive=1,mx=0,my=0,sx=0,sy=0;
function go(c,quick){if(!base){base=c;arrive=1;return}const from=S.cam&&!free?{...S.cam}:base;fl=flight(from,c);flT=now;arrive=0;if(!fl.T||quick===0){base=c;fl=null;arrive=1}}
// ---------- steps
let wantMark=0,wantPins=0,wantDim=1,cur=null,treeOn=0,treeT=0,nameOn=0,tilesOn=0,cardOf={};
const show=(k,o={})=>{const p=page(k);cur={p,...o};return p};
const STEP={
 top:{go:()=>whole()},
 pages:{go:()=>{const c=GL.cell(indexOf('btv1b110016405',150));return look(c.x,c.y,small()?15:30,16,{up:c.t,pitch:.5})}},
 practice:{go:()=>{const c=GL.cell(indexOf('btv1b110011247',60));return look(c.x,c.y,64,40,{up:c.t,pitch:.62})}},
 real:{go:()=>{const p=show('1224',{heat:1});return lookRect(p,[80,120,1320,980],{pitch:.22})}},
 gold:{go:()=>{wantMark=1;return{...whole(),pitch:.62,up:Math.PI/2+.5}}},
 left:{go:()=>{wantPins=1;return{...whole(),pitch:.80,up:Math.PI/2+.9}}},
 trees:{go:()=>{const p=show('2405',{});treeOn=1;return lookRect(p,small()?[120,200,620,700]:[130,90,610,760],{pitch:small()?.62:.74,m:1.06,turn:-.10})}},
 name:{go:()=>{nameOn=1;const c=nameAt();return{...look(c.x,c.y,c.w,c.h,{up:c.t,pitch:.80})}}},
 fortune:{go:()=>{const p=show('5097',{});tilesOn=1;return lookRect(p,[190,120,645,860],{pitch:.50,m:1.10})}},
 trick:{go:()=>{const p=show('5097',{});tilesOn=2;return lookRect(p,[190,150,645,860],{pitch:.16,m:1.10})}},
 irmiya:{go:()=>{const r=[278,208,705,455];return lookRect(show('44',{rect:r}),r)}},
 shatturi:{go:()=>{const r=[775,535,1225,670];return lookRect(show('63',{rect:r}),[r[0]-40,r[1]-120,r[2]+40,r[3]+120])}},
 incense:{go:()=>{const r=[690,235,1140,590];return lookRect(show('1224',{rect:r}),r)}},
 swing:{go:()=>{const r=[690,455,1150,610];return lookRect(show('2828',{rect:r}),[r[0],r[1]-60,r[2],r[3]+60])}},
 unread:{go:()=>{const o=OPEN[openN];return lookRect(show(o[0],{rect:o[3]}),[o[3][0]-20,o[3][1]-70,o[3][2]+20,o[3][3]+70])}},
 end:{go:()=>{wantPins=1;return{...whole(),pitch:.30,up:Math.PI/2+1.4}}}};
let openN=0;
function enter(id,quick){if(step&&step.id===id&&!quick)return;step={id};wantMark=wantPins=0;cur=null;treeOn=nameOn=tilesOn=0;const c=STEP[id].go();if(id==='trees')treeT=0;wantDim=cur||nameOn?.90:1;go(c,quick===true?undefined:quick);$$('#rail a').forEach(a=>a.toggleAttribute('aria-current',a.dataset.ids.split(' ').includes(id)));$('#tip').hidden=true;hot=-1}
// ---------- trees on the page of Arabe 2405: foot and top of each, measured on the picture at twice its size
const NOTE=[['نظرفيهوت',[[910,365,465],[800,372,488],[698,370,497],[557,380,500],[440,388,490],[345,378,478],[250,380,472],[175,380,465]]],
['املمعانيه',[[920,500,580],[835,515,580],[742,508,603],[605,513,607],[490,520,622],[398,518,607],[318,515,592],[228,507,600],[143,513,592]]],
['الفقيراحقي',[[925,635,738],[862,643,718],[768,653,740],[673,668,760],[545,648,768],[440,653,770],[348,658,720],[290,652,725],[228,650,738],[148,635,725]]],
['رالسيدعبدال',[[938,772,887],[822,787,885],[700,795,895],[597,803,900],[535,805,890],[470,805,882],[360,793,877],[265,797,878],[190,800,872],[140,800,865],[110,800,865]]],
['غنيالصبا',[[940,920,1088],[830,940,1085],[710,922,1053],[610,948,1040],[500,930,1037],[370,927,1043],[270,933,1045],[172,940,1025]]],['غ',[[605,1095,1250]]]];
let note=null,nameG=null,nameL=[];
function makeNote(){const p=page('2405'),L=[];let d=0;for(const[w,q]of NOTE)[...w].forEach((c,i)=>{const[x,t,b]=q[i],o=p.pt(x/2+100,b/2+60),[r,l]=rule(c);L.push({x:o[0],y:o[1],h:(b-t)/2*p.w/p.px*.98,r,l,c,delay:d});d+=.075});const g=GL.grove(L);g.at=p.at;g.list=L;g.z=.001;return g}
// Latin letters to Arabic ones: a rough guess, and the page says so
const DI={sh:'ش',th:'ث',kh:'خ',dh:'ذ',gh:'غ',ch:'تش',ph:'ف',ck:'ك',oo:'و',ee:'ي',ou:'و',ie:'ي',ai:'ي',ay:'ي',ei:'ي',ey:'ي',ll:'ل',ss:'س',tt:'ت',nn:'ن',mm:'م',bb:'ب',dd:'د',rr:'ر',pp:'ب',ff:'ف',gg:'ج',cc:'ك',zz:'ز'},MO={a:'ا',b:'ب',c:'ك',d:'د',e:'ي',f:'ف',g:'ج',h:'ه',i:'ي',j:'ج',k:'ك',l:'ل',m:'م',n:'ن',o:'و',p:'ب',q:'ق',r:'ر',s:'س',t:'ت',u:'و',v:'ف',w:'و',x:'كس',y:'ي',z:'ز'},NO={'أ':'ا','إ':'ا','آ':'ا','ٱ':'ا','ة':'ه','ى':'ي','ئ':'ي','ؤ':'و','ء':'','گ':'ك','پ':'ب','چ':'ج','ژ':'ز','ک':'ك','ی':'ي'};
const KNOWN={};for(const q of "muhammad mohammed mohamed mohammad:محمد|ahmad ahmed:احمد|ali:علي|omar umar:عمر|hassan hasan:حسن|hussein husayn hussain:حسين|fatima fatimah:فاطمه|aisha aysha ayesha:عائشه|maryam mariam miriam mary maria marie:مريم|ibrahim abraham:ابراهيم|yusuf youssef yousef joseph jose:يوسف|musa moussa moses:موسي|isa jesus:عيسي|sulayman suleiman solomon:سليمان|dawud daoud david:داود|daniel danny:دانيال|michael mikhail mike:ميخائيل|gabriel jibril:جبريل|john yuhanna johannes jean:يوحنا|george georges:جورج|peter pierre:بطرس|paul:بولس|thomas tom:توما|matthew:متي|elias elijah ilyas:الياس|sarah sara:ساره|hannah hanna anna ann anne:حنه|layla laila leila:ليلي|noor nour nur:نور|khalid khaled:خالد|abd:عبد|abdullah abdallah:عبد الله|abdulrahman abdurrahman:عبد الرحمن|mahmoud mahmud:محمود|mustafa mostafa:مصطفي|karim kareem:كريم|amina:امينه|zaynab zainab zeinab:زينب|khadija:خديجه|salma:سلمي|said saeed:سعيد|jacob yaqub james:يعقوب|isaac ishaq:اسحاق|adam:ادم|eve hawa:حواء|noah nuh:نوح|lisa:ليزا|emma:ايما|olivia:اوليفيا|robert:روبرت|william:وليم|charles:شارل|charlotte:شارلوت|alice:اليس|brice:بريس|louis lewis:لويس|henry henri:هنري|alexander:اسكندر|amir:امير|tariq tarek:طارق|bilal:بلال|jamal gamal:جمال|salim saleem:سليم|samir:سمير|yasmin yasmine jasmine:ياسمين|hamza:حمزه|uthman othman osman:عثمان|abu:ابو|ibn:ابن|al:ال".split('|')){const[k,v]=q.split(':');k.split(' ').forEach(n=>KNOWN[n]=v)}
function arabic(t){return t.trim().split(/[\s-]+/).map(w=>KNOWN[w.toLowerCase()]?spell(KNOWN[w.toLowerCase()]):spell(w)).filter(Boolean).join(' ').slice(0,20).trim()}
function spell(s){s=s.normalize('NFKD').replace(/[\u0300-\u036f\u064b-\u065f\u0640]/g,'').toLowerCase();let o='';for(let i=0;i<s.length;i++){const c=s[i],d=s.slice(i,i+2);if(c>='\u0621'&&c<='\u06ff'){const n=NO[c]??c;o+=AB.slice(0,28).includes(n)||n===''?n:'';continue}if(c===' '||c==='-'){o+=' ';continue}if(DI[d]){o+=DI[d];i++;continue}if(c==='e'&&(i===s.length-1||s[i+1]===' ')&&i>1)continue;o+=MO[c]||''}return o.trim().replace(/ +/g,' ').slice(0,20)}
function nameAt(){const i=indexOf('btv1b110016405',186),c=GL.cell(i+1);const n=Math.max(4,nameL.length||4);return{...c,w:1.5,h:small()?.9:.86}}
function makeName(t){const a=arabic(t),L=[...a].filter(c=>c!==' ');GL.free(nameG);nameG=null;const c=nameAt(),rows=L.length>10?2:1,per=Math.ceil(L.length/rows);nameL=[];if(L.length){const gap=Math.min(.24,1.14/per),h=Math.min(.34,gap*1.5)/(rows>1?1.05:1);L.forEach((ch,i)=>{const r=Math.floor(i/per),n=Math.min(per,L.length-r*per),j=i-r*per;const[R,l]=rule(ch);nameL.push({x:((n-1)/2-j)*gap,y:(rows>1?(r?-.34:.05):-.17),h:h*(.96+.08*Math.sin(i*5)),r:R,l,c:ch,delay:i*.16})});nameG=GL.grove(nameL);nameG.at=c;nameG.list=nameL;nameG.z=.002;if(still){nameG.g=9;nameG.up=1.2}}
 $('#no').innerHTML=L.length?`<span class="ar" lang="ar" dir="rtl">${esc(a)}</span><br>Read the trees from right to left.`:'Type some letters first.'}
// ---------- lettered plaques on the table of Arabe 5097
let tl=null,orc=0,shown=[],picked=-1,flipT=-9,pickT=-9,hovT=-1;const TX=[190,645],TY=[165,852];
function glyphs(){const c=document.createElement('canvas'),s=128;c.width=8*s;c.height=5*s;const x=c.getContext('2d');x.fillStyle='#000';x.fillRect(0,0,c.width,c.height);x.fillStyle='#fff';x.textAlign='center';x.textBaseline='alphabetic';x.font=`700 ${s*.66}px "Noto Naskh Arabic","Geeza Pro","Sakkal Majalla","Traditional Arabic","Times New Roman",serif`;[...AB].forEach((g,i)=>{const m=x.measureText(g),w=(m.actualBoundingBoxRight-m.actualBoundingBoxLeft)/2,h=(m.actualBoundingBoxAscent-m.actualBoundingBoxDescent)/2;const z=Math.min(1,s*.60/Math.max(m.actualBoundingBoxRight+m.actualBoundingBoxLeft,1),s*.62/Math.max(m.actualBoundingBoxAscent+m.actualBoundingBoxDescent,1));x.save();x.translate((i%8+.5)*s,(Math.floor(i/8)+.5)*s);x.scale(z,z);x.fillText(g,-w,h);x.restore()});return c}
function makeTiles(){const p=page('5097');tl=GL.tiles(160,glyphs());tl.at=p.at;const k=p.w/p.px;tl.wh=[(TX[1]-TX[0])/10*k*.86,(TY[1]-TY[0])/16*k*.86];tl.z=.004;shown=[...ORACLE[0][2]];tl.a=0;tl.hz=new Float32Array(160)}
const cellXY=i=>{const p=page('5097');return p.pt(TX[1]-(i%10+.5)*(TX[1]-TX[0])/10,TY[0]+(Math.floor(i/10)+.5)*(TY[1]-TY[0])/16)};
function setQ(q){orc=q;picked=-1;flipT=now;$('#oa').innerHTML='';$('#oq').value=q}
function touch(i){if(i<0)return;picked=i;pickT=now;const a=ORACLE[orc][3][i%5];const m=/^(.*?)(\s*\((Quran[^)]*)\))?$/.exec(a[1]);$('#oa').innerHTML=`<p class="ar" lang="ar" dir="rtl">${esc(a[0])}</p><p>“${esc(m[1])}”</p><p class="s">${esc(m[3]||'')}. Our translation.</p>`}
function tileAt(x,y){const q=GL.onGround(x/innerWidth,y/innerHeight,.02);if(!q||!tl)return -1;const a=tl.at,dx=q[0]-a.x,dy=q[1]-a.y,u=dx*a.rt[0]+dy*a.rt[1],v=dx*a.up[0]+dy*a.up[1],p=page('5097'),X=(u/p.w+.5)*p.px,Y=(.5-v/p.h)*p.py;const c=Math.floor((TX[1]-X)/(TX[1]-TX[0])*10),r=Math.floor((Y-TY[0])/(TY[1]-TY[0])*16);return c>=0&&c<10&&r>=0&&r<16?r*10+c:-1}
const HUES=5;
function tickTiles(dt){const on=tilesOn&&arrive>.55?1:0;tl.a=clamp(tl.a+(on?dt*1.8:-dt*3),0,1);S.tiles=tl.a>0?tl:null;if(!tl.a)return;const s=ORACLE[orc][2],u=tl.wh[0];
 for(let i=0;i<160;i++){const[x,y]=cellXY(i),r=Math.floor(i/10),f=clamp((now-flipT-(r+i%10)*.022)/.55,0,1);if(f>=.5||still)shown[i]=s[i];let fl=still||f>=1?0:(f<.5?f*Math.PI:(f-1)*Math.PI);
  const grp=tilesOn===2?(Math.floor(now/2.6)%5):picked>=0?picked%5:-1,hit=grp>=0&&i%5===grp,order=picked>=0&&tilesOn===1?((i-picked+160)%160)/160:r/16,t=clamp((now-(tilesOn===2?Math.floor(now/2.6)*2.6:pickT)-order*.9)/.45,0,1),e=still?1:1-Math.pow(1-t,3);
  const first=i===picked&&tilesOn===1,zt=hit?e*u*(first?1.25:.85):(i===hovT&&tilesOn===1?u*.35:0);tl.hz[i]=mix(tl.hz[i],zt,1-Math.exp(-dt*14));const drop=(1-Math.pow(clamp(tl.a*2-(i%7)*.1,0,1),.6))*u*6;
  tl.pos[i*4]=x;tl.pos[i*4+1]=y;tl.pos[i*4+2]=u*.10+tl.hz[i]+drop;tl.pos[i*4+3]=fl;tl.st[i*4]=Math.max(0,AB.indexOf(shown[i]));tl.st[i*4+1]=mix(tl.st[i*4+1],hit?e:0,1-Math.exp(-dt*12));tl.st[i*4+2]=first?1:0;tl.st[i*4+3]=1}}
// ---------- letters over the trees
const lab=$('#lab');let pool=[];
function letters(g,on){const L=g?g.list:[];while(pool.length<L.length){const e=document.createElement('span');e.className='L';lab.appendChild(e);pool.push(e)}pool.forEach((e,i)=>{const t=L[i];if(!t||!on||g.g<t.delay+.75||arrive<.7){e.style.opacity=0;return}const y=t.y-t.h*.13,z=.003,a=g.at,q=GL.project([a.x+a.rt[0]*t.x+a.up[0]*y,a.y+a.rt[1]*t.x+a.up[1]*y,z]);if(e.textContent!==t.c)e.textContent=t.c;e.style.opacity=1;e.style.transform=`translate(${(q[0]*innerWidth).toFixed(1)}px,${(q[1]*innerHeight).toFixed(1)}px) translate(-50%,-50%)`})}
// ---------- each frame
let last=0,fps=[],scale=1;
function size(){const r=Math.min(devicePixelRatio||1,small()?1.75:2)*scale;cv.width=Math.round(innerWidth*r);cv.height=Math.round(innerHeight*r)}
function sheets(){const o=S.v;if(!o)return;const px=S.cam.d*o.px*(cv.height/innerHeight);if(S.cam.d*2*T/cv.height>.26)return;const c=new Map;for(let j=0;j<=14;j++)for(let i=0;i<=22;i++){const q=GL.onGround(i/22,j/14);if(!q)continue;const k=GL.pick(q[0],q[1]);if(k<0)continue;const d=Math.hypot(i/22-.5-S.cam.ox/2,j/14-.5)+(1-j/14)*.2,h=k>>12;if(!c.has(h)||c.get(h)>d)c.set(h,d)}GL.want([...c].sort((a,b)=>a[1]-b[1]).slice(0,26).map(x=>x[0]))}
let sheetT=0;
function frame(t){requestAnimationFrame(frame);now=t/1000;const dt=Math.min(.05,now-last);last=now;if(!READY_T)READY_T=now;if(document.hidden)return;
 if(fl){const k=clamp((now-flT)/fl.T,0,1);arrive=k;base=fl.at(ease(k));if(k>=1)fl=null}
 sx=mix(sx,mx,1-Math.exp(-dt*3));sy=mix(sy,my,1-Math.exp(-dt*3));const c={...base},far=clamp(Math.log(c.d/3)/5,0,1);
 if(!free&&!still){c.up+=sx*mix(.05,.10,far)+Math.sin(now*.11)*.03*(1-far)+far*far*now*.006;c.pitch=clamp(c.pitch+sy*mix(.05,.10,far)+Math.sin(now*.17)*.014,0,1.2)}S.cam=c;
 S.light=(([x,y,z])=>{const l=Math.hypot(x,y,z);return[x/l,y/l,z/l]})([-.35+sx*.55+Math.sin(now*.23)*.16,.42-sy*.5+Math.cos(now*.19)*.12,.80]);{const a=c.up-Math.PI/2,[x,y,z]=S.light;S.light=[x*Math.cos(a)-y*Math.sin(a),x*Math.sin(a)+y*Math.cos(a),z]}
 const ap=(a,b,k)=>still?b:mix(a,b,1-Math.exp(-dt*k));S.mark=ap(S.mark,wantMark||free&&S.fm?1:0,1.6);S.pins=clamp(S.pins+(wantPins||free?dt*.55:-dt*1.6),0,1);if(still)S.pins=wantPins||free?1:0;S.pinS=c.d*.021*(small()?(free?.9:1.4):1);S.pinHot=hot;S.dim=ap(S.dim,wantDim,2.5);if(S.grow<1)S.grow=still?1:clamp((now-READY_T-.3)/3.1,0,1)**.8;
 // the page that the step is about rises out of its place
 S.pages=[];let focus=-1,fa=0;for(const k in pages){const p=pages[k],on=cur&&cur.p===p&&!free;const go_=on&&arrive>.45;p.a=clamp(p.a+(go_?dt*2.2:-dt*3),0,1);if(still)p.a=on?1:0;p.lift=ap(p.lift,go_?1:0,3);p.z=.0012+p.lift*.006;p.curl=p.lift*(treeOn||tilesOn?0:.055);p.wash=ap(p.wash||0,treeOn&&k==='2405'&&treeT>1||tilesOn&&k==='5097'&&arrive>.8?1:0,1.5);p.heatA=ap(p.heatA,on&&cur.heat?1:0,4);if(on&&cur.heat&&arrive>.9)p.scan=still?1.1:Math.min(1.1,p.scan+dt*.34);if(!on)p.scan=p.a>0?p.scan:-.05;if(on&&cur.rect)p.rect=[cur.rect[0]/p.px,cur.rect[1]/p.py,cur.rect[2]/p.px,cur.rect[3]/p.py];p.rectA=ap(p.rectA,on&&cur.rect&&arrive>.85?1:0,2.2);if(p.a>0)S.pages.push(p);if(on){focus=p.i;fa=p.a}}S.focus=focus;S.focusA=fa;
 S.trees=[];if(pages['2405']&&note){const on=treeOn&&!free;note.a=clamp(note.a+(on?dt*3:-dt*3),0,1);if(on&&arrive>.8)treeT+=dt;if(!on&&!note.a)treeT=0;note.g=still?9:treeT*1.05;note.up=still?.92:.92*ease(clamp((treeT-.9)/2.4,0,1));if(note.a)S.trees.push(note)}
 const nv=nameOn&&!free;namePg.a=clamp(namePg.a+(nv&&arrive>.4?dt*2.4:-dt*3),0,1);namePg.lift=namePg.a;if(namePg.a){namePg.at=nameAt();S.pages.push(namePg)}if(nameG){nameG.a=namePg.a;if(nv&&arrive>.75&&!still)nameG.t=(nameG.t||0)+dt;if(!still){nameG.g=(nameG.t||0)*1.1;nameG.up=1.16*ease(clamp(((nameG.t||0)-.3)/1.7,0,1))}if(namePg.a)S.trees.push(nameG)}
 if(tl)tickTiles(dt);GL.draw(cv.width,cv.height,now);letters(nv?nameG:treeOn&&!free?note:null,nv||treeOn&&!free);if(now-sheetT>.18){sheetT=now;sheets()}
 // keep it smooth on slower machines
 if(now-READY_T>6&&scale>.5){fps.push(dt);if(fps.length>70){const m=fps.sort((a,b)=>a-b)[35];fps=[];if(m>.030){scale*=.82;size()}}}}
const namePg={a:0,lift:0,z:.0016,curl:0,blank:1,w:1.5,h:.96};
// ---------- pins, tips, clicks
let hot=-1;const KIND={alphabet:0,tree:0,table:1,verse:1,key:2,read:2,'solved before':2,open:3};
function pinAt(x,y){let b=-1,bd=small()?26:17;FINDS.forEach((f,i)=>{const c=f.c,q=GL.project([c.x,c.y,S.pinS*.86]),d=Math.hypot(q[0]*innerWidth-x,q[1]*innerHeight-y);if(d<bd){bd=d;b=i}});return b}
const label=f=>({alphabet:'Key to the tree letters',tree:'Written in trees',table:'Fortune-telling table',verse:'Letter table that hides verse',key:'Key found, text not read',read:'Read, all or in part','solved before':'Read by an earlier reader',open:'Still unread'})[f.kind];
function tip(x,y,html){const t=$('#tip');t.innerHTML=html;t.hidden=false;const w=t.offsetWidth,h=t.offsetHeight;t.style.left=clamp(x+16,8,innerWidth-w-8)+'px';t.style.top=(y+18+h>innerHeight?y-h-14:y+18)+'px'}
const pinTip=f=>`<b>${esc(f.title)}</b>${f.note?esc(f.note)+'<br>':''}<span>${f.title===label(f)?'':label(f)+'. '}Arabe ${esc(f.ms)}</span>`;
function pageAt(x,y){const q=GL.onGround(x/innerWidth,y/innerHeight);return q?GL.pick(q[0],q[1]):-1}
const canPick=()=>free||step&&(step.id==='pages'||step.id==='practice'||step.id==='end')&&S.cam.d<900;
function hover(x,y){hot=-1;let hit=false;if(tilesOn===1&&!free){hovT=tileAt(x,y);hit=hovT>=0}else hovT=-1;if(wantPins||free){hot=pinAt(x,y);if(hot>=0){tip(x,y,pinTip(FINDS[hot]));hit=true}}if(!hit&&canPick()&&S.cam.d<60){const i=pageAt(x,y);if(i>=0){const v=volAt(i);tip(x,y,`Arabe ${esc(v[0])}<br><span>picture ${viewOf(v,i)}</span>`);hit=true}else $('#tip').hidden=true}else if(hot<0)$('#tip').hidden=true;document.body.classList.toggle('hit',hit)}
function click(x,y){if(tilesOn===1&&!free){touch(tileAt(x,y));return}if(wantPins||free){const k=pinAt(x,y);if(k>=0){open_(FINDS[k].i,FINDS[k]);return}}if(canPick()){const i=pageAt(x,y);if(i>=0){if(S.cam.d>60&&free){const c=GL.cell(i);go({...look(c.x,c.y,14,10,{up:c.t,pitch:.3}),ox:0,oy:0});return}if(S.cam.d<=60)open_(i)}}}
function open_(i,f){const v=volAt(i),n=viewOf(v,i),d=$('#pic');$('#tip').hidden=true;const u=`https://gallica.bnf.fr/ark:/12148/${v[1]}/f${n}.item`;$('#pi').innerHTML='';const im=new Image;im.alt=`Arabe ${v[0]}, picture ${n}`;im.onerror=()=>{im.remove();$('#pi').innerHTML='<p>The picture did not load. Try the link to Gallica below.</p>'};im.src=`https://openapi.bnf.fr/iiif/image/v3/ark:/12148/${v[1]}/f${n}/full/1000,/0/default.jpg`;$('#pi').append(im);
 $('#pt').innerHTML=`${f?`<b>${esc(f.title)}</b>. ${esc(f.note)} `:''}Arabe ${esc(v[0])}, picture ${n}. Image: Bibliothèque nationale de France, <a href="${u}">via Gallica</a>.${f&&f.link?` <a href="${link(f)}">More about it</a>.`:''}`;d.showModal()}
const link=f=>'../'+(/^catalogue/.test(f.link)?'solve/'+f.link.split('n')[1]+'.html':f.link).replace('solve/undefined','');
// ---------- free movement
function setFree(on){free=on;document.body.classList.toggle('free',on);$('#xp').hidden=!on;$('#tip').hidden=true;if(on){wantDim=1;go({...look(0,0,(GL.RO+120)*2,(GL.RO+60)*2,{up:Math.PI/2}),ox:0,oy:0});$('#xc').focus({preventScroll:true})}else{const id=step?step.id:'top';step=null;enter(id,true);$('#exp').focus({preventScroll:true})}}
function zoomAt(x,y,k){if(fl)fl=null;const a=GL.onGround(x,y);base={...base,d:clamp(base.d*k,.7,(GL.RO+140)*4)};arrive=1;S.v=null;S.cam=base;GL.draw(cv.width,cv.height,now);const b=GL.onGround(x,y);if(a&&b){base.x+=a[0]-b[0];base.y+=a[1]-b[1]}lim()}
function lim(){const r=Math.hypot(base.x,base.y),m=GL.RO+40;if(r>m){base.x*=m/r;base.y*=m/r}}
function wire(){const P=new Map;let moved=0,pd=0;
 cv.addEventListener('pointerdown',e=>{P.set(e.pointerId,[e.clientX,e.clientY]);moved=0;if(free){cv.setPointerCapture(e.pointerId);document.body.classList.add('drag');if(fl)fl=null}if(P.size===2){const[a,b]=[...P.values()];pd=Math.hypot(a[0]-b[0],a[1]-b[1])}});
 cv.addEventListener('pointermove',e=>{const o=P.get(e.pointerId);if(!o){if(e.pointerType==='mouse')hover(e.clientX,e.clientY);return}moved+=Math.abs(e.clientX-o[0])+Math.abs(e.clientY-o[1]);if(free){if(P.size===1){const a=GL.onGround(o[0]/innerWidth,o[1]/innerHeight),b=GL.onGround(e.clientX/innerWidth,e.clientY/innerHeight);if(a&&b){base.x+=a[0]-b[0];base.y+=a[1]-b[1];lim()}}P.set(e.pointerId,[e.clientX,e.clientY]);if(P.size===2){const[a,b]=[...P.values()],d=Math.hypot(a[0]-b[0],a[1]-b[1]);if(pd)zoomAt((a[0]+b[0])/2/innerWidth,(a[1]+b[1])/2/innerHeight,pd/d);pd=d}$('#tip').hidden=true}else P.set(e.pointerId,[e.clientX,e.clientY])});
 const up=e=>{const was=P.delete(e.pointerId);document.body.classList.remove('drag');if(e.type==='pointerup'&&was&&moved<8&&!P.size)click(e.clientX,e.clientY)};cv.addEventListener('pointerup',up);cv.addEventListener('pointercancel',up);cv.addEventListener('pointerleave',()=>{hot=-1;hovT=-1;$('#tip').hidden=true});
 cv.addEventListener('wheel',e=>{if(!free)return;e.preventDefault();zoomAt(e.clientX/innerWidth,e.clientY/innerHeight,Math.exp(clamp(e.deltaY*(e.deltaMode?30:1),-240,240)*.0021))},{passive:false});
 addEventListener('pointermove',e=>{mx=e.clientX/innerWidth*2-1;my=e.clientY/innerHeight*2-1});
 addEventListener('keydown',e=>{if(!free||$('#pic').open)return;const k=e.key,s=base.d*.14,u=[Math.cos(base.up),Math.sin(base.up)];if(k==='Escape')setFree(false);else if(k==='+'||k==='=')zoomAt(.5,.5,.7);else if(k==='-')zoomAt(.5,.5,1.43);else if(k==='Enter'&&e.target===document.body)click(innerWidth/2,innerHeight/2);else{const d={ArrowUp:[0,1],ArrowDown:[0,-1],ArrowLeft:[-1,0],ArrowRight:[1,0]}[k];if(!d)return;e.preventDefault();base.x+=(u[0]*d[1]+u[1]*d[0])*s;base.y+=(u[1]*d[1]-u[0]*d[0])*s;lim()}});
 $('#exp').onclick=$('#exp2').onclick=()=>setFree(true);$('#xc').onclick=()=>setFree(false);$('#xin').onclick=()=>zoomAt(.5,.5,.55);$('#xout').onclick=()=>zoomAt(.5,.5,1.8);$('#px').onclick=()=>$('#pic').close();$('#pic').addEventListener('click',e=>{if(e.target===$('#pic'))$('#pic').close()});
 addEventListener('resize',()=>{size();if(step&&!free){const s=step.id;step=null;enter(s,0)}});addEventListener('scroll',watch,{passive:true})}
function watch(){if(free)return;const m=innerHeight*(small()?.62:.5);let b=null;for(const s of $$('main>section')){const c=s.querySelector('.card').getBoundingClientRect(),d=Math.abs((c.top+c.bottom)/2-m);if(!b||d<b[0])b=[d,s.id]}if(b)enter(b[1])}
// ---------- ordinary page parts, which work without the picture too
function parts(){const ch=[];$$('main>section').forEach(s=>{if(s.dataset.r||s.id==='top')ch.push({id:s.id,n:s.dataset.r||'Start',ids:[s.id]});else ch[ch.length-1].ids.push(s.id)});$('#rail').innerHTML=ch.map(c=>`<a href="#${c.id}" data-ids="${c.ids.join(' ')}"><span>${c.n}</span><i></i></a>`).join('');
 document.addEventListener('click',e=>{const a=e.target.closest('a[href^="#"]');if(!a)return;const s=$(a.getAttribute('href'));if(!s)return;e.preventDefault();history.replaceState(null,'',a.getAttribute('href'));to(s)});
 $('#strips').innerHTML=[0,1,2,3,4,5].map(i=>`<div class="st"><canvas width="640" height="150"></canvas><img src="img/p${i}.webp" alt="Practice strip ${i+1}" width="640" height="150"></div>`).join('');
 $$('#strips canvas').forEach((c,i)=>{const im=new Image;im.onload=()=>{const x=c.getContext('2d',{willReadFrequently:true});x.drawImage(im,0,0);let d;try{d=x.getImageData(0,0,640,150)}catch{return}for(let k=0;k<d.data.length;k+=4){const v=clamp((d.data[k]-70)/110,0,1);d.data[k]=255;d.data[k+1]=Math.round(mix(255,128,v));d.data[k+2]=Math.round(mix(255,40,v));d.data[k+3]=255}x.putImageData(d,0,0)};im.src=`img/p${i}-marks.webp`});
 $('#marks').onclick=e=>{const on=$('#strips').classList.toggle('on');e.target.setAttribute('aria-pressed',on);e.target.textContent=on?'Hide the marks':'Show what the model marked'};
 $('#oq').innerHTML=ORACLE.map((o,i)=>`<option value="${i}">${esc(o[0])}</option>`).join('');$('#oq').onchange=e=>setQ(+e.target.value);$('#op').onclick=()=>touch(Math.floor(Math.random()*160));
 $('#ul').innerHTML=OPEN.map((o,i)=>`<button type="button" aria-pressed="${i===0}">${o[1]}</button>`).join('');const pick=i=>{openN=i;$$('#ul button').forEach((b,j)=>b.setAttribute('aria-pressed',i===j));$('#ut').innerHTML=`<p>${OPEN[i][2]}</p><p class="s">Arabe ${OPEN[i][0]}. <a href="../solve/${OPEN[i][4]}.html">Try to read it</a></p>`};$$('#ul button').forEach((b,i)=>b.onclick=()=>{pick(i);if(step&&step.id==='unread')enter('unread',true)});pick(0);
 $('#all').innerHTML=FINDS.map(f=>`<li><b>${esc(f.title)}</b>. ${esc(f.note)} ${label(f)}. ${f.link?`<a href="${link(f)}">Arabe ${esc(f.ms)}</a>`:`Arabe ${esc(f.ms)}`}</li>`).join('');
 $('#nf').onsubmit=e=>{e.preventDefault();if(GL.gl)makeName($('#nm').value);else $('#no').textContent=arabic($('#nm').value)}}
function to(s){const c=s.querySelector('.card').getBoundingClientRect(),y=scrollY+c.top-Math.max(small()?innerHeight-c.height-14:(innerHeight-c.height)/2,12);scrollTo({top:s.id==='top'?0:y,behavior:'instant'});watch()}
function plain(){document.body.className='nogl';const fb={pages:'2405',real:'1224',trees:'2405',fortune:'5097',irmiya:'44',shatturi:'63',incense:'1224',swing:'2828',unread:'2340'};for(const k in fb)$('#'+k+' h2').insertAdjacentHTML('afterend',`<img class="fb" loading="lazy" src="img/${fb[k]}.webp" alt="Arabe ${fb[k]}">`);$('#op').closest('.card').querySelectorAll('select,label,#op').forEach(e=>e.hidden=false)}
async function start(){parts();let ok=false;try{ok=!/nogl/.test(location.search)&&GL.init(cv)}catch(e){console.warn(e)}if(!ok){plain();window.READY=1;return}
 cv.addEventListener('webglcontextlost',e=>{e.preventDefault();plain()});
 try{const[v,a,b]=await Promise.all([fetch('volumes.json').then(r=>r.json()),pic('light.webp'),pic('marks.png')]);v.vols.forEach(x=>{x[0]=x[0].split(/\s*[:,]/)[0].trim()});VOL=v;GL.layout(v.n);
  const th=[];for(let k=1;k<8;k++){const x=v.vols.find(q=>parseInt(q[0])>=k*1000);if(x)th.push(GL.R0+GL.ringOf(x[2]))}GL.data(a,b,v.w,v.h,th)}catch(e){console.warn(e);plain();window.READY=1;return}
 FINDS.forEach((f,i)=>{f.c=GL.cell(f.i)});GL.pins(FINDS.map((f,i)=>({x:f.c.x,y:f.c.y,kind:KIND[f.kind],r:(i*7%39)/39})));note=makeNote();makeTiles();size();wire();makeName($('#nm').value);S.grow=still||location.hash?1:0;S.fm=0;
 const h=$(location.hash||'#top');if(h&&h.closest('main')&&h.id!=='top')to(h);else watch();if(!step)enter('top');now=performance.now()/1000;last=now;requestAnimationFrame(t=>{frame(t);document.body.classList.remove('load');window.READY=1});window.APP={S,enter,touch,setQ,setFree,pages,get base(){return base},get arrive(){return arrive},click,hover,indexOf,volAt,viewOf,get step(){return step},arabic,makeName}}
start()})();
