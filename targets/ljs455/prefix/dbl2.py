from units import *; from dbl import seqs,lag,shuffle
import random,numpy as np
random.seed(5)
raw=[]
for t in T:
    cur=[]
    for x in t[1:]:
        if x=='|': raw.append(cur);cur=[]
        else: cur.append(x)
    raw.append(cur)
print([ (h,[p for p,q in zip(u,u[1:]) if p==q]) for h,u in U])
# single signs, A excluded from the count
def dn(S): return sum(a==b!='A' for s in S for a,b in zip(s,s[1:]))
v=dn(raw); sh=[dn(shuffle(raw)) for _ in range(4000)]; print('raw nonA doubles',v,'exp %.2f'%np.mean(sh),'p',np.mean([x>=v for x in sh]))
# homophonic controls: doubles in Arabic windows with same line lengths, plaintext doubles are an upper bound for any letter cipher
txt={n:open(f'corpus/{n}.let',encoding='utf8').read() for n in ['jaldaki','jawbari','mansuri','biruni']}
for nm,S in (('unit',seqs('unit')),('base',seqs('base')),('raw',raw)):
    L=[len(s) for s in S]; obs=lag(S,1)[0]; r=[]
    for _ in range(20000):
        t=random.choice(list(txt.values())); i=random.randrange(len(t)-sum(L)-1); d=0
        for l in L: d+=sum(a==b for a,b in zip(t[i:i+l],t[i+1:i+l])); i+=l
        r.append(d)
    print(nm,'observed doubles',obs,'plaintext doubles in 20000 Arabic passages: mean %.1f max %d'%(np.mean(r),max(r)))
# parity: MI between neighbours at even vs odd positions
def mi(S,par):
    p=Counter((s[i],s[i+1]) for s in S for i in range(par,len(s)-1,2)); n=sum(p.values());a=Counter();b=Counter()
    for (x,y),k in p.items(): a[x]+=k;b[y]+=k
    return sum(k/n*np.log2(k*n/a[x]/b[y]) for (x,y),k in p.items())
for nm,S in (('unit',seqs('unit')),('base',seqs('base')),('raw',raw)):
    e,o=mi(S,0),mi(S,1); sh=[(mi(q,0),mi(q,1)) for q in (shuffle(S) for _ in range(1000))]
    print(nm,'MI even %.3f odd %.3f'%(e,o),'shuffled %.3f sd %.3f'%(np.mean([x[0] for x in sh]),np.std([x[0] for x in sh])),'|e-o| p',np.mean([abs(x-y)>=abs(e-o) for x,y in sh]))
