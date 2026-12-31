"""After the run. Descriptive only: decides nothing (PROTOCOL.md)."""
import sys,random; sys.path.insert(0,__file__.rsplit('/',1)[0])
from klib import *
from portion import rest
assert (H/'MEASURE.txt').exists(); L=Lex(); N=rows(H/'copies/final.txt'); Z=rows(H/'old/old_ab.txt'); o=['# DESCRIPTIVE, after the run: decides nothing']
for nm,S in (('1419,7, lines after the held-out portion (same text as lines already measured in 1419,5)',rest(N)),('1419,5, lines a01-b01, OLD frozen copy made with the OLD sheet',Z[:18])):
    o.append('## '+nm)
    for k in ('cg12','cp30'):
        T,f=KEYS[k](); a,v,n=agreement(S,T,f,L); rng=random.Random(1587); m=max(agreement(S,shuffled(T,rng),f,L)[0] for _ in range(200))
        o.append(f"{k:6s} signs {n} valued {int(1000*v)/10} % agreement {int(1000*a)/1000:.3f} best of 200 shuffled {m:.3f} margin {a-m:+.3f}")
(H/'DESCRIPTIVE.txt').open('x').write('\n'.join(o)+'\n'); print('\n'.join(o))
ts=[t.replace('?','') for _,r in N for t in r if t]; c=Counter(ts)
q=['# Count of the signs, 1419,7 images 1-4, merged copy; no key used',f'signs {len(ts)}; different signs {len(c)}; seen once {sum(v==1 for v in c.values())}; letter-group signs {sum(iscode(t) for t in ts)}','  '.join(f'{k} {v}' for k,v in sorted(c.items(),key=lambda z:(-z[1],z[0])))]
(H/'COUNT.txt').open('x').write('\n'.join(q)+'\n'); print(q[1])
