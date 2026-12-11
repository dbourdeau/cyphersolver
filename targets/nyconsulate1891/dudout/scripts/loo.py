# Validation tenue à l'écart (leave-one-out) : table bâtie sur les autres paires, appliquée à la paire écartée
import sys;sys.path.insert(0,__file__.rsplit('/',1)[0])
from decode import decode
from align import *
P=[l.split() for l in open(__file__.rsplit('/',1)[0]+'/pairs.txt')]
T=[0,0,0]
for i,(c,p) in enumerate(P):
    rest=[x for j,x in enumerate(P) if j!=i]
    out=decode(c,rest); B=bigrams(lines(p))
    tot=sum('?' not in b for b in B); cov=ok=0
    for o,b in zip(out,B):
        if '?' in b or o=='??': continue
        cov+=1; ok+= b in o.split('/')
    T[0]+=tot;T[1]+=cov;T[2]+=ok
    print(f'{c}: bigrammes sûrs {tot}, couverts {cov} ({cov/tot:.0%}), justes {ok} ({ok/cov:.1%})')
print('TOTAL',T, f'justesse {T[2]/T[1]:.1%}, couverture {T[1]/T[0]:.0%}')
