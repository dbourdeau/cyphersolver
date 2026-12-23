import collections
from struct3 import obs
from rule import *
S=dict(SET); S[3]=(2,0)   # from "eurf" in the training part
link={}
for k,x,l in obs:
    if x>48 and k in SET and (k,x)!=(20,70):
        inv={v:a for a,v in run0(*SET[k]).items()}; link.setdefault(x,inv[l]); assert link[x]==inv[l]
basis={x:'training' for x in link}
link[69]=33; basis[69]='by elimination in 49-72'
link[80]=44; link[81]=27; basis[80]=basis[81]='by elimination in 73-96 and same remainder mod 6'
assert sorted(link[x] for x in range(49,73))==list(range(25,49)) and sorted(link[x] for x in range(73,97))==list(range(25,49))
print('indicator\tnumber\tletter\tbasis')
for k in sorted(S):
    t=run0(*S[k])
    for x in range(25,97): print(f"{k}\t{x}\t{t[x] if x<49 else t[link[x]]}\t{'rule' if x<49 else basis[x]}")
