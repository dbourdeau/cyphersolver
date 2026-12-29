import json,numpy as np,os,collections,sys
import lm5
W=4000;z=np.load('full/win.npz');tot,sh,best,who=z['tot'],z['sh'],z['best'],z['who'];ms=json.load(open('full/ms.json',encoding='utf8'));nw=len(tot)
frac=sh/np.maximum(tot,1);mm={(x['file'],x['off']):x for x in ms}
A=json.load(open('anchors.json',encoding='utf8'));cls={'P':[], 'V':[]};work=collections.defaultdict(list)
for a in A:
    x=mm.get((a['file'],a['off']))
    if x is None:continue
    ln={'mil':8,'catil':8,'inv':25,'cat':14,'jug':28}.get(a['id'],35);w=a['pos']//W+1
    v=np.arange(x['w0']+w,min(x['w0']+w+ln,x['w0']+x['nw']-1));v=v[best[v]>=5]   # keep blocks confirmed by another copy
    cls[a['kind']].append(v)
    allv=np.arange(x['w0']+w,min(x['w0']+w+ln,x['w0']+x['nw']-1));work[a['id']].append(allv)
rng=np.random.default_rng(0)
known=rng.choice(np.nonzero(best>=20)[0],16000,replace=False)
cp=np.unique(np.concatenate(cls['P']));cv=np.unique(np.concatenate(cls['V']));cap=lambda v:rng.permutation(v)[:6000]
isms=np.zeros(nw,np.int32)
for i,x in enumerate(ms):isms[x['w0']:x['w0']+x['nw']]=i
need={'gen':known,'cp':cap(cp),'cv':cap(cv)};txt={k:[] for k in need}
bychunk=collections.defaultdict(list)
for k,v in need.items():
    for w in v:bychunk[ms[isms[w]]['chunk']].append((k,int(w)))
for c,v in bychunk.items():
    a=np.memmap(c+'.bin',np.uint8,'r')
    for k,w in v:
        x=ms[isms[w]];s=x['start']+(w-x['w0'])*W;txt[k].append(np.array(a[s:min(s+W,x['start']+x['n'])]))
L={k:lm5.build(v) for k,v in txt.items()}
K3=['gen','cp','cv'];LL=np.stack([L[k] for k in K3],1);SS=np.zeros((nw,3),np.float32)
from concurrent.futures import ThreadPoolExecutor
bc=collections.defaultdict(list)
for x in ms:bc[x['chunk']].append(x)
def sc(c):
    a=np.fromfile(c+'.bin',np.uint8)
    for x in bc[c]:lm5.score3(a,x['start'],x['n'],W,LL,SS[x['w0']:x['w0']+x['nw']])
lm5.score3(np.full(5000,97,np.uint8),0,5000,W,LL,np.zeros((2,3),np.float32))
import time;t0=time.time()
with ThreadPoolExecutor(8) as ex:list(ex.map(sc,list(bc)))
print('scored in',round(time.time()-t0),'s',flush=True);S={k:SS[:,i] for i,k in enumerate(K3)}
np.savez('scores.npz',frac=frac,best=best,who=who,isms=isms,**S)
g=S['gen'];print('readability percentiles, known blocks',np.percentile(g[known],[5,25,50,75]).round(3))
print('all',np.percentile(g[g>-9],[5,25,50,75]).round(3))
for k,v in work.items():
    v=[u for u in v if len(u)]
    if not v:continue
    u=np.concatenate(v);r=u[g[u]>np.percentile(g[known],10)]
    print(k,'copies',len(v),'blocks',len(u),'readable',len(r),'called unique',round(float((best[r]<=2).mean()),3) if len(r) else None,'style',np.round(np.median(S['cp'][r]-g[r]),3) if len(r) else None)
