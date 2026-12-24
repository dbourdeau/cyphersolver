import sys,os,difflib
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from commun import *
a,b=dict(lignes('mesure/B-k1.txt')),dict(lignes('mesure/B-k2.txt'))
for t in ('T1','T2'):
    n=m=d=0;ex=[]
    for r in open(f'mesure/{t}.txt').read().split():
        x=[norm(w).replace('?','') for w in a[r].split()];y=[norm(w).replace('?','') for w in b[r].split()];x=[w for w in x if w];y=[w for w in y if w];n+=len(x);m+=len(y)
        for op,i,j,k,l in difflib.SequenceMatcher(None,x,y,autojunk=False).get_opcodes():
            if op!='equal': d+=max(j-i,l-k);ex.append((r,x[i:j],y[k:l]))
    print(t,'mots copie 1',n,'copie 2',m,'mots en desaccord',d);print('  ',ex)
