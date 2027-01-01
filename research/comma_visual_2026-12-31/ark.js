// node ark.js <ark app lib folder>   writes docs/comma/ark.js: which lights mention the Ark, and what the books say became of it.
const fs=require('fs'),vm=require('vm'),path=require('path'),D=path.join(__dirname,'../../docs/comma/'),A=process.argv[2]+'/';
const load=f=>{const c={window:{}};vm.createContext(c);vm.runInContext(fs.readFileSync(f,'utf8')+';this.N_=typeof NAMES!="undefined"?NAMES:window.NAMES',c);return c};
const NM=load(D+'names.js').N_,S=NM.s.split('\n'),Q=NM.q.split('\n'),M=load(A+'mentions.js').window.MENTIONS,C=load(A+'claims.js').window.CLAIMS;
const nz=x=>x.replace(/Bibliothèque nationale de France, Département des manuscrits, |BnF /g,'BnF').toLowerCase().normalize('NFD').replace(/[^a-z0-9]/g,'');
const by=new Map;S.forEach((x,i)=>{const k=nz(x);by.set(k,by.has(k)?-1:i)});const bq=new Map;Q.forEach((q,i)=>q&&bq.set(q,bq.has(q)?-1:i));
const light=(n,q)=>{const a=by.get(nz(n));return a>=0?a:q&&bq.get(q)>=0?bq.get(q):-1};
const ms=new Map(M.ms.map(r=>[r[0],light(r[0],(r[5].match(/Q(\d+)/)||[])[1])]));const all=[...new Set([...ms.values()].filter(i=>i>=0))].sort((a,b)=>a-b);
// The 81 passages of the noisy group 3a, each read (31 Dec 2026). Numbers are their order in claims.js.
const ROME=[5,6,15,16,24,30,31,34,35,36,37,39,41,42,43,44,51,55,57,58,61,62,64,65,66,67,69,70,71,73,74,75,76,77,78,79,80],COPY=[2,3,7,11,12,13,14,17,20,21,23,27,29,34,48,49,52,53,55,56,59,60,63];
// Group 4 held four copies of Comestor's second Ark that never mention the Messiah (independent check, 31 Dec 2026).
const NOT=/Angers.*Ms\. 28\b|Chantilly.*Ms\. 22$|Metz.*1165|Latin 9710$/;
const p3=C.passages.filter(p=>p[0]=='3a'),of=k=>C.passages.filter(p=>p[0]==k).map(p=>p[1]);
const FIX=of('4').filter(n=>/Metz.*1165|Latin 9710$/.test(n));console.log('moved',of('4').filter(n=>NOT.test(n)),FIX);
const G={cave:of('1a'),rock:of('1b'),sinai:of('1c'),tomb:of('1d'),temple:of('2'),rome:[...ROME.map(i=>p3[i][1]),'Arras. Médiathèque municipale, Ms. 184',...[...ms.keys()].filter(k=>/Reims.*Ms\. 378$/.test(k))],copy:[...of('3b'),...FIX,...[...ms.keys()].filter(k=>/Assemblée nationale, Ms\. 3$/.test(k)),...COPY.map(i=>p3[i][1])],messiah:of('4').filter(n=>!NOT.test(n)),never:of('5')};
const out={},miss=[];for(const k in G){const s=new Set;for(const n of new Set(G[k])){const i=ms.get(n)??light(n);i>=0?s.add(i):miss.push(k+' '+n)}out[k]=[...s].sort((a,b)=>a-b)}
const n={};for(const k in G)n[k]=new Set(G[k]).size;const uni=new Set(Object.values(out).flat());
const W={latin2287:/Latin 2287$/,arras184:/^Arras.*Ms\. 184$/,latin5129:/Latin 5129$/,latin16551:/Latin 16551$/,charleville171:/Charleville.*Ms\. 171 \(vol\. 2/,latin14265:/Latin 14265$/,assemblee3:/Assemblée nationale, Ms\. 3$/,latin12315:/Latin 12315$/,latin15038:/Latin 15038$/},wit={};
for(const k in W){const h=S.map((s,i)=>W[k].test(s)?i:-1).filter(i=>i>=0);wit[k]=h.length==1?h[0]:-1;if(h.length!=1)console.log('witness?',k,h.map(i=>S[i]))}
const d=new Uint16Array(all.length);let l=0;all.forEach((v,i)=>{d[i]=v-l;l=v});
fs.writeFileSync(D+'ark.js','// Written by research/comma_visual_2026-12-31/ark.js\nwindow.ARK='+JSON.stringify({n:M.ms.length,mentions:M.rows.length,all:Buffer.from(d.buffer).toString('base64'),count:n,any:uni.size,fates:out,wit})+';\n');
console.log(M.ms.length,all.length,M.rows.length,n,'any',uni.size,'sum',Object.values(out).reduce((a,b)=>a+b.length,0),miss,wit);
