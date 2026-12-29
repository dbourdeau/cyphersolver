# Library is lemmatised, so match sequences of three long words by their first 4 cleaned letters.
import json,time,sys,os,collections,numpy as np,pyarrow.parquet as pq
from concurrent.futures import ProcessPoolExecutor,ThreadPoolExecutor
D='C:/Users/dbour/comma-corpus/data/parts_000%d.jsonl';cache={}
def pid(w):
    r=cache.get(w)
    if r is None:
        from m import norm
        s=norm(w)
        r=-1 if len(s)<5 else ((ord(s[0])-97)*17576+(ord(s[1])-97)*676+(ord(s[2])-97)*26+ord(s[3])-97)
        if len(cache)<3_000_000:cache[w]=r
    return r
def lib(T):
    return [(np.array([p for p in map(pid,t.split()) if p>=0],np.int32),t[:150]) for t in T]
def q(a):
    from m import norm
    file,off,bl=a
    with open(D%file,'rb') as f:f.seek(off);d=json.loads(f.readline())
    need=dict((b,[]) for b in bl);n=0
    for l in d['text'].split('\n'):
        b=n//4000
        if b in need:need[b]+=[p for p in map(pid,l.split()) if p>=0]
        n+=len(norm(l))
    return {b:np.array(v,np.int32) for b,v in need.items()}
def tri(a):
    a=a.astype(np.uint64);N=np.uint64(456976)
    return (a[:-2]*N+a[1:-1])*N+a[2:] if len(a)>2 else np.zeros(0,np.uint64)
if __name__=='__main__':
    t0=time.time()
    if not os.path.exists('stem.npy'):
        f=pq.ParquetFile('../latin_cc/latin-cc-170m.parquet');W=[];M=[];pos=0
        def batches():
            for b in f.iter_batches(batch_size=16,columns=['lemmas']):yield [x or '' for x in b.to_pydict()['lemmas']]
        with ProcessPoolExecutor(6) as ex:
            for r in ex.map(lib,batches()):
                for a,h in r:W.append(a);M.append([pos,len(a),h]);pos+=len(a)
        np.save('stem.npy',np.concatenate(W));json.dump(M,open('stem.json','w',encoding='utf8'),ensure_ascii=False)
        print('library',len(M),'works',pos,'long words',round(time.time()-t0),flush=True)
    ms=json.load(open('full/ms.json',encoding='utf8'));R=json.load(open('runs.json',encoding='utf8'));A=json.load(open('anchors.json',encoding='utf8'));mm={(x['file'],x['off']):i for i,x in enumerate(ms)}
    for a in A:
        i=mm.get((a['file'],a['off']))
        if i is not None and a['id'] in('off','caes','livy','cat','deor','luc') and a['pos']//4000+4<ms[i]['nw']:R.append(dict(i=i,start=a['pos']//4000+1,len=3,ctl=a['id'],ms=ms[i]['ms']))
    need=collections.defaultdict(set)
    for x in R:need[x['i']]|=set(range(x['start'],x['start']+x['len']))
    I=list(need);Q={}
    with ProcessPoolExecutor(6) as ex:
        for i,r in zip(I,ex.map(q,[(ms[i]['file'],ms[i]['off'],sorted(need[i])) for i in I],chunksize=8)):
            for b,v in r.items():Q[i,b]=v
    print('blocks read',len(Q),round(time.time()-t0),flush=True)
    key=list(Q);T=[np.unique(tri(Q[k])) for k in key];qh=np.concatenate(T);qb=np.repeat(np.arange(len(key)),[len(t) for t in T]);o=np.argsort(qh,kind='stable');qh,qb=qh[o],qb[o]
    S=np.load('stem.npy');M=json.load(open('stem.json',encoding='utf8'));ST=np.array([m[0] for m in M])
    def g(s):
        h=tri(S[s:s+4_000_002]);l=np.searchsorted(qh,h);r=np.searchsorted(qh,h,'right');n=r-l;p=np.nonzero((n>0)&(n<=40))[0];l,n=l[p],n[p]
        ix=np.repeat(l-np.concatenate(([0],np.cumsum(n)[:-1])),n)+np.arange(n.sum()) if len(n) else np.zeros(0,np.int64)
        return qb[ix].astype(np.uint64)<<np.uint64(36)|np.repeat(p+s,n).astype(np.uint64)
    with ThreadPoolExecutor(6) as ex:P=np.concatenate(list(ex.map(g,range(0,len(S),4_000_000))))
    print('pairs',len(P),round(time.time()-t0),flush=True)
    best=np.zeros(len(key),np.int32);where=np.zeros(len(key),np.int64);W=500;m36=np.uint64((1<<36)-1)
    for sh in(0,W//2):
        u,c=np.unique((P>>np.uint64(36))<<np.uint64(36)|((P&m36)+np.uint64(sh))//np.uint64(W),return_counts=True);b=(u>>np.uint64(36)).astype(np.int64);o=np.lexsort((c,b));b,c,u=b[o],c[o],u[o];l=np.nonzero(np.append(b[1:]!=b[:-1],True))[0]
        z=c[l]>best[b[l]];best[b[l][z]]=c[l][z];where[b[l][z]]=(u[l][z]&m36).astype(np.int64)*W-sh+W//2
    ix={k:j for j,k in enumerate(key)}
    for x in R:
        J=[ix[x['i'],b] for b in range(x['start'],x['start']+x['len'])];x['hits']=[int(best[j]) for j in J];x['words']=[len(T[j]) for j in J];j=max(J,key=lambda j:best[j]);x['work']=M[max(0,int(np.searchsorted(ST,where[j],'right'))-1)][2]
    json.dump(R,open('matched.json','w',encoding='utf8'),ensure_ascii=False)
    ed=[0,1,2,3,4,5,6,8,10,15,20,40,10**6];h=lambda c:np.histogram([v for x in R if ('ctl' in x)==c for v in x['hits']],ed)[0]
    print('bins',ed[:-1]);print('shortlist',h(False));print('controls ',h(True))
    for t in set(x.get('ctl') for x in R)-{None}:print(t,sorted(max(x['hits']) for x in R if x.get('ctl')==t))
    print(round(time.time()-t0),'s')
