"""The single run (PROTOCOL.md). Refuses to run twice."""
import sys,random,datetime; sys.path.insert(0,__file__.rsplit('/',1)[0])
from klib import *
P=H/'MEASURE.txt'; assert not P.exists(),'already measured'
R=rows(H/'copies/final.txt'); half=len(R)//2; S=R[half:]
if sum(t is not None for _,ts in S for t in ts)<100: S=R
L=Lex(); o=[f'run {datetime.datetime.now():%Y-%m-%d %H:%M:%S}; cipher lines {len(R)}; measured {S[0][0]} to {S[-1][0]}']
for k,mk in KEYS.items():
    T,f=mk(); a,v,n=agreement(S,T,f,L); rng=random.Random(1587); c=[agreement(S,shuffled(T,rng),f,L)[0] for _ in range(200)]; m=max(c)
    o.append(f"{k:12s} signs {n} valued {int(1000*v)/10} % agreement {int(1000*a)/1000:.3f} best of 200 shuffled {m:.3f} margin {a-m:+.3f} => {'PASS' if v>=.7 and a>=.85 and a-m>=.3 else 'NOT PASSED'}"+('' if v>=.7 else ' (key does not apply: under 70 % of values)'))
P.write_text('\n'.join(o)+'\n'); print('\n'.join(o))
