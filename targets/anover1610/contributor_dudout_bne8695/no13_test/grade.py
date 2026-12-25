"""python3 grade.py cand.tsv : applies closing rule 2 of the protocol. A place counts when both neighbours are in place and have a grade C value
(in key.tsv, or closed here in an earlier round). C = at least one such place gives exactly the value and none gives another; otherwise 'probable'."""
import sys,collections
from learn import *
k,gr=ckey('key.tsv'); a,b=ckey(sys.argv[1]); base=dict(k); k.update(a)
al={n:align(cipher(f'copies/{c}.txt'),clear(f'copies/{p}.txt'),k) for n,(c,p) in PIECES.items()}
C={g for g in gr if gr[g]=='C' and g not in a}; A=lambda g:alias.get(g,g)
same=lambda s,v: s==v or (s and v and (s==v[1:] or s.replace('m','n')==v.replace('m','n') or s.replace('c','s')==v.replace('c','s')))
while 1:
    P=collections.defaultdict(list)
    for n,L in al.items():
        for i,(l,g,s,ok) in enumerate(L):
            if g=='<>' or A(g) not in a or i in(0,len(L)-1): continue
            x,y=L[i-1],L[i+1]
            nb=x[3] is True and y[3] is True and A(x[1]) in C and A(y[1]) in C
            P[A(g)].append((n,l,''.join(z[2] for z in L[max(0,i-3):i]),s,''.join(z[2] for z in L[i+1:i+4]),nb,ok))
    new={g for g in P if any(p[5] and same(p[3],k[g]) for p in P[g]) and not any(p[5] and not same(p[3],k[g]) for p in P[g])}-C
    if not new: break
    C|=new
for g in a:
    p=P.get(g,[]); cl=[q for q in p if q[5]]; good=[q for q in cl if same(q[3],k[g])]; bad=[q for q in cl if not same(q[3],k[g])]
    best=(good or [q for q in p if q[6] is True] or p or [('','','','','',0,0)])[0]
    print('\t'.join([g,a[g],'C' if g in C else 'probable',str(len(p)),str(sum(q[6] is True for q in p)),str(len(good)),f'{best[0]} {best[1]}: {best[2]}[{best[3]}]{best[4]}',' ; '.join(f'{q[1]} {q[2]}[{q[3]}]{q[4]}' for q in bad), base.get(g,'')]))
