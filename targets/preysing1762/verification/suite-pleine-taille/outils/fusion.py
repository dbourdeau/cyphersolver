# fusionne n1 et n2 : identique -> nombre ; compatible -> chiffres connus de l'une ou l'autre, suivi de ~ ; contraire -> n1/n2
import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from commun import *
A=dict(nombres(sys.argv[1]));B=dict(nombres(sys.argv[2]));brut=dict(lignes(sys.argv[1]))
import re
for r in open(sys.argv[3]).read().split():
    a,b=A[r],B[r];o=[]
    if len(a)!=len(b): o=['|'.join([' '.join(a),' '.join(b)])];print(r+':',*o);continue
    it=iter(zip(a,b))
    def f(m):
        if m.group(0)[0]=='{': return '{mots}'
        x,y=next(it)
        if x==y: return x
        if len(x)==len(y) and all(p==q or '?' in(p,q) for p,q in zip(x,y)): return ''.join(q if p=='?' else p for p,q in zip(x,y))+'~'
        return f'{x}/{y}'
    print(r+':',re.sub(r'\{[^}]*\}|[0-9?]+',f,brut[r]).replace('.',''))
