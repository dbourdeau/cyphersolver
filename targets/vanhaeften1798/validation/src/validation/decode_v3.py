#!/usr/bin/env python3
# PREREG-VH-5 : décodage unique par la table v3 (valeurs « sûr » seules ; nul omis ; inconnu -> ·)
import sys, re, glob, os
T={}; N=set()
for l in open('table-v3/TABLE-VH-v3.tsv',encoding='utf-8'):
    p=l.rstrip('\n').split('\t')
    if p[0]=='code' or len(p)<3: continue
    c=p[0].strip(); s=p[2].strip()
    if s=='sûr' and p[1].strip(): T[c]=p[1].strip()
    if s=='nul': N.add(c)
os.makedirs('decodage-sans-clair',exist_ok=True)
for f in sorted(glob.glob('chiffre-sans-clair/LOT-*/CHIFFRE-*.txt')):
    out=[];tot=0;ok=0
    for l in open(f,encoding='utf-8'):
        m=re.match(r'(L\d+)\s+(.*)',l)
        if not m: continue
        s=[]
        for t in m[2].split('#')[0].split():
            if not re.match(r'\d',t): continue
            t=t.rstrip('?'); tot+=1
            if t in T: s.append(T[t]); ok+=1
            elif t in N: ok+=0; tot-=1
            else: s.append('·')
        out.append(m[1]+' '+' '.join(s))
    name=os.path.basename(f).replace('CHIFFRE-','DECODE-')
    lot=f.split('/')[1]
    open(f'decodage-sans-clair/{lot}-{name}','w',encoding='utf-8').write(f"# {f} — couverture sûre {ok}/{tot} = {ok/max(tot,1):.3f}\n"+'\n'.join(out)+'\n')
    print(f"{f}\t{ok}/{tot}\t{ok/max(tot,1):.3f}")
