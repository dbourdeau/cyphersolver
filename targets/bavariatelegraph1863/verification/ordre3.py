import json,random,statistics as st
from collections import defaultdict
from mesure import tab,n
e=json.load(open('extension-apres-v602.json'));X={}
for s in('communes_v546_et_reponse','v546_seul','reponse_seule'):X.update(e[s])
assert not set(X)&set(tab);print('extension',len(X))
def tau(P):
    s=t=0
    for i,(a,b) in enumerate(P):
        for c,d in P[:i]:
            x=(a>c)-(a<c);y=(b>d)-(b<d)
            if x and y:s+=x*y;t+=1
    return s/t if t else 0
L=lambda k:int(k[3]) or 10
def test(D,f,N,seed,l):
    ks=sorted(D);x=[f(k) for k in ks];v=[n(D[k]) for k in ks];o=tau(list(zip(x,v)));r=random.Random(seed);c=0
    for _ in range(N):q=v[:];r.shuffle(q);c+=tau(list(zip(x,q)))>=o-1e-12
    print(l,'tau %.3f p=%.5f (%d tirages)'%(o,(c+1)/(N+1),N))
test(X,L,20000,40405,'HORS TABLE dernier chiffre')
test(tab,L,2000,40406,'exploratoire table dernier chiffre')
A={**tab};g=defaultdict(list)
for k,v in A.items():g[L(k)].append((int(k[:3]),n(v)))
s=[(len(p),tau(p)) for p in g.values()];print('exploratoire: ordre des 3 premiers chiffres a dernier chiffre egal, tau moyen pondere %.3f'%(sum(a*b for a,b in s)/sum(a for a,b in s)))
for d in sorted(g):
    v=sorted(b for a,b in g[d]);print(d%10,len(v),'mediane',v[len(v)//2],'| initiales',''.join(x[0] for x in v))
