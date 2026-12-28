// homophonic controls of the real layout: rare letters 1 sign, the commonest H letters 2 signs. usage: node hom.js <lang> <H> <seed> <restarts> <iters>
const {Worker}=require('worker_threads');const fs=require('fs');const {build,rng}=require('./solve.js');
const [,,lang,H,seed0,restarts,iters]=process.argv;const file=lang+'.txt',maxn=3000000;
const lines=fs.readFileSync(process.env.TR||'tr2.txt','utf8').split(/\r?\n/).filter(l=>l&&l[0]!='#').map(l=>l.trim().split(/\s+/).slice(1));
const seg=[];for(const l of lines){let c=0;for(const t of l){if(t.endsWith('?')){if(c)seg.push(c);c=0}else c++}if(c)seg.push(c)}
const M=build(file,maxn);const uni=[...Array(M.K).keys()].sort((a,b)=>M.L[0][b]-M.L[0][a]);const dbl=new Set(uni.slice(0,+H));
function go(sg,n,seed){return new Promise((ok,no)=>{const w=new Worker('./solve.js',{workerData:{file,sg,n,seed,restarts:+restarts,iters:+iters,dup:+(process.env.DUP||1),maxn}});w.on('message',ok);w.on('error',no)})}
(async()=>{const J=[];for(let i=0;i<10;i++){const R=rng(177+i+ +seed0);let q=R()*(M.x.length-5000)|0;const map={},inv=[];let n=0;const sg=seg.map(k=>Array.from({length:k},()=>{const a=M.x[q++];const v=a+(dbl.has(a)&&R()<.5?'b':'');if(!(v in map)){map[v]=n++;inv.push(a)}return map[v]}));
 const f=sg.flat(),c={};f.forEach(v=>c[v]=(c[v]||0)+1);const ic=Object.values(c).reduce((s,v)=>s+v*(v-1),0)/f.length/(f.length-1);
 J.push(go(sg,n,+seed0+i).then(r=>{const k=r.all[0][1];let g=0;f.forEach(v=>{if(k[v]==inv[v])g++});return r.all[0][0].toFixed(0)+'/'+(100*g/f.length).toFixed(0)+'%/'+n+'/'+ic.toFixed(3)}))}
 console.log(lang,'H',H,(await Promise.all(J)).join('  '))})()
