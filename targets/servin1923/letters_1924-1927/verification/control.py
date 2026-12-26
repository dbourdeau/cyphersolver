import sys,random,math
sys.path.insert(0,__file__.rsplit('/',1)[0])
from common import *
from collections import Counter
# usage: control.py key groups corpus cote...
K=key(sys.argv[1]); cop=load(sys.argv[2]); T=norm(open(sys.argv[3],encoding='utf8').read())
C=Counter(T[i:i+3] for i in range(len(T)-2)); N=sum(C.values())
def score(seq,K):
    s=n=0
    for run in decode(seq,K).replace('#','|').split('|'):
        for i in range(len(run)-2): s+=math.log10((C[run[i:i+3]]+.1)/(N+.1*17576)); n+=1
    return s/n if n else -9
G={}
for k in K: G.setdefault(len(K[k]),[]).append(k)
for c in sys.argv[4:]:
    R=random.Random(2514); t=score(cop[c],K); best=-9; ge=0
    for _ in range(200):
        o={}
        for g in G.values():
            v=[K[k] for k in g]; R.shuffle(v); o.update(zip(g,v))
        s=score(cop[c],o); best=max(best,s); ge+=s>=t
    n=len(groups(cop[c])); print(c,'groups',n,f'score {t:.3f} best of 200 {best:.3f}','not measurable' if n<30 else 'pass' if ge==0 else f'FAIL ({ge})')
