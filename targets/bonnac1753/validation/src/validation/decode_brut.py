#!/usr/bin/env python3
# usage: decode_brut.py TABLE.tsv CHIFFRE.txt -> décodage brut (valeurs « sûr » ; « nul » = ø ; sans valeur = [n]) + couverture
import sys,re
T={};N=set()
for l in open(sys.argv[1],encoding='utf-8'):
    p=l.rstrip('\n').split('\t')
    if len(p)>2 and p[0].isdigit():
        if p[2]=='sûr': T[p[0]]=p[1]
        elif p[2]=='nul': N.add(p[0])
tot=ok=0;out=[]
for l in open(sys.argv[2],encoding='utf-8'):
    if not l.strip() or l.startswith('#') or l.startswith('=='): continue
    r=[]
    for t in re.sub(r'«[^»]*»','',l).split():
        if t.startswith('~'): continue
        t=t.strip('^_'); tot+=1
        if t in T: r.append(T[t]); ok+=1
        elif t in N: r.append('ø')
        else: r.append('['+t+']')
    out.append(' · '.join(r))
print('\n'.join(out)); print(f"# groupes={tot} valeur_sure={ok} couverture={ok/tot:.4f}")
