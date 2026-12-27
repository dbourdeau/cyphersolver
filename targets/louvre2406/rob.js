const {Worker,isMainThread,workerData,parentPort}=require('worker_threads');const fs=require('fs');const {build,rng}=require('./solve.js');
function mk(M,sg,eps,B){const {K,L}=M;const K4=K**4;const le=Math.log(1-eps),ln=Math.log(eps);const cand=M.cand;
 const hs=new Int32Array(B),ss=new Float64Array(B),nh=new Int32Array(B),ns=new Float64Array(B);
 return key=>{let tot=0;for(const g of sg){let m=1;hs[0]=0;ss[0]=0;for(let i=0;i<g.length;i++){let c=0,worst=-1e18;const lv=Math.min(i,4),T=L[lv];const kl=key[g[i]];
   const add=(h,s)=>{ if(c==B&&s<=ns[c-1])return; for(let q=0;q<c;q++)if(nh[q]==h){if(s<=ns[q])return;for(let z=q;z<c-1;z++){nh[z]=nh[z+1];ns[z]=ns[z+1]}c--;break}
     let p=c<B?c++:B-1;while(p>0&&ns[p-1]<s){ns[p]=ns[p-1];nh[p]=nh[p-1];p--}ns[p]=s;nh[p]=h};
   for(let b=0;b<m;b++){const base=(i<5?hs[b]:hs[b]%K4)*K;add(base+kl,ss[b]+le+T[base+kl]);
     if(b<4)for(const a of cand){if(a==kl)continue;const h=base+a;add(h,ss[b]+ln+T[h]+L[0][a]*0.5)}}
   m=c;for(let q=0;q<c;q++){hs[q]=nh[q];ss[q]=ns[q]}}
  tot+=ss[0]}return tot}}
if(!isMainThread){const {file,sg,n,seed,restarts,iters,eps,maxn,B}=workerData;const M=build(file,maxn);const K=M.K;M.cand=[...Array(K).keys()].sort((a,b)=>M.L[0][b]-M.L[0][a]).slice(0,14);
 const R=rng(seed);const f=mk(M,sg,eps,B);const {solve}=require('./solve.js');const pre=solve(M,sg,n,R,20,60000,3).slice(0,restarts);const res=[];
 for(let r=0;r<restarts;r++){const key=Uint8Array.from(pre[r][1]);const cnt=new Int32Array(K);key.forEach(k=>cnt[k]++);const D=()=>{let d=0;for(let i=0;i<K;i++)if(cnt[i]>1)d+=cnt[i]-1;return d*3};let cur=f(key)-D(),lb=cur,lk=key.slice();
  for(let it=0;it<iters;it++){const T=3.5*Math.pow(0.08,it/iters);const i=R()*n|0,j=R()*n|0,a=key[i];const sw=R()<.55;const b=sw?key[j]:R()*K|0;if(a==b)continue;key[i]=b;if(sw)key[j]=a;else{cnt[a]--;cnt[b]++}const s=f(key)-D();if(s>=cur||R()<Math.exp((s-cur)/T)){cur=s;if(s>lb){lb=s;lk=key.slice()}}else{key[i]=a;if(sw)key[j]=b;else{cnt[a]++;cnt[b]--}}}
  res.push([lb,Array.from(lk)])}
 res.sort((a,b)=>b[0]-a[0]);parentPort.postMessage({A:M.A,all:res})}
else{const [,,lang,mode,seed0,restarts,iters]=process.argv;const file=lang+'.txt',maxn=2000000;const NZ=+(process.env.NOISE||0),EPS=+(process.env.EPS||.1);
 const lines=fs.readFileSync(process.env.TR||'tr.txt','utf8').split(/\r?\n/).filter(l=>l&&l[0]!='#').map(l=>l.trim().split(/\s+/).slice(1));const types=[...new Set(lines.flat().map(t=>t.replace('?','')))];
 const real=lines.map(l=>l.map(t=>types.indexOf(t.replace('?',''))));
 const go=(sg,n,seed)=>new Promise((ok,no)=>{const w=new Worker(__filename,{workerData:{file,sg,n,seed,restarts:+restarts,iters:+iters,eps:EPS,maxn,B:8}});w.on('message',ok);w.on('error',no)});
 (async()=>{const J=[];if(mode=='ctl'){const M=build(file,maxn);for(let i=0;i<10;i++){const R=rng(77+i+ +seed0);let q=R()*(M.x.length-5000)|0;const map={};let n=0;const cl=real.map(s=>s.map(()=>{const a=M.x[q++];if(!(a in map))map[a]=n++;return map[a]}));const sg=cl.map(s=>s.map(v=>R()<NZ?(R()*n|0):v));const inv=Object.fromEntries(Object.entries(map).map(([a,b])=>[b,+a]));J.push(go(sg,n,+seed0+i).then(r=>{const k=r.all[0][1];let c=0,t=0;cl.flat().forEach(v=>{t++;if(k[v]==inv[v])c++});return r.all[0][0].toFixed(0)+'/'+(100*c/t).toFixed(0)+'%'}))}console.log(lang,'ctl noise',NZ,(await Promise.all(J)).join('  '))}
 else{for(let i=0;i<10;i++){let sg=real;if(mode=='rev')sg=real.map(s=>s.slice().reverse());if(mode=='shuf'){const R=rng(1000+i+ +seed0);const f=real.flat();for(let k=f.length-1;k>0;k--){const j=R()*(k+1)|0;[f[k],f[j]]=[f[j],f[k]]}let q=0;sg=real.map(s=>s.map(()=>f[q++]))}J.push(go(sg,types.length,+seed0+i))}const out=(await Promise.all(J)).sort((a,b)=>b.all[0][0]-a.all[0][0]);console.log(lang,mode,out.map(o=>o.all[0][0].toFixed(0)).join(' '));if(mode!='shuf')for(const o of out.slice(0,2)){const k=o.all[0][1];console.log(types.map((t,i)=>t+'='+o.A[k[i]]).join(' '));console.log(real.map(s=>s.map(i=>o.A[k[i]]).join('')).join(' | '))}}})()}
