import sys,random,io,contextlib; sys.path.insert(0,__file__.rsplit('/',1)[0])
with contextlib.redirect_stdout(io.StringIO()): import calib
from klib import *
for nm,R,skip in calib.A:
    L=Lex(skip); T,f=KEYS[nm]()
    for size in (6,10,99):
        o=[]
        for s0 in range(0,max(1,len(R)-size+1),3):
            S=R[s0:s0+size]; a,v,n=agreement(S,T,f,L); rng=random.Random(3); c=max(agreement(S,shuffled(T,rng),f,L)[0] for _ in range(200)); o.append((a,c,n))
        print(nm,size,'lines:',' '.join(f'{a:.2f}/{c:.2f}({n})' for a,c,n in o),' passed',sum(a>=.85 and a-c>=.3 for a,c,n in o),'of',len(o))
