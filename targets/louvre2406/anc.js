// anchored solver: some signs fixed to the letter they look like. node anc.js <lang> "z=ⲛ o=ⲟ" <restarts> <iters>
const fs=require('fs');const {build,score,rng}=require('./solve.js');const {Worker,isMainThread,workerData,parentPort}=require('worker_threads');
function solve(M,sg,n,fix,R,restarts,iters,dup){const K=M.K;const free=[...Array(n).keys()].filter(i=>!(i in fix));let bs=-1e9,bk;
 for(let r=0;r<restarts;r++){const key=new Uint8Array(n),cnt=new Int32Array(K);for(let i=0;i<n;i++){key[i]=i in fix?fix[i]:R()*K|0;cnt[key[i]]++}
  const D=()=>{let d=0;for(let i=0;i<K;i++)if(cnt[i]>1)d+=cnt[i]-1;return d*dup};let cur=score(M,sg,key)-D();
  for(let it=0;it<iters;it++){const T=4*Math.pow(.05,it/iters);const i=free[R()*free.length|0];const a=key[i];let j=-1,b;if(R()<.5){j=free[R()*free.length|0];b=key[j];if(a==b)continue;key[i]=b;key[j]=a}else{b=R()*K|0;if(a==b)continue;key[i]=b;cnt[a]--;cnt[b]++}
   const s=score(M,sg,key)-D();if(s>=cur||R()<Math.exp((s-cur)/T)){cur=s;if(cur>bs){bs=cur;bk=key.slice()}}else{key[i]=a;if(j>=0)key[j]=b;else{cnt[a]++;cnt[b]--}}}}
 return [bs,Array.from(bk)]}
if(!isMainThread){const w=workerData;const M=build(w.lang+'.txt',3e6);const fix={};for(const [i,ch] of w.fix)fix[i]=M.A.indexOf(ch);const r=solve(M,w.sg,w.n,fix,rng(w.seed),w.rs,w.it,w.pen);parentPort.postMessage({r,A:M.A})}
else{const [,,lang,anch,rs,it]=process.argv;const lines=fs.readFileSync(process.env.TR||'tr2.txt','utf8').split(/\r?\n/).filter(l=>l&&l[0]!='#').map(l=>l.trim().split(/\s+/).slice(1));
 const types=[...new Set(lines.flat().filter(t=>!t.endsWith('?')))];const sg=[];for(const l of lines){let c=[];for(const t of l){if(t.endsWith('?')){if(c.length)sg.push(c);c=[]}else c.push(types.indexOf(t))}if(c.length)sg.push(c)}
 const sets=anch.split(';');(async()=>{const out=await Promise.all(sets.map((s,k)=>new Promise((ok,no)=>{const fix=s.trim()?s.trim().split(/\s+/).map(p=>{const [a,b]=p.split('=');return [types.indexOf(a),b]}):[];const w=new Worker(__filename,{workerData:{lang,fix,sg,n:types.length,seed:k+1,rs:+rs,it:+it,pen:+(process.env.DUP||3)}});w.on('message',m=>ok([s,m]));w.on('error',no)})));
 for(const [s,{r,A}] of out){console.log('['+s.trim()+']',r[0].toFixed(1));console.log('  '+types.map((t,i)=>t+'='+A[r[1][i]]).join(' '));console.log('  '+sg.map(g=>g.map(i=>A[r[1][i]]).join('')).join(' | '))}})()}
