"""Conventional geometric alphabets. Fit 13 non-letters (or 12 and a gap in
the square grid). Retain text in original order. Scores use shared language
models. A dot marks a non-letter, not the value of a punctuation mark."""
from layout import *
from string import ascii_lowercase as abc
from itertools import permutations
import numpy as np,sys
sys.path.insert(0,str(Path('../../../..').resolve()))
from lang import lm
def grids():
    for q in [[1,2,3,4,5,6,7,8,9],[1,4,7,2,5,8,3,6,9]]:
        for row,col in product([1,-1],repeat=2):
            yield sum([q[i*3:i*3+3][::col] for i in [0,1,2][::row]],[])
def keylist():
    for g in grids():
        for d in permutations(range(3)):
            # All chevrons non-letters, one further slot omitted.
            for order in [[i+j*10 for i in g for j in d],[i+j*10 for j in d for i in g]]:
                for blank in [0,26,8,17,13]:
                    yield order[:blank]+order[blank+1:]
            for x in permutations([31,32,33,34]):
                # Two levels of dots with 13 signs each.
                for u,v in [(g,list(x)),(list(x),g)]:
                    a=[s+d[0]*10 for s in u];b=[s+d[1]*10 for s in u]
                    c=[s+d[0]*10 for s in v];e=[s+d[1]*10 for s in v]
                    yield a+b+c+e
                    yield a+c+b+e
                    yield sum(([p,q]for p,q in zip(a,b)),[])+sum(([p,q]for p,q in zip(c,e)),[])
                    yield a+c+e[::-1]+b[::-1]
                    yield a+c+b[::-1]+e[::-1]
                    yield a+b[::-1]+c+e[::-1]
def language(n):
    v=[lm.load(n+'-modern',order=k,spaces=False).lp for k in [1,2,3,4]]
    w=np.log(np.exp(v[-1])*.82+np.tile(np.exp(v[-2]),26)*.15+np.tile(np.exp(v[-3]),26**2)*.03)
    return [np.r_[np.log(np.exp(v[0])*26),0],.25*(v[1]-np.tile(v[0],26)),.30*(v[2]-np.tile(v[0],26**2)),.45*(w-np.tile(v[0],26**3))]
def score(tables,Y):
    v=tables[0][Y].sum(1)
    G=np.zeros((len(Y),Y.shape[1]-1),dtype=np.int32)
    for k in range(1,4):
        G=(G+Y[:,:-k])*26 if k==1 else (G[:,:-1]+Y[:,k-1:-1])*26
        idx=G+Y[:,k:]
        mask=np.logical_and.reduce([Y[:,i:Y.shape[1]-k+i]<26 for i in range(k+1)])
        v+=(tables[k][idx%26**(k+1)]*mask).sum(1)
    return v
def trial(n,C,keys,custom):
    data=language(n)
    out={}
    for name,p in C.items():
        x=np.array(sum([t+[0] for t in p],[]))
        res=[]
        for i in range(0,len(keys),1000):
            y=keys[i:i+1000,x]
            res.append(score(data,y))
        r=np.concatenate(res);best=int(np.argmax(r));yy=keys[best,x]
        out[name]=dict(best=best,count=int((yy<26).sum()),score=float(r[best]),text=''.join((abc+'.')[c] if x[j] else ' ' for j,c in enumerate(yy)).strip())
        if name=='control':
            out[name]['correct']=int((yy[yy<26]==custom[yy<26]).sum())
    return out
if __name__=='__main__':
    items=sorted(set(map(tuple,keylist())))
    keys=np.full((len(items),64),26,dtype=np.int32)
    keys[np.arange(len(items))[:,None],np.array(items)]=np.arange(26)
    vals={}
    print(len(items),'keys')
    for i,n in enumerate(['fr','en','de']):
        ans=Path(n+'.answer').read_text().split();r=items[[34,1200,2480][i]]
        assert all(len(s)==len(t) for s,t in zip(ans,p))
        # Controls have masked separators and additional non-letters at fixed positions.
        import random
        rng=random.Random(i+77)
        c=[[r[abc.index(a)]for a in s]for s in ans]
        unused=list(sorted(set(range(1,10))|set(range(11,20))|set(range(21,30))|{31,32,33,34,41,42,43,44,51,52,53,54}))
        other=[a for a in unused if a not in r]
        for j,t in enumerate(c):
            for k in list(range(9,15))+[3,len(t)-4]:t[k]=rng.choice(other)
        ref=np.array(sum([[r.index(a) if a in r else 26 for a in t]+[26] for t in c],[]))
        vals[n]=trial(n,{'control':c,'photo':p,'wff':w,'reverse':[t[::-1]for t in p]},keys,ref)
        print(n,vals[n]['control'],vals[n]['photo'])
    Path('grids.json').write_text(json.dumps({'keys':len(items),'tests':vals},indent=2))
