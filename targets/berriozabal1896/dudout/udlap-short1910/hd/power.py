"""Power only: counts and shuffled witnesses. The agreement of the real tables is NOT computed or printed here."""
import random,sys,collections
sys.path.insert(0,sys.argv[1]); from lib import *
T,bad=load('cles'); print('conflicts between 1896 and 1910 values:',bad)
for f in F:
    C=sheet(f'gel/{f}.txt'); P=clear(f'clair/{f}.txt'); n=collections.Counter(C)
    print(f'\n{f}: groups {len(C)}, clear letters {len(P)}, distinct numbers {len(n)}, repeated numbers {sum(v>1 for v in n.values())}')
    for name in ('berriozabal1896','1896+1910')+tuple(x for x in T if x not in('berriozabal1896','1896+1910')):
        t=T[name]; r=random.Random(19101231); ev=[i for i,c in enumerate(C) if c in t]; w=[]
        for _ in range(200):
            v=list(t.values()); r.shuffle(v); k=dict(zip(t,v)); w.append(sum(k[C[i]]==P[i] for i in ev)/len(ev) if ev else 0)
        print(f'  {name:16s} numbers {len(t):3d} evaluable {len(ev):2d} best witness {max(w):.3f} mean {sum(w)/200:.3f} criterion reachable {bool(ev) and max(w)<=.70}')
