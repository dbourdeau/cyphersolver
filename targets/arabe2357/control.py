"""Chance test: only the 19 values glossed on view 71, scored on every other view, repeated lines counted once; 2,000 shuffles."""
import sys,csv,random
sys.path.insert(0,'.'); import score as z
from decode import GLOSS as K
sys.stdout.reconfigure(encoding='utf8'); T=[]
for r in csv.DictReader(open('runs.tsv',encoding='utf8'),delimiter='\t',quoting=csv.QUOTE_NONE):
    if r['view']=='71': continue
    s=[g.rstrip('?') if g[0]!='{' and g not in('D2','D3') else '|' for g in (r['signs'] or '').split()]
    if (r['before'] or '')=='' and T: T[-1]+=s
    else: T.append(s)
W=[]
for t in T:
    cur=[]
    for g in t+['|']:
        if g=='|':
            if cur and cur not in W: W.append(cur)
            cur=[]
        else: cur.append(g)
G=[g for t in W for g in t]; print('different runs',len(W),'signs',len(G),'with a glossed value',sum(g in K for g in G))
def sc(k):
    p=[q.translate(z.CL) for t in W for q in ''.join(k.get(g,'_') for g in t).split('_') if q]
    return sum(max(z.cover(q) for q in ({x,x[1:]} if x[0]=='و' else {x})) for x in p),z.lp(p)
real=sc(K); u=list(K); v=[K[g] for g in u]; R=random.Random(2357); o=[]
for _ in range(2000): R.shuffle(v); o.append(sc(dict(zip(u,v))))
for i,n in enumerate(('letters in words','trigram')):
    a=[x[i] for x in o]; m=sum(a)/len(a); sd=(sum((x-m)**2 for x in a)/len(a))**.5
    print(n,'real %.3f'%real[i],'shuffled mean %.3f max %.3f'%(m,max(a)),'z %.1f'%((real[i]-m)/sd),'at or above:',sum(x>=real[i] for x in a),'of 2000')
