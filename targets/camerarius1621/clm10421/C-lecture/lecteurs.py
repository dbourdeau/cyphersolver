import json,collections
K=json.load(open('../B-mesure-cle/cle-etendue.json'))['lettres']
S=collections.OrderedDict()
for p in json.load(open('positions.json')): S.setdefault(p['serie'],[]).append(p)
f=lambda n:K.get(n,f'<{n}>') 
o=[];nb=[]
for s,v in S.items():
    if not any(p['lettre'] for p in v): continue
    c=[];k=0
    for p in v:
        if not p['lettre']: c.append('[CODE]');continue
        k+=1
        if p['accord']: c.append(f(p['num']));continue
        a,b=[(x or '').split('|')[0].strip('?~') if x else None for x in(p['A'],p['B'])]
        q=[];[q.append(z) for z in(f(b) if b else 'rien',f(a) if a else 'rien') if z not in q]
        c.append('('+'/'.join(q)+')')
    nb.append((s,k));o.append(f"S{s} ({k}) : "+' '.join(c))
open('entree-lecteurs.txt','x').write('\n'.join(o)+'\n');print('\n'.join(o));print(len(nb),sum(k for _,k in nb))
