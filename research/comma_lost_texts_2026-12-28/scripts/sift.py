# Sort hits by surroundings: cluster the ~120 letters before and after each match. Lone surroundings = unusual.
import json,collections,sys
from rapidfuzz import fuzz
from m import norm,frs
L={f[0]:norm(f[3]) for f in frs}
D='C:/Users/dbour/comma-corpus/data/parts_000%d.jsonl'
def load():
    b=collections.defaultdict(dict)
    for l in open('hits.jsonl',encoding='utf8'):
        x=json.loads(l)
        if x['id'][:2] in('C_','N_'):continue
        k=(x['file'],x['off'],x['part'],x['pos']//300)
        if k not in b[x['id']] or x['score']>b[x['id']][k]['score']:b[x['id']][k]=x
    return b
def sides(x):
    n=min(120,x['pos']);t=x['ctx'];e=n+len(L[x['id']])
    return t[max(0,n-100):n+5],t[e-5:e+105]
def sim(a,b):
    r=[fuzz.ratio(p,q) if min(len(p),len(q))>40 else 0 for p,q in zip(a,b)]
    r+= [fuzz.partial_ratio(p[20:80],q) if min(len(p),len(q))>70 else 0 for p,q in zip(a,b)]
    return max(r)
def clusters(v,thr=62):
    S=[sides(x) for x in v];par=list(range(len(v)))
    def f(i):
        while par[i]!=i:i=par[i]
        return i
    for i in range(len(v)):
        for j in range(i):
            if f(i)!=f(j) and sim(S[i],S[j])>=thr:par[f(i)]=f(j)
    g=collections.defaultdict(list)
    for i in range(len(v)):g[f(i)].append(v[i])
    return sorted(g.values(),key=len,reverse=True)
def raw(x,pad=350):
    with open(D%x['file'],'rb') as f:f.seek(x['off']);d=json.loads(f.readline())
    t=str(d[x['part']]);n=0;p=0;out=len(t)
    ls=t.split('\n');a=None;q=0
    for l in ls:
        n+=len(norm(l));
        if a is None and n>=x['pos']:a=q
        q+=len(l)+1
    a=a or 0
    return d,t[max(0,a-pad):a+int(len(L[x['id']])*1.5)+pad]
if __name__=='__main__':
    for k,v in sorted(load().items()):
        c=clusters(v);print('\n##',k,v and next(iter(v.values()))['work'] if isinstance(v,dict) else '') if 0 else None
