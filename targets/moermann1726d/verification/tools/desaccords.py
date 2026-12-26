# lignes ou un nombre differe, est douteux dans les deux copies, ou n'a pas de valeur : copie A || copie B
import sys,re; sys.path.insert(0,'outils')
from lire import *
K={r[0]:r[1] for r in (l.split('\t') for l in open('corpus/key-gelee.tsv',encoding='utf-8').read().splitlines()[1:])}
for i in range(1,6):
    A,LA=lire(f'copies/L{i}-a.txt',True);B,LB=lire(f'copies/L{i}-b.txt',True); b={p+n:s for p,n,T,s in LB}
    for p in A:
        q=iter([z for z in aligner(A[p],B.get(p,[])) if z[0] is not None])
        for pp,n,T,s in LA:
            if pp!=p: continue
            bad=[]
            for t in T:
                x,y=next(q)
                if x=='#': continue
                c=commun(x,y)
                if c is None: bad.append('A%s B%s'%('/'.join(x[0]) or '?', '-' if y in(None,'#') else '/'.join(y[0]) or '?'))
                elif c not in K: bad.append('<'+c+'>')
            if bad: print(p[5:]+'.'+n,'|',s,'||',b.get(p+n,'-'),'||',' ; '.join(bad))
