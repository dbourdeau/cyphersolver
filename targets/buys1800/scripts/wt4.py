import pickle,re
from collections import Counter
from tab import final_table
from al import PRED
P=pickle.load(open('run_NONE_prior.pkl','rb')); S=pickle.load(open('run_NONE_scratch.pkl','rb'))
F,n,att,ctx,m,nd=final_table(P,[S])
v2={}
for l in open('TABLE-v2.tsv',encoding='utf-8'):
    p=l.rstrip('\n').split('\t')
    if p[0]!='code' and len(p)>2: v2[p[0]]=(p[1],p[2])
def key(c):
    mm=re.match(r'(\d+)(.*)',c); mk=mm.group(2); return ("_'°-+".index(mk) if mk in "'°-+" and mk else 0,int(mm.group(1)),mk)
U='A B J29 U248 U500 U510a U518 U523 N17 U086 U096 U300 U308 U363 U427'.split()
rows=['code\tvaleur\tstatut\toccurrences\tjustification\tattestations']
for c in sorted(F,key=key):
    s,st,k,N,note=F[c]
    vals=' ; '.join(f"{v or '∅'}×{x}" for v,x in n[c].most_common())
    cx=' '.join(sorted(set(f"{u}{l}({w})" for u,l,a,w,d in ctx[c])))[:120]
    j=f"{vals} | {cx}"
    if c in v2: j+=f" | v2 : {v2[c][0]} ({v2[c][1]})"+(' =' if v2[c][0]==s else ' ≠')
    if s and len(s)>=2 and c[-1] in PRED: j+=' | tranche '+('conforme' if (0 if s[0]<='g' else (1 if s[0]<='p' else 2))==PRED[c[-1]] else 'NON conforme')
    if any(d for *_,d in ctx[c]): j+=' | lecture du chiffre douteuse (?)'
    a=' '.join(f"{u}:{att[c][u]}" for u in U if att[c][u])
    rows.append(f"{c}\t{s}\t{st}\t{N}\t{j}{note}\t{a}")
open('TABLE-BUYS-v4.tsv','w',encoding='utf-8').write('\n'.join(rows)+'\n')
with open('TABLE-BUYS-v4-mesure.tsv','w',encoding='utf-8') as f:
    f.write('code\tvaleur\n')
    for c in sorted(F,key=key):
        if F[c][1]=='sûr' and F[c][0]: f.write(f"{c}\t{F[c][0]}\n")
C=Counter(v[1] for v in F.values()); print(C, 'déclassés',nd)
# marks/tranche stats on sûr
t=Counter()
for c,(s,st,k,N,_) in F.items():
    if st=='sûr' and len(s)>=2 and c[-1] in PRED and m.get(s,0)<3: t[(PRED[c[-1]], 0 if s[0]<='g' else (1 if s[0]<='p' else 2))]+=1
print('tranche (marque, initiale) sur sûrs non-homophones fréquents:',sorted(t.items()))
tot=sum(len(u.G) for u in P); print('groupes',tot)
