"""Clés Z et P par alignement chiffre / clair d'époque (Viterbi, amorce lue à l'oeil, 6 tours).
usage: aligne.py DOSSIER [--sans PIECE]   écrit rien ; importable."""
import sys,re,unicodedata
from collections import Counter,defaultdict
from math import log
def norm(s):
    s=unicodedata.normalize('NFD',s.lower());s=''.join(c for c in s if not unicodedata.combining(c))
    return re.sub('[^a-z0-9]','',s)
ABR=[(r'\bSr[.a]?\s',' señor '),(r'\bLic\.','licenciado'),(r'\bPte\.?','presidente'),(r'\bGobor\b','gobernador'),(r'\bUd\b\.?','usted'),(r'1ª|1a\b','primera')]
def clair(L):
    d=defaultdict(str);k=None
    for l in open(L+'/copieA/clair.txt',encoding='utf-8'):
        l=l.strip()
        if l.startswith('@'): k=l[1:6];continue
        if not k or l.startswith(('(verso','(dessous')): 
            if l.startswith(('(verso','(dessous')): k=None
            continue
        l=re.sub(r'\[[^\]]*\]|\(\?\)','',l)
        for a,b in ABR:l=re.sub(a,b,l+' ',flags=re.I)
        d[k]+=l+' '
    d={k:norm(v) for k,v in d.items()}
    R={'15107':'15108','15110':'15109','15114':'15113','15116':'15115','15128':'15127','15985':'15984'}
    return {R.get(k,k):v for k,v in d.items()}
def chiffre(L):
    d={};k=None
    for l in open(L+'/final/chiffre.txt',encoding='utf-8'):
        l=l.strip()
        if l.startswith('@'):k=l[1:6];d[k]=[]
        elif k and not l.startswith('/'):
            for m in re.finditer(r'"([^"]*)"|(\S+)',l):
                if m[1] is not None:
                    w=norm(re.sub(r'\(\?\)','',m[1]))
                    if w:d[k].append(('c',w))
                else:
                    s=m[2]; ok=re.fullmatch(r'(\d+)(\(\?\))?',s)
                    d[k].append(('g',ok[1] if ok else None, bool(ok and ok[2]) ))
    return d
def viterbi(tok,txt,P):
    """P[g]={val:score}. retourne liste (i token, valeur ou None)."""
    n,m=len(tok),len(txt);INF=-1e9
    B=[[INF]*(m+1) for _ in range(n+1)];bk=[[None]*(m+1) for _ in range(n+1)];B[0][0]=0
    for i in range(n+1):
        Bi=B[i]
        for j in range(m):   # lettre du clair sans chiffre
            v=Bi[j]-1.5
            if v>Bi[j+1]:Bi[j+1]=v;bk[i][j+1]=('s',j)
        if i==n:break
        t=tok[i];N=B[i+1];K=bk[i+1]
        for j in range(m+1):
            b=Bi[j]
            if b<=INF/2:continue
            if t[0]=='c':
                w=t[1]
                if txt.startswith(w,j):
                    v=b+2*len(w);jj=j+len(w)
                    if v>N[jj]:N[jj]=v;K[jj]=('c',j)
                v=b-1.0*min(len(w),8)
                if v>N[j]:N[j]=v;K[j]=('x',j)
                continue
            pr=P.get(t[1],{})
            for w,sc in pr.items():
                if txt.startswith(w,j):
                    v=b+1.5+1.2*len(w)+sc;jj=j+len(w)
                    if v>N[jj]:N[jj]=v;K[jj]=('g',j)
            for ln in range(1,17):
                if j+ln>m:break
                v=b-(1.0+.9*abs(ln-2)) - (2.5 if pr else 0)
                if v>N[j+ln]:N[j+ln]=v;K[j+ln]=('n',j)
            v=b-(6 if pr else 4)
            if v>N[j]:N[j]=v;K[j]=('x',j)
    out=[];i,j=n,m
    while i or j:
        o,p=bk[i][j]
        if o=='s':j=p;continue
        out.append((i-1,None if o=='x' else txt[p:j]));i-=1;j=p
    return out[::-1],B[n][m]
def apprend(C,T,pieces,seed,tours=6):
    P={g:{v:0.} for g,v in seed.items()};V={}
    for r in range(tours):
        V=defaultdict(Counter);A={}
        for k in pieces:
            A[k],_=viterbi(C[k],T[k],P)
            for i,v in A[k]:
                t=C[k][i]
                if t[0]=='g' and t[1] and v:V[t[1]][v]+=1
        P={}
        for g,c in V.items():
            tot=sum(c.values());P[g]={v:log((n)/(tot+.5))+min(n,4)*.3 for v,n in c.items()}
    return V,A
def cle(V): return {g:c.most_common(1)[0][0] for g,c in V.items()}
Z=['15105','15108','15109','15111','15112','15113','15115','15117','15119','15120','15121','15122','15123','15126','15127','18087']
PP=['15984','15986','15987','15988','15991','15992','15995']
