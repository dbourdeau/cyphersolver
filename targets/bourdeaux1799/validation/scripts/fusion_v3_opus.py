# fusion_v3_opus.py V3.tsv KEY-PROPOSAL.tsv SORTIE.tsv
# Règle (addendum PREREG-L0127) : toute la table v3 gelée ; puis pour chaque code de la clé Opus classé HIGH ou MED,
# la valeur Opus prévaut (ajout si absent de v3). Codes LOW d'Opus ignorés.
import sys
T={};ent=None
for l in open(sys.argv[1],encoding='utf-8'):
    q=l.rstrip('\n').split('\t')
    if q[0]=='code': ent=q; continue
    T[q[0]]=q[:2]+['v3']
nov=ch=0
for l in open(sys.argv[2],encoding='utf-8'):
    q=l.rstrip('\n').split('\t')
    if q[0]=='code' or len(q)<3 or q[2] not in ('HIGH','MED'): continue
    if q[0] in T:
        if T[q[0]][1]!=q[1]: ch+=1
        T[q[0]]=[q[0],q[1],'opus-'+q[2]]
    else: nov+=1; T[q[0]]=[q[0],q[1],'opus-'+q[2]]
with open(sys.argv[3],'w',encoding='utf-8') as f:
    f.write('code\tvaleur\tsource\n')
    for c in sorted(T,key=lambda x:(len(x),x)): f.write('\t'.join(T[c])+'\n')
print('codes fusionnés',len(T),'nouveaux',nov,'valeur remplacée',ch)
