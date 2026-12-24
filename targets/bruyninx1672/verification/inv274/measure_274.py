"""Frozen rule (rule.py) and word codes (codes.tsv) of bruyninx1672 against the glosses of inv. 274, views 0019-0020. Not blind."""
import random,re,sys,os
D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D,os.path.dirname(D)]
from rule import decode, ALPHA
def norm(s): return re.sub('[^a-z]','',s.lower().replace('j','i').replace('v','u'))
def lcs(a,b):
    p=[0]*(len(b)+1)
    for x in a:
        q=[0]
        for j,y in enumerate(b): q.append(p[j]+1 if x==y else max(p[j+1],q[j]))
        p=q
    return p[-1]
P=[l.rstrip('\n').split('\t') for l in open(os.path.join(D,'h274_pairs.tsv')) if l[0]!='#']
L=[(n.split(),g) for n,g,_ in P if all(int(t.split('^')[-1])<100 for t in n.split())]
def score(alpha,y=False,show=False):
    ok=n=0; s=None
    for t,g in L:
        d,s=decode(t,alpha,s); w=''.join(x or '#' for x in d if x!='')
        if g=='[...]':
            if show: print('  left out',w,g)
            continue
        h=norm(g.replace('ij','y') if y else g); k=lcs(w.replace('ii','y') if y else w,h); ok+=k; n+=len(w)
        if show: print('  %-14s %-14s %d/%d'%(w,g,k,len(w)))
    return ok,n
def run(y):
    a=score(ALPHA,y,not y); R=random.Random(20261223); c=[]
    for _ in range(200):
        x=list(ALPHA); R.shuffle(x); k=score(x,y); c.append(k[0]/k[1])
    print('letters%s: %d of %d = %.3f; 200 shuffled alphabets: mean %.3f, best %.3f'%(' (ij counted as y; added after the measure)' if y else '',*a,a[0]/a[1],sum(c)/200,max(c)))
run(False)
if '--ij' in sys.argv: run(True)
codes=dict(l.rstrip('\n').split('\t') for l in open(next(p for p in (os.path.join(D,'codes.tsv'),os.path.join(os.path.dirname(D),'codes.tsv')) if os.path.exists(p))))
print('word codes already in codes.tsv:')
for n,g,l in P:
    b=n.split('^')[-1]
    if ' ' not in n and int(b)>99 and b in codes: print('  %-6s key: %-20s gloss: %s'%(n,codes[b],g))
