"""Pieces nues : N1 et N2 alignes, valeur de la cle. a=A  b~=B  ?=sans valeur  !=lu autrement dans N2"""
import sys,os,difflib
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D);C=D+'/../copies/'
from lire import nombres
K={}
for l in list(open(D+'/../cle.tsv'))[1:]:
    p=l.rstrip('\n').split('\t');K[p[0]]=(p[1],'' if p[2]=='(nul)' else p[2])
a,b=[nombres(C+f'N{k}-nombres.txt') for k in(1,2)]
f=lambda L:[(p,i,g[0] or '('+str(g[1])+')') for i,(p,r) in enumerate(L) for g in r]
x,y=f(a),f(b);S=difflib.SequenceMatcher(None,[t[2] for t in x],[t[2] for t in y],autojunk=False);ok={}
for i,j,n in S.get_matching_blocks():
    for k in range(n): ok[i+k]=1
if __name__=='__main__':
    print('groupes N1',len(x),'N2',len(y),'concordants',len(ok));import collections;c=collections.Counter()
    last=None;o=[]
    for k,(p,i,g) in enumerate(x):
        if i!=last:
            if o:print(' '.join(o))
            o=[f'{p}.{i}:'];last=i
        q,v=K.get(g,('?','?'));c[q if k in ok else 'desaccord']+=1
        o.append(f"{g}={v or '0'}"+('' if q=='A' else '~' if q=='B' else '')+('' if k in ok else '!'))
    print(' '.join(o));print(c)
    for t,i1,i2,j1,j2 in S.get_opcodes():
        if t!='equal':print(t,x[i1][:2] if i1<len(x) else '',[u[2] for u in x[i1:i2]],[u[2] for u in y[j1:j2]])
