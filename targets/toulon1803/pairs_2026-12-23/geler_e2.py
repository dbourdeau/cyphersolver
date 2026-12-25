exec(open('align2.py').read())
import json
docs=['n21','n27','n35','avr04','sep04','n39']
K,N=iterer2(docs,KEY); cnt=Counter() if 0 else {}
for p in docs:
    g,s,e=body(p); b=[x.replace('?','').replace('>','') for x in rd(f'transcriptions/B_{p}.txt')]
    A={}
    for c,o in g: A[base(c)]=A.get(base(c),0)+1
    B={}
    for c in b[s:s+len(g)]: B[base(c)]=B.get(base(c),0)+1
    for c in set(A)|set(B): cnt[c]=cnt.get(c,0)+max(A.get(c,0),B.get(c,0))
S={};P={}
for c,v in N.items():
    (P if (v[1]=='b' and cnt[c]>1) or c=='461=' else S)[c]=[v[0],v[1],[f'{x[2]}@{x[3]}' for x in v[2]]]
json.dump(S,open('valeurs_sures_e2.json','w'),ensure_ascii=False,indent=0);json.dump(P,open('valeurs_probables_e2.json','w'),ensure_ascii=False,indent=0)
print(len(S),'sures',len(P),'probables')
