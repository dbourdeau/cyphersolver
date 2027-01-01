"""usage: mesure2.py table.tsv sheet1 clear1 [sheet2 clear2 ...]   one measurement on the union of the sheets; each sheet alone is secondary.
A shuffled table is the same on every sheet."""
import os,random,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
t=table(sys.argv[1]); P=[(sheet(a),notice(b),os.path.basename(a)) for a,b in zip(sys.argv[2::2],sys.argv[3::2])]
r=random.Random(37292284); ks=sorted(t); vs=[t[k] for k in ks]; T=[t]
for _ in range(200): x=vs[:]; r.shuffle(x); T.append(dict(zip(ks,x)))
R=[[score(align(s,n,w),w) for s,n,_ in P] for w in T]
for name,ix in [('DECISIVE, union',range(len(P)))]+[('secondary, '+p[2],[i]) for i,p in enumerate(P)]:
    q=[tuple(sum(x[i][c] for i in ix) for c in range(3)) for x in R]
    o,v,k=q[0]; S=o/v; w=[x[0]/x[1] for x in q[1:]]; b=max(w)
    print(f'{name}: S={S:.4f} ({o}/{v}); all groups {k}, strict {o/k:.4f}, best shuffled strict {max(x[0]/x[2] for x in q[1:]):.4f}; best shuffled S {b:.4f}, mean {sum(w)/200:.4f}'+(f'; criterion met: {v>=30 and S>=.85 and S-b>=.30}' if name[0]=='D' else ''))
