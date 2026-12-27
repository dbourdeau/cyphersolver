# Controls: (R) held-out papyrus windows with >=2 non-standard spellings, first 2 letters hidden; (S) shuffles of each line
from dec import *
import re,difflib
from concurrent.futures import ProcessPoolExecutor
W=re.compile(r'^[α-ω]+$')
A='??ιμιονοτεμειεμουησαπαραλαω';B='??ιμονετηεκατηεπαιδιετουσ'
def clean(s): return [re.sub(r'[^α-ω#~]','',w) for w in s.replace('_','').split()]
def windows(rng,k):
    out=[];hs=held[:];rng.shuffle(hs)
    for d in hs:
        o=[w for w in clean(d['o']) if w];r=[w for w in clean(d['r']) if w]
        if len(o)!=len(r) or len(o)<8: continue
        c=[]
        for i in range(len(o)-3):
            s='';t=[]
            for a,b in zip(o[i:],r[i:]):
                if not W.match(a) or not W.match(b): break
                s+=a;t.append((a,b))
                if len(s)>=23: break
            if 23<=len(s)<=29 and sum(a!=b for a,b in t)>=2: c.append((s,t))
        if c: out.append(rng.choice(c))
        if len(out)>=k: break
    return out
def job(x):
    k,s,t=x;l='??'+s[2:] if k=='R' else s
    f=decode(l,K=1)
    if not f: return k,99,None,s,'',''
    h=f[0];sc=h[0]/len(l);rec=None
    if t:
        T={};p=0
        for a,b in t: T[p,p+len(a)]=b;p+=len(a)
        got={(i,j):w for w,i,j,c in h[1]}
        rec=(sum(got.get(kk)==b for kk,b in T.items()),len(T))
    return k,sc,rec,s,' '.join(b for a,b in t) if t else '',show(h,l)
if __name__=='__main__':
    rng=random.Random(90);J=[('L1',A,None),('L2',B,None)]
    J+=[('R',s,t) for s,t in windows(rng,60)]
    for nm,l in(('S1',A),('S2',B)):
        for _ in range(100):
            x=list(l[2:]);rng.shuffle(x);J.append((nm,'??'+''.join(x),None))
    with ProcessPoolExecutor(10) as ex: R=list(ex.map(job,J))
    g=collections.defaultdict(list)
    for r in R: g[r[0]].append(r)
    for k,v in g.items():
        s=sorted(x[1] for x in v);print(k,len(v),'score/letter min %.2f med %.2f max %.2f'%(s[0],s[len(s)//2],s[-1]))
    v=[x for x in g['R'] if x[2]];a=sum(x[2][0] for x in v);b=sum(x[2][1] for x in v)
    print('recovery words',a,'/',b,'windows with all words right',sum(x[2][0]==x[2][1] for x in v),'/',len(v),'>=half',sum(2*x[2][0]>=x[2][1] for x in v))
    for l,nm in(('L1','S1'),('L2','S2')):
        s=g[l][0][1];print(l,'%.2f'%s,'shuffles as good or better',sum(x[1]<=s for x in g[nm]),'/',len(g[nm]),'| real windows worse',sum(x[1]>=s for x in g['R']),'/',len(g['R']))
    for x in g['R'][:14]: print('  %.2f'%x[1],x[2],x[3],'| true:',x[4],'| got:',x[5])
