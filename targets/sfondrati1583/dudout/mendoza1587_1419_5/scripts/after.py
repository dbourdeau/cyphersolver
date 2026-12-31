"""After the run. Descriptive only (AMENDMENT-1 item 3; PROTOCOL 'After the run'): same statistics on images 3-4, and the count of the signs. Decides nothing."""
import sys,random; sys.path.insert(0,__file__.rsplit('/',1)[0])
from klib import *
L=Lex(); S=rows(H/'copies/final_cd.txt'); o=['# Images 3-4 (blocks c, d), same statistics, DESCRIPTIVE: decides nothing']
for k,mk in KEYS.items():
    T,f=mk(); a,v,n=agreement(S,T,f,L); rng=random.Random(1587); m=max(agreement(S,shuffled(T,rng),f,L)[0] for _ in range(200))
    o.append(f"{k:12s} signs {n} valued {int(1000*v)/10} % agreement {a:.3f} best of 200 shuffled {m:.3f} margin {a-m:+.3f}")
(H/'DESCRIPTIVE-CD.txt').open('x').write('\n'.join(o)+'\n'); print('\n'.join(o))
R=rows(H/'copies/final.txt')+S; ts=[t.replace('?','') for _,r in R for t in r if t]
c=Counter(ts); b=Counter(); rm=Counter(); ab=Counter()
for t in ts:
    x,r,a=split(t)
    if len(x)>1 and x[-1]=='e' and x[:-1].isdigit(): x,r=x[:-1],'e'+r
    b[x]+=1; rm[r or '(none)']+=1
    for q in a or ['(none)']: ab[q]+=1
o=['# Count of the signs, whole letter (blocks a-d), merged copy; no key used',f'signs {len(ts)}; different signs {len(c)}; seen once {sum(v==1 for v in c.values())}; different bases {len(b)}; letter-group signs {sum(iscode(t) for t in ts)}']
for n_,d in (('signs',c),('bases',b),('right marks',rm),('marks above or below',ab)): o.append(f'## {n_}\n'+'  '.join(f'{k} {v}' for k,v in sorted(d.items(),key=lambda z:(-z[1],z[0]))))
(H/'COUNT.txt').open('x').write('\n'.join(o)+'\n'); print('\n'.join(o))
