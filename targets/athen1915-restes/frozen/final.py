# Etats finaux = ETATS-MOTS.tsv + effet de C4 (f457, f521 sous 60 % : retour a l'etat v1 ; la valeur de Lasry reste, comme probable)
import csv
from pathlib import Path
H=Path(__file__).parent
R=list(csv.DictReader((H/'ETATS-MOTS.tsv').open(),delimiter='\t'))
N1={'36169','14785','03475'};N2=N1|{'03575','78084'}
nom=lambda t,N:t in N or (t.startswith('qe') and t!='qeseodyrgk')
c={}
for r in R:
    r['etat_final']='probable' if r['feuillet'] in('f457','f521') and r['etat_v1']=='irresolu' and r['etat_v2']=='sur' else r['etat_v2']
    if r['etat_v1']=='clair': continue
    for f in(r['feuillet'],'total'):
        d=c.setdefault(f,dict(n=0,v1=0,sur=0,probable=0,irresolu=0,nn1=0,a1=0,nn=0,s=0,b=0))
        d['n']+=1;d['v1']+=r['etat_v1']=='sur';d[r['etat_final']]+=1
        if not nom(r['groupe'],N1): d['nn1']+=1;d['a1']+=r['etat_v1']=='sur'
        if not nom(r['groupe'],N2): d['nn']+=1;d['s']+=r['etat_final']=='sur';d['b']+=r['etat_v1']=='sur'
with (H/'ETATS-FINAUX.tsv').open('w') as fo:
    w=csv.DictWriter(fo,R[0].keys(),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(R)
v=lambda s,n:'read' if s*100>=95*n else 'read in part' if s*100>=60*n else 'decoded, not read'
q=lambda a,b:f'{a}/{b} ({100*a/b:.1f}%)'
for f,d in c.items(): print(f,'|',q(d['v1'],d['n']),'|',q(d['sur'],d['n']),'| sans noms v1',q(d['a1'],d['nn1']),'recalcule',q(d['b'],d['nn']),'final',q(d['s'],d['nn']),'|',d['sur'],d['probable'],d['irresolu'],'|',v(d['v1'],d['n']),'->',v(d['sur'],d['n']))
