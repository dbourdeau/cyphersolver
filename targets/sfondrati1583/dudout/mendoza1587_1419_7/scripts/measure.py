"""The single run (PROTOCOL.md). Refuses to run twice."""
import sys,random,datetime; sys.path.insert(0,__file__.rsplit('/',1)[0])
from klib import *
from portion import held
P=H/'MEASURE.txt'; assert not P.exists(),'already measured'
S=held(rows(H/'copies/final.txt')); L=Lex(); o=[f'run {datetime.datetime.now():%Y-%m-%d %H:%M:%S}; duplicate 1419,7, lines a01 to a16 (part)']
for k in ('cg12','cp30'):
    T,f=KEYS[k](); a,v,n=agreement(S,T,f,L); rng=random.Random(1587); m=max(agreement(S,shuffled(T,rng),f,L)[0] for _ in range(200))
    ok=v>=.7 and a>=.85 and a-m>=.3
    o.append(f"{k:6s} signs {n} valued {int(1000*v)/10} % agreement {int(1000*a)/1000:.3f} best of 200 shuffled {m:.3f} margin {a-m:+.3f} => {'PASS' if ok else 'NOT PASSED'}"+('' if v>=.7 else ' (key does not apply: under 70 % of values)'))
P.write_text('\n'.join(o)+'\n'); print('\n'.join(o))
