# usage : assembler2.py cle.tsv w1.txt w2.txt deduites.tsv groupes.txt ; prefixe ! probable, ? non lu. Mot sur : toutes ses valeurs A ou B, lues pareil dans les deux copies, sans prefixe. Page 025R (autre brouillon) hors compte.
import sys,re,io,os,contextlib,importlib.util
from collections import Counter
sp=importlib.util.spec_from_file_location('d',os.path.join(os.path.dirname(os.path.abspath(__file__)),'decode.py')); d=importlib.util.module_from_spec(sp)
with contextlib.redirect_stdout(io.StringIO()): sp.loader.exec_module(d)
D=dict(l.rstrip('\n').split('\t') for l in open(sys.argv[4],encoding='utf-8'))
g=open(sys.argv[5]).read().split(); B=[x for x in d.B if not x[0].startswith('025R')]
c=Counter(); o='';p='';i=k=n=0;liste=[]
while k<len(B):
    r,x=B[k]
    if r.split('.')[0]!=p: p=r.split('.')[0]; o+=f'\n\n# {p}\n'
    if x[0]=='{': o+=x[1:-1]+' '; k+=1; continue
    m=g[i]; i+=1; pre=m[0] if m[0] in '!?' else ''; w=m[len(pre):].split('.')
    vals=[];ok=True
    for z in w:
        while B[k][1][0]=='{':
            if B[k][1].strip('{}- ')!='': sys.exit(f'clair dans {m} a {B[k]}')
            k+=1
        if B[k][1].replace('X','8')!=z: sys.exit(f'{B[k]} attendu {z} dans {m}')
        v=d.K.get(z)
        if not v or v[1]=='C' or n not in d.ok: ok=False
        vals.append(D[z] if z in D else v[0] if v else '<'+z+'>'); n+=1;k+=1
    s='.'.join(w)
    if len(w)==1 and (w[0].isdigit() and 723<=int(w[0])<1000 or m in("?77?","!72?")): c['nom']+=1; o+=f'#{s} '; continue
    e='ouvert' if pre=='?' else 'sur' if ok and not pre else 'probable'
    c[e]+=1; liste.append((s,''.join(vals),e)); o+={'sur':'%s ','probable':'{%s} ','ouvert':'<%s> '}[e]%(''.join(vals) if e!='ouvert' else s)
assert i==len(g),(i,len(g))
print(o.strip()); t=c['sur']+c['probable']+c['ouvert']
print(f"\n## mots chiffres {t} : surs {c['sur']} ({c['sur']/t:.3f}), probables {c['probable']}, non lus {c['ouvert']} ; noms de code a part {c['nom']} ; nombres {n}")
print('## non surs :',' ; '.join(f'{a} {b} {e}' for a,b,e in liste if e!='sur'))
