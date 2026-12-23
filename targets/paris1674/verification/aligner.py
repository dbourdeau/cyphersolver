# Lit les copies A, B, C (et D si présente), remet les rejets à leur place, aligne tout sur la copie A.
import re,glob,collections
def load(c):
    d=collections.OrderedDict()
    for f in sorted(glob.glob(f'suite-{c}-L?.txt')):
        for l in open(f,encoding='utf8'):
            m=re.match(r'\s*(00\d\d[a-z]?)\s+(L\d+[a-z]?)\s?(.*)',l)
            if not m: continue
            s=m[3].split('#')[0]
            s=re.sub(r'\?\[[^\]]*\]','?',s)
            s=re.sub(r'\{(barr|soulign|trait|rejet|en marge|écrit|au-dessus de)[^}]*\}','',s)
            s=re.sub(r'\[(?!\.\.\.)[^\]]*\]','',s)
            s=re.sub(r'\{[^}]*surcharg[^}:]*\}|\([^)]*\)',lambda k:' '+' '.join(re.findall(r'~(\d{3})',k[0]))+' ',s) if ':' not in s or c in'CD' else re.sub(r'\([^)]*\)','',s)
            s=re.sub(r'\{[^}]*?:\s*([^}]*)\}',r' \1 ',s)
            for x in re.findall(r'(?<!\d)\d{3}\??(?!\d)',s):
                if x[:3] not in('100','308') and not(m[1]=='0075g' and m[2]=='L00'): d.setdefault(m[1],[]).append((m[2],x))
    return d
def cout(x,y): return 0 if x==y else sum(p!=q for p,q in zip(x,y))*0.6+.1
def nw(a,b):
    n,m=len(a),len(b); D=[[0]*(m+1) for _ in range(n+1)]
    for i in range(1,n+1): D[i][0]=i*1.0
    for j in range(1,m+1): D[0][j]=j*1.0
    for i in range(1,n+1):
        for j in range(1,m+1): D[i][j]=min(D[i-1][j-1]+cout(a[i-1],b[j-1]),D[i-1][j]+1.0,D[i][j-1]+1.0)
    r=[None]*n; i,j=n,m; extra=[]
    while i and j:
        if abs(D[i][j]-D[i-1][j-1]-cout(a[i-1],b[j-1]))<1e-9: r[i-1]=j-1; i-=1; j-=1
        elif abs(D[i][j]-D[i-1][j]-1)<1e-9: i-=1
        else: j-=1; extra.append(j)
    return r,extra+list(range(j))
def ordre(ref,t):
    # remet les nombres rejetés (déplacés par un copiste) : retire les non alignés et les replace là où A a un trou
    r,ex=nw([x[1][:3] for x in ref],[x[1][:3] for x in t]); out=[None if k is None else t[k] for k in r]; ex=sorted(ex)
    for k,v in enumerate(out):
        if v is None:
            for e in list(ex):
                if t[e][1][:3]==ref[k][1][:3]: out[k]=t[e]; ex.remove(e); break
    return out,[t[e] for e in ex]
