import json,collections
K=json.load(open('cle-111-112.json'))['lettres'];CO={'35','36','39','45','56','58','67','82','99','141'}
S=collections.OrderedDict()
for p in json.load(open('positions-H.json')): S.setdefault(p['serie'],[]).append(p)
f=lambda n:K.get(n,f'<{n}>') if n else '<?>'
o=[];T=0
for s,v in S.items():
    c=[];k=0
    for p in v:
        if p['num'] in CO: c.append('[CODE]');continue
        k+=1
        if p['accord']: c.append(f(p['num']));continue
        q=[]
        for x in (p['B'],p['A']):
            z=f(x.rstrip('?')) if x else 'rien'
            if z not in q: q.append(z)
        c.append('('+'/'.join(q)+')' if len(q)>1 else q[0])
    if k: o.append(f"S{s} ({k}) : "+' '.join(c));T+=k
open('entree-lecteurs.txt','x').write('\n'.join(o)+'\n');print('\n'.join(o));print(len(o),T)
