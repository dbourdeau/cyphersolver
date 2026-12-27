const {Worker}=require('worker_threads');const fs=require('fs');const {build,rng}=require('./solve.js');
const [,,lang,mode,seed0,restarts,iters]=process.argv;const file=lang+'.txt',maxn=3000000;
const lines=fs.readFileSync(process.env.TR||'tr.txt','utf8').split(/\r?\n/).filter(l=>l&&l[0]!='#').map(l=>l.trim().split(/\s+/).slice(1));
const types=[...new Set(lines.flat().filter(t=>!t.endsWith('?')))];
function toSeg(L){const o=[];for(const l of L){let c=[];for(const t of l){if(t.endsWith('?')){if(c.length)o.push(c);c=[]}else c.push(types.indexOf(t))}if(c.length)o.push(c)}return o}
function go(sg,n,seed){return new Promise((ok,no)=>{const w=new Worker('./solve.js',{workerData:{file,sg,n,seed,restarts:+restarts,iters:+iters,dup:+(process.env.DUP||3),maxn}});w.on('message',ok);w.on('error',no)})}
(async()=>{const real=toSeg(lines);
 if(mode=='real'||mode=='rev'||mode=='shuf'){const jobs=[];for(let i=0;i<10;i++){let sg=real;if(mode=='rev')sg=real.map(s=>s.slice().reverse());if(mode=='shuf'){const R=rng(1000+i+ +seed0);const f=real.flat();for(let k=f.length-1;k>0;k--){const j=R()*(k+1)|0;[f[k],f[j]]=[f[j],f[k]]}let q=0;sg=real.map(s=>s.map(()=>f[q++]))}jobs.push(go(sg,types.length,+seed0+i).then(r=>({r,sg})))}
  const out=await Promise.all(jobs);out.sort((a,b)=>b.r.all[0][0]-a.r.all[0][0]);console.log(lang,mode,'scores',out.map(o=>o.r.all[0][0].toFixed(1)).join(' '));
  for(const o of out.slice(0,mode=='shuf'?0:3)){const {A,all}=o.r;const k=all[0][1];console.log(all[0][0].toFixed(1),types.map((t,i)=>t+'='+A[k[i]]).join(' '));console.log(o.sg.map(s=>s.map(i=>A[k[i]]).join('')).join(' | '))}}
 else{const M=build(file,maxn);const jobs=[];for(let i=0;i<10;i++){const R=rng(77+i+ +seed0);const st=R()*(M.x.length-5000)|0;let q=st;const map={};let n=0;const cl=real.map(s=>s.map(()=>{const a=M.x[q++];if(!(a in map))map[a]=n++;return map[a]}));const NZ=+(process.env.NOISE||0);const sg=cl.map(s=>s.map(v=>R()<NZ?(R()*n|0):v));const inv=Object.fromEntries(Object.entries(map).map(([a,b])=>[b,+a]));jobs.push(go(sg,n,+seed0+i).then(r=>{const k=r.all[0][1];let c=0,t=0;const cf=cl.flat();cf.forEach((v,j)=>{t++;if(k[v]==inv[v])c++});let tr=0;return [r.all[0][0].toFixed(1),(100*c/t).toFixed(0)+'%',n]}))}
  console.log(lang,'control',(await Promise.all(jobs)).map(x=>x.join('/')).join('  '))}})()
