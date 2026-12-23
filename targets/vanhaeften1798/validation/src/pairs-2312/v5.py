import sys; sys.path.insert(0,'.')
from etend import *
from collections import Counter
T3=load(a+'table-v3/TABLE-VH-v3.tsv');T4=load('TABLE-v4.tsv')
PC['H']=([t+'0277.txt',t+'0278.txt'],['clair-h1/H.txt'])
P=pieces();T5,log,pr=extend(P,T3);save(T5,log,'TABLE-v5.tsv')
print('v5',Counter(x[1] for x in T5.values()),'retrogrades',[g for g in log if log[g]=='retrograde'])
print('v4->v5 sures changees',[(g,T4[g][0],T5[g]) for g in T4 if T4[g][1]=='sure' and T5[g]!=T4[g]])
# compte par page (meme regle que decode_key.py : nuls exclus)
tot=Counter()
for p in '0021 0039 0041 0042 0093 0277 0278 0310 0311 0484 0497'.split():
    G=groups([t+p+'.txt']);r=[]
    for n,T in(('v3',T3),('v4',T4),('v5',T5)):
        N=[g for g in G if T.get(g,('',''))[1]!='null']; k=sum(T.get(g,('',''))[1]=='sure' for g in N); tot[n]+=k;tot[n+'n']+=len(N); r.append(f'{n} {k}/{len(N)}')
    print(p,*r)
print(dict(tot))
import json; json.dump({n:[(nm,r) for nm,r in align(G,C,B,T5)[:1]] and align(G,C,B,T5)[0] for n,(G,C,B) in P.items()},open('ALIGN-v5.json','w'))
