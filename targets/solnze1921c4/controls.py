"""C4 diagnostic replay. Run from repository root with the DVP text directory."""
from collections import Counter
from itertools import groupby
from pathlib import Path
import gzip, json, re, sys
import numpy as np
from replay import D, key, tape, body, read
from scores import model

abc=key['alphabet']
cfg=json.loads(read(D/'windows.json'))
encode=np.array([cfg['tokens'].index(ch) for ch in abc])
V=np.array([27000,900,30,1])
def units(names,locked=True):
    x=[]; w=[]
    for name in names:
        g=body(tape(name))
        if locked and name=='V01':
            assert g[31]=='2701'
            g[31]='27?1'
        if locked and name=='041-0778':
            for n,a,b in [(17,'2987','2967'),(51,'8879','?879'),(83,'1952','19?2'),(174,'5888','5688')]:
                assert g[n-1]==a
                g[n-1]=b
        seq=[a[2:] if len(a)==len(b)==4 and (a+b).isdigit() else '' for a,b in zip(g,g[1:])]
        for valid,run in groupby(seq,key=bool):
            if valid:
                cells=list(map(int,run))
                w.extend(range(len(x),len(x)+len(cells)-3))
                x.extend(cells)
    return np.array(x),np.array(w)[:,None]+np.arange(4)

def free_rows(x,w,p):
    # Fit one row at a time, testing every allowed start. The keyword
    # is only used to assess the result after fitting.
    rng=np.random.default_rng(19210406)
    a=x//10; b=(x-1)%10
    k=rng.integers(29,size=(40,10))
    def codes():return encode[(k[:,a]+b)%29]
    for _ in range(6):
        for r in rng.permutation(10):
            ix=w[(a[w]==r).any(axis=1)]
            if not len(ix):continue
            base=np.where(a[ix]==r,0,codes()[:,ix])@V
            change=np.where(a[ix]==r,encode[(np.arange(29)[:,None,None]+b[ix])%29],0)@V
            k[:,r]=p[base[:,None,:]+change].sum(2).argmax(1)
    best=k[p[codes()[:,w]@V].sum(1).argmax()]
    return ''.join(abc[best[r]] if r in a else '?' for r in [1,2,3,4,5,6,7,8,9,0])

def run(directory):
    p=model(directory,cfg)
    corpus=gzip.decompress(Path('targets/stomoniakov1921/ru_wiki_corpus.txt.gz').read_bytes()).decode('utf-8')
    norm=corpus.lower().replace('ё','е').replace('й','и').replace('ъ','ь')
    dvp=' '.join(read(directory/(vol+'.txt')) for vol in ('II','III','V'))
    pool=dvp.lower().replace('ё','е').replace('й','и').replace('ъ','ь')
    words=Counter(w for w in re.findall('[а-я]+',pool) if len(w)==10 and not set(w)-set(abc))
    base='варфоломеи'
    panel=[base]+[w for w in sorted(words,key=lambda w:(-words[w],w)) if w not in (base+base)][:2000]
    assert len(panel)==2001
    starts=np.array([[abc.index(c) for c in w[r:]+w[:r]] for w in panel for r in range(10)])
    target=(base+base).index(key['keyword'])
    x,w=units(key['training'])
    counts=np.bincount(x,minlength=100)
    assert (len(x),sum(counts==0),sum(counts>=2))==(137,41,35)
    freq=np.array([norm.count(c) for c in abc],dtype=float)
    rng=np.random.default_rng(19210402)
    fixed=encode[(starts[target,(np.arange(100)//10-1)%10]+(np.arange(100)-1)%10)%29]
    assert ''.join(cfg['tokens'][v] for v in fixed)==''.join(key['rows'])
    out={}
    for label,items,locked in [('training',key['training'],True),('S05',['S05'],True),
        ('041-0778 locked',['041-0778'],True),('041-0778 edition',['041-0778'],False),
        ('041-0787',['041-0787'],True)]:
        x,w=units(items,locked)
        a=(x//10-1)%10; b=(x-1)%10
        scores=[]
        for chunk in np.array_split(starts,40):
            scores.extend(p[encode[(chunk[:,a]+b)%29][:,w]@V].mean(1))
        best=scores[target]
        row=dict(units=len(x),ll=round(float(best),4),tables=len(scores),
                 rank=1+int((np.array(scores)>best+1e-10).sum()),
                 tied=int((abs(np.array(scores)-best)<1e-10).sum()),free_rows=free_rows(x,w,p))
        if items[0].startswith('041'):
            selected=w[(counts[x[w]]==0).any(1)]
            obs=p[fixed[x[selected]]@V].mean()
            row.update(unseen_units=int((counts[x]==0).sum()),windows=len(selected))
            for name,pr in [('uniform',None),('wiki_weighted',freq/freq.sum())]:
                draw=np.tile(fixed,(1999,1))
                draw[:,counts==0]=rng.choice(encode,size=(1999,41),p=pr)
                row[name]=int((p[draw[:,x[selected]]@V].mean(1)>=obs-1e-10).sum())
        out[label]=row
    return out
if __name__=='__main__':
    results=run(Path(sys.argv[1]))
    if (D/'controls.json').is_file():assert results==json.loads(read(D/'controls.json'))
    print(json.dumps(results,ensure_ascii=False,indent=2))
