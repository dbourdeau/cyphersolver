import re,random,difflib,sys
_s=open('../verify_item34313.py',encoding='utf-8').read(); exec(_s[_s.index('def norm_nl'):_s.index('def base_canon')]) # norm_nl, stem_eq du depot
def rd(p): return [t for l in open(p) if not l.startswith('#') for t in l.split()]
num=lambda t:re.match(r'\d+',t).group() if re.match(r'\d+',t) else t
def cons(p):
    a=[x.replace('?','') for x in rd(f'transcriptions/A_{p}.txt')]; b=[x.replace('?','').replace('>','') for x in rd(f'transcriptions/B_{p}.txt')]
    out=[(x,False) for x in a]
    sm=difflib.SequenceMatcher(None,[num(x) for x in a],[num(x) for x in b],autojunk=False)
    for op,i1,i2,j1,j2 in sm.get_opcodes():
        if op=='equal' or i2-i1==j2-j1:
            for k in range(i2-i1): out[i1+k]=(a[i1+k],a[i1+k]==b[j1+k])
    return out
base=lambda c:c.rstrip('_')
KEY={};CTRL={}
for l in open('../key_item34313_stpetersburg.tsv'):
    if l.startswith('#') or l.startswith('code\t'): continue
    f=l.rstrip('\n').split('\t'); c=f[1]
    if c.endswith('-') and len(c)>1: c=c[:-1]
    if f[3]=='HIGH': KEY[c]=f[2]
    elif f[3]=='CONTROL': CTRL[c]=f[2]
def clair(p): return re.findall(r"[A-Za-zÀ-ÿ0-9']+",open(f'clairs/{p}.txt').read())
def body(p):
    g=cons(p); s=0;e=len(g)
    for i,(c,o) in enumerate(g):
        if base(c)=='506+' and i<30: s=i+1
        if base(c) in('198~','763~','636^') and i>len(g)-60: e=i;break
    return g[s:e],s,e
_c={}
def eq(a,b):
    k=(a,b)
    if k not in _c: _c[k]=stem_eq(a,b)
    return _c[k]
def lcs(vals,W):  # vals: list of value or None ; returns pairs
    pos=[i for i,v in enumerate(vals) if v]; n=len(pos);m=len(W)
    L=[[0]*(m+1) for _ in range(n+1)]
    for i in range(n-1,-1,-1):
        v=vals[pos[i]];Li=L[i];Lj=L[i+1]
        for j in range(m-1,-1,-1):
            x=Lj[j] if Lj[j]>=Li[j+1] else Li[j+1]
            if eq(v,W[j]) and Lj[j+1]+1>x: x=Lj[j+1]+1
            Li[j]=x
    return L[0][0]
