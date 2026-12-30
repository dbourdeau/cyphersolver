import re,unicodedata,sys
def lire(p):
    d={}
    for l in open(p,encoding='utf-8'):
        l=l.rstrip('\n')
        if l.startswith('s3'): k,t=l.split('\t',1); d[k]=t
    return d
PONCT={',','.',':','=','>','<','<*','<**',';'}
def signes(t):
    """liste de jetons (signes et '/')"""
    o=[]
    for x in t.split():
        x=x.replace('!','')
        if x in PONCT: continue
        o.append('O' if x=='O+' else x)
    return o
def norm(s):
    o=''
    for c in s.lower():
        if c in 'ąęł': o+=c; continue
        c=unicodedata.normalize('NFD',c)[0]
        if c.isalpha(): o+={'j':'i','v':'u'}.get(c,c)
    return o
def nw(a,b,eq=lambda x,y:x==y):
    n,m=len(a),len(b); S=[[-(i+j) if i*j==0 else 0 for j in range(m+1)] for i in range(n+1)]
    for i in range(1,n+1):
        for j in range(1,m+1): S[i][j]=max(S[i-1][j-1]+(1 if eq(a[i-1],b[j-1]) else -1),S[i-1][j]-1,S[i][j-1]-1)
    i,j,o=n,m,[]
    while i or j:
        if i and j and S[i][j]==S[i-1][j-1]+(1 if eq(a[i-1],b[j-1]) else -1): o.append((i-1,j-1)); i-=1;j-=1
        elif i and S[i][j]==S[i-1][j]-1: o.append((i-1,None)); i-=1
        else: o.append((None,j-1)); j-=1
    return o[::-1]
def score(sig,cl,key,fold=lambda s:s):
    ok=col=0
    for L in sig:
        d=[fold(key.get(s,'?')) for s in sig[L]]; g=fold(cl[L]); p=nw(d,g); col+=len(p)
        ok+=sum(1 for i,j in p if i is not None and j is not None and d[i]==g[j])
    return ok,col
FOLD=lambda s:s.replace('ą','a').replace('ę','e').replace('ł','l')
