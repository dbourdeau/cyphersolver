import sys,re,difflib
# fusion255.py A.txt B.txt ARBITRAGE.tsv PAGE  -> stdout (REGLE-ARBITRAGE-255.md)
# ARBITRAGE.tsv : page<TAB>Lnn<TAB>A<TAB>B<TAB>decision (A/B = jetons du désaccord, séparés par des espaces ; décision vide = rien)
def toks(s):
    s=s.split('#')[0]
    return [re.sub(r'\[.*?\]','',t) for t in s.split() if t not in ('--','(',')')]
def lines(p):
    d={}
    for l in open(p,encoding='utf-8'):
        m=re.match(r'^L(\d+)\s+(.*)',l.strip())
        if m: d[int(m.group(1))]=toks(m.group(2))
    return d
A_,B_,arb,p=sys.argv[1:5]; ARB={}
for l in open(arb,encoding='utf-8'):
    q=l.rstrip('\n').split('\t')
    if q[0]!='page' and len(q)>=5: ARB[(q[0],q[1],q[2],q[3])]=q[4]
A,B=lines(A_),lines(B_); res=[]; st={'sur':0,'arbitre':0,'manque':0}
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
    res.append('%s L%02d %s'%(p,k,' '.join(o)))
print('# %s fusion A/B + arbitre C %s'%(p,st)); print('\n'.join(res))
