# fill.py : lignes sans aucune glose remplies avec KEY-ALL ; sûr (≥3 attestations majoritaires), {probable} (1-2), ‹code› irrésolu
import sys,os,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from common import *
K=json.load(open('key/KEY-ALL.json')); A=json.load(open('key/KEY-ALL-ATTEST.json'))
G={}
for d in ['transcription/gA','transcription/gB','transcription/gC']: G.update(read_gloss(d))
T={l.split('\t')[0]:l.rstrip('\n').split('\t')[1].split() for l in open('transcription/T-ALL.txt')}
n=s=p=u=0
for lid,segs in sorted(G.items()):
    gl=[x for x in segs if x[0]!='CLEAR']
    if not gl or any(g for cs,g in gl): continue
    out=[]
    for c in T.get(lid,[]):
        n+=1
        if c in K:
            f=A.get(c,{}).get(K[c],0)
            if f>=3: out.append(K[c]); s+=len(K[c])
            else: out.append('{'+K[c]+'}'); p+=len(K[c])
        else: out.append('‹'+c+'›'); u+=1
    print(f'{lid}\t{" ".join(T.get(lid,[]))}\n\t→ {" ".join(out)}')
print(f'# {n} groupes ; lettres sûres {s}, probables {p} ; groupes irrésolus {u}')
