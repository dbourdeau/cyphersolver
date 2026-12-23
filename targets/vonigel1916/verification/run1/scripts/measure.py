import sys,random; sys.path.insert(0,sys.argv[1])
from data import *; from codelib import *
random.seed(192)
CLEAR=[p for p in PAIRS]; NOCLEAR=['192b','215b']
grp=lambda p:[g.strip('?') for g in CT[p].split() if g.strip('?').isdigit() and len(g.strip('?'))>2 and SYS[p](g) and g!='4300']
key=lambda ps:{SYS[p](g):v for p in ps for g,v,_ in PAIRS[p]}
W=1000
def shift(k,o): return ('w',(k[1]-1+o)%10999+1) if k[0]=='w' else k
# C1 positive control: each piece with clear held out; key from the others
print('C1 control: leave one piece out')
T=C=G=0; rows=[]
for p in CLEAR:
    K=key([q for q in CLEAR if q!=p]); own={SYS[p](g):v for g,v,_ in PAIRS[p]}
    seq=[SYS[p](g) for g in grp(p) if SYS[p](g) in own]; cov=[k for k in seq if k in K]; ok=sum(K[k]==own[k] for k in cov)
    T+=len(seq);C+=len(cov);G+=ok; rows.append((seq,own,K)); print(f'  {p}: groups with clear {len(seq)}, covered {len(cov)}, agree {ok}')
def wit():
    g=0
    for seq,own,K in rows:
        vals=[own[k] for k in seq]; random.shuffle(vals)
        g+=sum(k in K and K[k]==v for k,v in zip(seq,vals))
    return g/C
ws=[wit() for _ in range(W)]
print(f'  all: covered {C}/{T}={C/T:.3f}; agree {G}/{C}={G/C:.3f}; {W} witnesses (clear words shuffled) best {max(ws):.3f} mean {sum(ws)/W:.3f}')
# M1 page rule on the passages without clear
gs=[g for p in NOCLEAR for g in grp(p)]
r=sum(A(g)[0]!='bad' for g in gs)/len(gs)
wr=[sum((A(g[:-2][::1] and (lambda t:t)(g)) if 0 else A(g[:-2]+h[-2:]))[0]!='bad' for g,h in zip(gs,random.sample(gs,len(gs))))/len(gs) for _ in range(W)]
print(f'M1 page rule, no-clear groups: {r:.3f} of {len(gs)}; witnesses (page figures shuffled) best {max(wr):.3f} mean {sum(wr)/W:.3f}')
# M2 coverage of the passages without clear by the key from period clears only
K=key(CLEAR); ks=[SYS[p](g) for p in NOCLEAR for g in grp(p)]
m=sum(k in K for k in ks)/len(ks); wc=[sum(shift(k,o) in K for k in ks)/len(ks) for o in random.sample(range(1,10998),W)]
print(f'M2 coverage: {sum(k in K for k in ks)}/{len(ks)}={m:.3f}; witnesses (serials shifted) best {max(wc):.3f} mean {sum(wc)/W:.3f}')
for p in NOCLEAR:
    k=[SYS[p](g) for g in grp(p)]; print('  ',p,sum(x in K for x in k),'/',len(k))
