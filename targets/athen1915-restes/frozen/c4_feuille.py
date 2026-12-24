# Remplace C4-FEUILLE.txt (dont le contexte livrait les reponses voisines). Memes articles, memes options, tous ouverts a la fois.
import csv,json
from pathlib import Path
H=Path(__file__).parent
R=list(csv.DictReader((H/'ETATS-MOTS.tsv').open(),delimiter='\t')); C=json.loads((H/'C4-CORRIGE.json').read_text())
out=[];i=0;cur=None
for r in R:
    if r['feuillet']!=cur: cur=r['feuillet']; out.append(f'\n\nTEXT {cur}\n')
    if r['etat_v1']!='sur' and r['etat_v2']=='sur' and r['etat_v1']!='clair':
        n,f,k,a,b=C[i]; assert f==cur and r['valeur'] in(a,b); i+=1; out.append(f'[{n}: A={a} | B={b}]')
    elif r['etat_v2'] in('probable','irresolu'): out.append('(?)')
    else: out.append(r['valeur'])
assert i==len(C); (H/'C4-FEUILLE-BIS.txt').write_text(' · '.join(out).replace('\n · ','\n')+'\n')
