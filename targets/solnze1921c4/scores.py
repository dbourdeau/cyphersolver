'''Optional score replay. Supply the directory holding DVP II.txt, III.txt and V.txt.'''
from collections import defaultdict
from pathlib import Path
from itertools import groupby
import hashlib, json, re, sys
import numpy as np
from replay import D, read, key, tape, body

def model(path, cfg):
    text=''.join(read(path/(s+'.txt')) for s in ('II','III','V'))
    text=re.sub('[^а-я]','', text.lower().replace('ё','е').replace('й','и').replace('ъ','ь'))
    labels={v:j for j,v in enumerate(cfg['tokens'])}
    buf=bytes(labels.get(c,0) for c in text)
    assert hashlib.sha256(buf).hexdigest()==cfg['digest'], 'DVP normalized text digest'
    x=np.frombuffer(buf,dtype='uint8').astype('int32')
    z=x
    count=[None]
    for i in range(1,5):
        if i>1:z=z[:-1]*30+x[i-1:]
        count.append(np.bincount(z,minlength=30**i))
    p=(count[1]+50/30)/(len(x)+50)
    for n in range(2,5):
        weight=12 if n==4 else 25 if n==3 else 50
        p=(count[n]+weight*np.tile(p,30))/np.repeat(count[n-1]+weight,30)
    return np.log(p)
def summary(x,observed):
    sd=x.std()
    return {'mean':round(float(x.mean()),4),'sd':round(float(sd),4),
            'max':round(float(x.max()),4),'ge':int((x>=observed-1e-10).sum()),'n':len(x),
            'z':round(float((observed-x.mean())/sd),2) if sd else None}
def restricted(seq,rng,n):
    # Random permutations within message, contiguous run, absolute parity and
    # C>D/C<D state. Carry full pair with CD. Freeze both members of each
    # immediate double. Reject newly created doubles, independently per run.
    y=[]
    # Use local blocks with frozen ends to retain slow drift and avoid rare-event rejection.
    for raw in (r[i:i+76] for r in seq for i in range(0,len(r),76)):
        m=len(raw)
        x=np.asarray([int(u[:2]) for u in raw])
        locked=np.zeros(m,dtype=bool)
        locked[0]=locked[-1]=True
        locked[:-1]|=x[:-1]==x[1:]
        locked[1:]|=x[:-1]==x[1:]
        classes=defaultdict(list)
        for i,u in enumerate(raw):
            if not locked[i]:classes[i%2, np.sign(int(u[2])-int(u[3]))].append(i)
        cols=[np.asarray(v) for v in classes.values() if len(v)>1]
        def sample(count):
            a=np.tile(x,(count,1))
            for idx in cols:a[:,idx]=rng.permuted(a[:,idx],axis=1)
            ok=((a[:,1:]==a[:,:-1])==(x[1:]==x[:-1])).all(axis=1)
            return a[ok]
        # Sample in blocks to avoid unbounded arrays on long runs.
        batch=[];r=n
        for _ in range(1500):
            good=sample(max(40,min(1024,2*r)))[:r]
            if len(good):batch.append(good);r-=len(good)
            if r==0:break
        if r:raise RuntimeError('low acceptance')
        y.append(np.concatenate(batch))
    return np.concatenate(y,axis=1)
def test(name, settings, lm4, values):
    g=body(tape(name.split('_')[0]))
    if name.endswith('_2173'):
        assert g.pop(27)=='2173'
    raw=[a[2:]+b[:2] if len(a)==len(b)==4 and (a+b).isdigit() else None for a,b in zip(g,g[1:])]
    seq=[list(run) for valid,run in groupby(raw,key=bool) if valid]
    x=np.asarray([int(u[:2]) for a in seq for u in a])
    rng=np.random.default_rng()
    rng.bit_generator.state=settings['state']
    n=1999
    shuffled=restricted(seq,rng,n)
    deal=np.tile(values,(n,1))
    ii=np.unique(x[values[x]>=0])
    deal[:,ii]=rng.permuted(deal[:,ii],axis=1)
    perm=rng.permuted(np.tile(np.arange(30),(n,1)),axis=1)
    offset=0
    starts=[]
    for run in seq:
        starts.extend(range(offset,offset+len(run)-3))
        offset+=len(run)
    w=np.asarray(starts)[:,None]+np.arange(4)
    def score(a,idx):
        v=30**np.arange(3,-1,-1)
        if a.ndim==1:
            z=a[idx]
            return lm4[z[(z>=0).all(axis=1)]@v].mean()
        z=a[:,idx]
        ok=(z>=0).all(axis=2)
        return (lm4[np.maximum(z,0)@v]*ok).sum(axis=1)/ok.sum(axis=1)
    out={'clean':len(x)}
    hidden=set(settings['exclude'])
    cut=np.array([ix for ix in w if ix[0]>=12 and ix[-1]<len(x)-12 and not hidden.intersection(ix)])
    for label,idx in [('full',w),('interior',cut)]:
        observed=score(values[x],idx)
        result={'windows':int((values[x][idx]>=0).all(axis=1).sum()),'ll':round(float(observed),4)}
        for t,z in [('shuffle',values[shuffled]),('redeal',deal[:,x]),
                    ('alphabet',np.where(values[x]<0,-1,perm[:,values[x]]))]:
            result[t]=summary(score(z,idx),observed)
        out[label]=result
    return out

if __name__=='__main__':
    cfg=json.loads(read(D/'windows.json'))
    expected=json.loads(read(D/'transfer.json'))
    lm4=model(Path(sys.argv[1]), cfg)
    values=np.array([cfg['tokens'].index(ch) if ch!='?' else -1 for ch in ''.join(key['rows'])])
    assert set(cfg['runs'])==set(expected)
    for name,settings in cfg['runs'].items():
        result=test(name,settings,lm4,values)
        assert result==expected[name],name
        print(name,result['clean'],result['full']['ll'],result['interior']['ll'])
