import sys,re,difflib,os
sys.path.insert(0,os.path.dirname(__file__))
from compare319 import lines
# fusion319.py PAGE -> transcriptions/fusion/PAGE.txt (REGLE-ARBITRAGE-319.md)
p=sys.argv[1]; D='transcriptions/'
ARB={}
for l in open(D+'arbitrage-319.tsv',encoding='utf-8'):
    q=l.rstrip('\n').split('\t')
    if q[0]=='page': continue
    ARB[(q[0],q[1],q[2],q[3])]=q[4]
A,B=lines(D+'passeA/%s.txt'%p),lines(D+'passeB/%s.txt'%p); res=[]; st={'sur':0,'arbitre':0,'manque':0}
for k in sorted(set(A)|set(B)):
    a,b=A.get(k,[]),B.get(k,[]); s=lambda x:[t.rstrip('?') for t in x]; o=[]
    for op,i1,i2,j1,j2 in difflib.SequenceMatcher(None,s(a),s(b),autojunk=False).get_opcodes():
        if op=='equal':
            o+=[x.rstrip('?')+('?' if x.endswith('?') and y.endswith('?') else '') for x,y in zip(a[i1:i2],b[j1:j2])]; st['sur']+=i2-i1
        else:
            key=(p,'L%02d'%k,' '.join(a[i1:i2]),' '.join(b[j1:j2])); v=ARB.get(key)
            if v is None: v=' '.join(x.rstrip('?')+'?' for x in a[i1:i2]); st['manque']+=1
            else: st['arbitre']+=len(v.split())
            o+=v.split()
    res.append('L%02d %s'%(k,' '.join(o)))
open(D+'fusion/%s.txt'%p,'w',encoding='utf-8').write('# %s fusion A/B + arbitre C (REGLE-ARBITRAGE-319.md) %s\n'%(p,st)+'\n'.join(res)+'\n')
print(p,st)
