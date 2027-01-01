"""Shared functions. Sheet format: groups separated by spaces, clear words in [brackets], '#' = comment line.
'NN?' = doubtful group (counts with its best reading), '??' = illegible group."""
import re,unicodedata
DI=('ll','rr','ch')
def norm(s):
    s=s.lower().replace('ñ','\1')
    s=''.join(c for c in unicodedata.normalize('NFD',s) if not unicodedata.combining(c)).replace('\1','ñ')
    return re.sub('[^a-zñ]','',s)
def sheet(p):
    out=[]
    for l in open(p,encoding='utf8'):
        if l.startswith('#'): continue
        for m in re.finditer(r'\[([^\]]*)\]|(\S+)',l):
            if m.group(1) is not None: out+=[('c',x) for x in norm(m.group(1))]
            else:
                g=m.group(2); out.append(('g',g if g=='??' else g.rstrip('?')))
    return out
def notice(p): return norm(' '.join(l for l in open(p,encoding='utf8') if not l.startswith('#')))
def table(p):
    """published key.tsv: two-digit numbers with one letter or ll, rr, ch; everything else is left out"""
    t={}
    for l in open(p,encoding='utf8'):
        f=l.rstrip('\n').split('\t')
        if len(f)>1 and re.fullmatch(r'\d\d?',f[0]):
            v=norm(f[1])
            if v==re.sub(r'\s','',f[1].lower()) and (len(v)==1 or v in DI): t[f[0].zfill(2)]=v
    return t
def align(sh,no,t):
    """[(token, text or None, start in notice)]: least edit cost, ends of the notice free, ties to more agreements.
    A group takes its own value (cost 0), or one other letter or one of ll, rr, ch (cost 1), or nothing (cost 1). Same rule for every table."""
    n,m=len(sh),len(no); D=[[(0,0)]*(m+1)]; T=[[None]*(m+1)]
    for i in range(1,n+1):
        k,v=sh[i-1]; val=t.get(v) if k=='g' else v; row=[]; tr=[]; P=D[-1]
        for j in range(m+1):
            c=[((P[j][0]+1,P[j][1]),'u')]
            for w in (1,2):
                if j<w: continue
                x=no[j-w:j]
                if w==2 and (k=='c' or x not in DI): continue
                eq=val==x; a=P[j-w]
                c.append(((a[0]+(not eq),a[1]-(eq and k=='g')),w))
            if j: c.append(((row[j-1][0]+1,row[j-1][1]),'l'))
            b=min(c,key=lambda x:x[0]); row.append(b[0]); tr.append(b[1])
        D.append(row); T.append(tr)
    j=min(range(m+1),key=lambda x:D[n][x]); i=n; out=[]
    while i:
        s=T[i][j]
        if s=='u': i-=1; out.append((sh[i],None,None))
        elif s=='l': j-=1
        else: i-=1; j-=s; out.append((sh[i],no[j:j+s],j))
    return out[::-1]
def score(al,t,a=0,b=None):
    """agreements, groups with a value, all groups; on the groups numbered a..b-1 of the sheet"""
    g=[(v,x) for (k,v),x,_ in al if k=='g'][a:b]
    return sum(v in t and t[v]==x for v,x in g),sum(v in t for v,_ in g),len(g)
def units(seg,k):
    if len(seg)==k: return list(seg)
    u=re.findall('ll|rr|ch|.',seg)
    return u if len(u)==k else None
def runs(sh,no):
    """clean runs only: [(group index, text)]; both neighbouring clear letters must be matched, and the run must have as many
    groups as the notice has letters there (all ll, rr, ch as one unit if the plain count does not fit)"""
    al=align(sh,no,{}); out=[]; i=g=0
    while i<len(sh):
        if sh[i][0]=='c': i+=1; continue
        e=i
        while e<len(sh) and sh[e][0]=='g': e+=1
        ok=True; A,B=0,len(no)
        if i: ok&=al[i-1][1]==sh[i-1][1]; A=(al[i-1][2] or 0)+1
        if e<len(sh): ok&=al[e][1]==sh[e][1]; B=al[e][2] or 0
        u=units(no[A:B],e-i) if ok and B>A else None
        out.append((g,e-i,no[A:B] if ok else None,u)); g+=e-i; i=e
    return out
