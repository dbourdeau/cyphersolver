import json,sys
from pathlib import Path
H=Path(__file__).parent
C=json.loads((H/'C4-CORRIGE.json').read_text()); A=dict(l.split()[:2] for l in (H/'C4-REPONSES.txt').read_text().splitlines() if l.strip())
by={}
for n,f,k,a,b in C: by.setdefault(f,[]).append((n,A.get(str(n),'-')==k,A.get(str(n),'-'),k,a,b))
tot=[x for v in by.values() for x in v]; ok=sum(x[1] for x in tot)
for f,v in by.items(): s=sum(x[1] for x in v); print(f,f'{s}/{len(v)}={100*s/len(v):.0f}%','sous 60 %' if s<.6*len(v) else '')
print(f'C4 total {ok}/{len(tot)}={100*ok/len(tot):.1f}%','REUSSI' if ok>=.8*len(tot) else 'MANQUE'); print('erreurs',[x for x in tot if not x[1]])
