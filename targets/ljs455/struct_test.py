import numpy as np
from collections import Counter
segs=[]
for l in open('transcription.txt'):
    for p in ' '.join(l.split()[1:]).split('|'): segs.append(p.split())
J=[]; 
def stats(segs):
    bg=Counter();tg=Counter();u=Counter()
    for s in segs:
        u.update(s); bg.update(zip(s,s[1:])); tg.update(zip(s,s[1:],s[2:]))
    n=sum(bg.values()); mi=sum(c/n*np.log2(c*sum(u.values())/(u[a]*u[b])) for (a,b),c in bg.items())
    return mi, sum(c-1 for c in bg.values()), sum(c-1 for c in tg.values())
rng=np.random.default_rng(1)
def test(segs,name):
    r=stats(segs); fl=[x for s in segs for x in s]; ln=[len(s) for s in segs]; S=[]
    for _ in range(3000):
        p=list(rng.permutation(fl)); q=[];i=0
        for l in ln: q.append(p[i:i+l]); i+=l
        S.append(stats(q))
    S=np.array(S); print(name,'n',len(fl),'classes',len(set(fl)),'MI %.3f repeats2 %d repeats3 %d'%r,'p',[(round(float((S[:,j]>=r[j]).mean()),4)) for j in range(3)],'shuffled mean',S.mean(0).round(2))
test(segs,'all signs'); test([[x for x in s if x!='A'] for s in segs],'without upright')
b=Counter((a,c) for s in segs for a,c in zip(s,s[1:])); print(b.most_common(25))
u=Counter(x for s in segs for x in s); print(u.most_common())
print('before upright:',Counter(a for (a,c),n in b.items() for _ in range(n) if c=='A').most_common(12))
