"""Direct ternary alphabet of 26 letters and space. All systematic choices are charged to the controls."""
from data import *
from itertools import permutations, product
from functools import lru_cache
import string
alphabet=string.ascii_lowercase+'_'
@lru_cache(None)
def tables(lang):
    return np.fromfile(here.parent/'structure'/(lang+'1.ng'),np.float32).reshape([29]*4)
def groups(seq,align,reverse):
    r=[]
    for y in seq:
        v=y[::-1] if reverse else y
        z=v[align:]
        z=z[:len(z)//3*3]
        r.append(z)
    return r
def options():
    return list(product([False,True],[0,1,2],list(permutations(range(3))),[0,1,-1]))
opts=options()
def allscores(m,ids,model):
    # m is a matrix of (observations,257); fit/draw controls in parallel.
    a=tables(model)
    cells=rows(np.split(np.arange(m.shape[1]),np.cumsum(list(map(len,P)))[:-1]),ids)
    scores=[];sets=[]
    for rev,offset in product([False,True],[0,1,2]):
        ix=groups(cells,offset,rev)
        start=np.cumsum([0]+[len(r)//3 for r in ix[:-1]])
        q=m[:,np.concatenate(ix)].reshape(len(m),-1,3)
        for perm in permutations(range(3)):
            ny=np.array(perm,dtype=np.int16)[q]
            h=ny[:,:,0]*9+ny[:,:,1]*3+ny[:,:,2]
            for order in [0,1,-1]:
                # 0 = A..Z blank, 1 = blank A..Z, -1 = Z..A blank
                x=(h-1)%27 if order==1 else (25-h)%27 if order==-1 else h
                sets.append(x[0].copy())
                z=np.where(x==26,28,x+1)
                args=[z]
                for n in range(1,4):
                    last=np.roll(args[0],1,1);last[:,start]=0;args.insert(0,last)
                scores.append(a[tuple(args)].mean(1))
    return np.stack(scores,1),sets
def case(mode,lang,seed,n):
    rng=np.random.default_rng(seed)
    q=np.array(list(map(dot,flat(P))))
    h=np.tile(q,(n+1,1))
    groups=np.repeat(np.arange(9),list(map(len,P)))
    if mode=='fixed':
        groups=groups*13+np.array(list(map(shape,flat(P))))
    for g in np.unique(groups):
        k=np.flatnonzero(groups==g)
        h[1:,k]=q[k][rng.random((n,len(k))).argsort(1)]
    ctrl=(here.parent/'structure'/(lang+'.answer')).read_text().split()
    if mode=='synthetic':
        q=[]
        for r,v in zip(P,ctrl):
            t=[]
            for c in v[:len(r)//3]:
                k=alphabet.index(c);t.extend([k//9,k//3%3,k%3])
            q+=t+[0]*(len(r)%3)
        h[0]=q
    a,seq=allscores(h,train,lang);b,hseq=allscores(h,test,lang)
    idx=a.argmax(1);k=idx[0]
    bt=b[np.arange(n+1),idx];at=a.max(1)
    output=dict(choices=len(opts),option=opts[k],train_score=float(at[0]),test_score=float(bt[0]),
       train_rank=1+int(sum(at[1:]>=at[0])),held_rank=1+int(sum(bt[1:]>=bt[0])),comparisons=n,
       train=''.join(alphabet[j] for j in seq[k]),held=''.join(alphabet[j] for j in hseq[k]))
    if mode=='synthetic':output['control_ok']=bool(k==0)
    return output
if __name__=='__main__':
    out={}
    for lang in ['fr','en','de']:
        out[lang]={mode:case(mode,lang,1050,999 if mode!='synthetic' else 99)for mode in ['fixed','row','synthetic']}
        print(lang,out[lang]['fixed'],out[lang]['synthetic']['control_ok'])
    dump('ternary.json',out)
