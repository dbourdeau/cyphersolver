import re,numpy as np
from prep import norm
s=open('lat/a.txt',encoding='latin1').read()+open('lat/b.txt',encoding='latin1').read()
s=re.sub('<[^>]+>',' ',s).lower().replace('v','u').replace('j','i')
L=[c for c in s if 'a'<=c<='z'];r=np.random.default_rng(2);al=sorted(set(L));ix={c:i for i,c in enumerate(al)}
G=np.array([ix[c] for c in L]);print(len(G))
t=norm(''.join(l.split(' ',1)[1] for l in open('wessely.txt',encoding='utf8') if l.strip()));n=len(t)
c=np.array([t.count(q) for q in set(t)])
W=np.array([np.bincount(G[i:i+n],minlength=len(al)) for i in r.integers(len(G)-n,size=20000)])
ic=lambda M:24*(M*(M-1)).sum(-1)/n/(n-1)
top=lambda M:np.sort(M,-1)[...,-7:].sum(-1)/n
print('IC tablet',ic(c),'Latin 50/99',np.percentile(ic(W),[50,99]),'as high',(ic(W)>=ic(c)).mean())
print('top7',top(c),'Latin 50/99',np.percentile(top(W),[50,99]),'as high',(top(W)>=top(c)).mean())
