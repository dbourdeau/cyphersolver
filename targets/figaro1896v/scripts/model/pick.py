# choose between hand-made alternatives (words or phrases) for each code word; every word is judged with its own reading hidden
from vlib import *
import sys
S2=ort.InferenceSession('h.onnx',so,providers=[('DmlExecutionProvider',{'device_id':DEV})]);WT,BI=torch.load('head.pt')
def full(seqs):
    out=torch.empty(len(seqs),768);B=collections.defaultdict(list)
    for i,(s,_) in enumerate(seqs):B[next(b for b in(20,28,40,60,100) if len(s)<=b)].append(i)
    for n,ix in B.items():
        bs={20:128,28:96,40:64,60:32,100:16}[n]
        for a in range(0,len(ix),bs):
            c=ix[a:a+bs];k=len(c);z=next(q for q in(8,16,32,64,96,128) if q>=k);x=np.full((z,n),PAD,dtype=np.int64);p=np.zeros(z,dtype=np.int64);x[k:,:3]=5
            for r,i in enumerate(c):s,q=seqs[i];x[r,:len(s)]=s;p[r]=q
            out[c]=torch.from_numpy(S2.run(None,{'x':x,'m':(x!=PAD).astype(np.int64),'p':p})[0][:k])
    return out
def T(ph):return tuple(t for w in ph.split() for t in tok(w))
def chain(ctxs,phs):
    """ctxs: list of (left ids, right ids). returns {phrase: tensor of logP per context}"""
    J=[];key=[]
    pre=sorted({(len(T(p)),T(p)[:j]) for p in phs for j in range(len(T(p)))})
    for k,q in pre:
        for c,(l,r) in enumerate(ctxs):J.append((l+list(q)+[MASK]*(k-len(q))+r,len(l)+len(q)))
    h=full(J);n=len(ctxs);out={p:torch.zeros(n) for p in phs}
    for z,(k,q) in enumerate(pre):
        lp=torch.log_softmax(h[z*n:(z+1)*n]@WT.T+BI,-1)
        for p in phs:
            t=T(p)
            if len(t)==k and t[:len(q)]==q:out[p]+=lp[:,t[len(q)]]
    return out
def split(words,i,win=24):
    a=max(0,i-win);f=lambda ws:[t for w in ws for t in ([MASK] if w is None else tok(w))]
    return [tk.bos_token_id]+f(words[a:i]),f(words[i+1:i+win]+['.'])+[tk.eos_token_id]
def prior(phs,cache='pri.json'):
    P=json.load(open(cache,encoding='utf-8')) if os.path.exists(cache) else {}
    nd=[p for p in phs if p not in P]
    if nd:
        rng=random.Random(3);C=[]
        for x in rng.sample(ads,40):
            i=rng.randrange(1,len(x));f=[None if rng.random()<.3 else y for y in fill(x,NEW)];C.append(split(f,i))
        for a in range(0,len(nd),60):
            o=chain(C,nd[a:a+60]);P.update({p:float(torch.logsumexp(v,0)-math.log(len(v))) for p,v in o.items()})
        json.dump(P,open(cache,'w',encoding='utf-8'),ensure_ascii=False)
    return P
def judge(w,alts,DIC,P,lam=.7):
    oc=OCC[w][:9];o=chain([split(fill(ads[a],DIC,w),i) for a,i in oc],alts);n=len(OCC[w])
    return sorted(((float(v.mean())*n-lam*(n-1)*P[p],p) for p,v in o.items()),reverse=True)
