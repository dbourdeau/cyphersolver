const fs=require('fs');const {Worker,isMainThread,workerData,parentPort}=require('worker_threads');
function build(file,maxn){let s=fs.readFileSync(file,'utf8');const step=Math.max(1,Math.floor(s.length/maxn));if(s.length>maxn){const k=Math.floor(maxn/50000);let o='';for(let i=0;i<k;i++)o+=s.substr(Math.floor(i*(s.length-50000)/k),50000);s=o}
 const A=[...new Set(s)].sort();const idx={};A.forEach((c,i)=>idx[c]=i);const K=A.length;const x=Uint8Array.from(s,c=>idx[c]);
 const P=[];let prev=null;for(let n=1;n<=5;n++){const sz=K**n;const c=new Float32Array(sz);let m=K**(n-1);let h=0;for(let i=0;i<x.length;i++){h=(h%m)*K+x[i];if(i>=n-1)c[h]++}
  const p=new Float32Array(sz);const ctx=sz/K;for(let j=0;j<ctx;j++){let t=0,u=0;for(let a=0;a<K;a++){const v=c[j*K+a];t+=v;if(v)u++}const lam=t?t/(t+u*1.5):0;const bj=n>1?(j%(ctx/K||1)):0;for(let a=0;a<K;a++){const back=n>1?prev[(ctx>=K?(j%(ctx/K)):0)*K+a]:1/K;p[j*K+a]=lam*(t?c[j*K+a]/t:0)+(1-lam)*back}}
  P.push(p);prev=p}
 return {A,K,x,L:P.map(p=>p.map(Math.log))}}
function segs(tok){return tok}
function score(M,segs,key){const {K,L}=M;let s=0;for(const g of segs){let h=0;for(let i=0;i<g.length;i++){const a=key[g[i]];if(i<5)h=h*K+a;else h=(h%(K**4))*K+a;s+=L[Math.min(i,4)][h]}}return s}
function rng(seed){return()=>{seed|=0;seed=seed+0x6D2B79F5|0;let t=Math.imul(seed^seed>>>15,1|seed);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
function solve(M,sg,n,R,restarts,iters,dup){const K=M.K;let best=-1e9,bk=null,all=[];
 const uni=[...Array(K).keys()].sort((a,b)=>M.L[0][b]-M.L[0][a]);
 for(let r=0;r<restarts;r++){const key=new Uint8Array(n);const cnt=new Int32Array(K);const p=[...Array(K).keys()].sort(()=>R()-.5);for(let i=0;i<n;i++){key[i]=p[i%K];cnt[key[i]]++}
  const D=()=>{let d=0;for(let i=0;i<K;i++)if(cnt[i]>1)d+=cnt[i]-1;return d*dup};let cur=score(M,sg,key)-D();let lb=cur,lk=key.slice();
  for(let it=0;it<iters;it++){const T=4*Math.pow(0.05,it/iters);const i=R()*n|0;if(R()<.55){const j=R()*n|0;if(i==j)continue;const a=key[i],b=key[j];key[i]=b;key[j]=a;const s=score(M,sg,key)-D();if(s>=cur||R()<Math.exp((s-cur)/T))cur=s;else{key[i]=a;key[j]=b}}
   else{const a=key[i],b=R()*K|0;if(a==b)continue;key[i]=b;cnt[a]--;cnt[b]++;const s=score(M,sg,key)-D();if(s>=cur||R()<Math.exp((s-cur)/T))cur=s;else{key[i]=a;cnt[a]++;cnt[b]--}}
   if(cur>lb){lb=cur;lk=key.slice()}}
  all.push([lb,Array.from(lk)]);if(lb>best){best=lb;bk=lk}}
 all.sort((a,b)=>b[0]-a[0]);return all}
module.exports={build,solve,score,rng};
if(!isMainThread&&workerData.dup!==undefined){const {file,sg,n,seed,restarts,iters,dup,maxn}=workerData;const M=build(file,maxn);const al=solve(M,sg,n,rng(seed),restarts,iters,dup);parentPort.postMessage({A:M.A,all:al.slice(0,4)})}
