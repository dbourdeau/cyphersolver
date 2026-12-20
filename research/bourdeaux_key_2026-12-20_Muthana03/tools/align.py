"""Viterbi alignment of cipher groups to French tokens.
usage: align.py groups.txt french.txt out.tsv [keyfile-extra.tsv]"""
import sys,math
sys.path.insert(0,'.')
from common import *
gfile,ffile,out=sys.argv[1:4]
K=prior_key()
if len(sys.argv)>4:
    for r in csv.DictReader(open(sys.argv[4],encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE):
        K[r['code']]=(r['value'],'BERLIN',r.get('status','berlin'))
G=open(gfile,encoding='utf-8').read().split()
F=ftokens(open(ffile,encoding='utf-8').read())
N,M=len(G),len(F)
W={'HIGH':4.0,'MED':3.0,'LOW':2.0,'BERLIN':4.0}
def gcost(g,piece,role):
    """role: 'w' whole word(s), 'b' word-begin, 'm' middle, 'e' end"""
    gg=g.rstrip('?')
    n,mk=mark(gg)
    c=0.0
    if gg in K:
        v,cl,_=K[gg]; nv=norm(v)
        if nv==piece: return -W.get(cl,2)
        # partial agreement (e.g. 'de' vs 'des', plural)
        if nv and (piece.startswith(nv) or nv.startswith(piece)) and min(len(nv),len(piece))>=2: c-=0.5
        else: c+=0.7
    if mk in ('+','='): return c+0.4
    L=piece[0]
    ok=in_section(L,mk)
    if ok is False: c+= 1.2 if role in ('w','b') else 0.6
    return c
NUL=1.6; SKIP=2.2; NULEDGE=0.15
INF=1e18
# precompute word encodings: for token j, list of (m, pieces) ; also two-token merges
enc={}
def options(j):
    if j in enc: return enc[j]
    w=F[j][1]
    o=[(1,1,[w])]
    for m in (2,3,4):
        if len(w)>=2*m-1:
            for p in syll_splits(w,m): o.append((1,m,p))
    if j+1<M:
        o.append((2,1,[w+F[j+1][1]]))
        w2=F[j+1][1]
        o.append((2,2,[w+w2[:max(1,len(w2)//2)],w2[max(1,len(w2)//2):]]) if len(w2)>2 else (2,1,[w+w2]))
    enc[j]=o; return o
band=int(0.25*N)+60
D=[[INF]*(M+1) for _ in range(N+1)]
B=[[None]*(M+1) for _ in range(N+1)]
D[0][0]=0
for i in range(N+1):
    for j in range(M+1):
        if abs(i - j*N/M)>band and not (j==0 or j==M): continue
        d=D[i][j]
        if d>=INF: continue
        # null group
        if i<N:
            c=NULEDGE if (j==0 or j==M) else NUL
            if d+c<D[i+1][j]: D[i+1][j]=d+c; B[i+1][j]=('n',)
        if j<M:
            if d+SKIP<D[i][j+1]: D[i][j+1]=d+SKIP; B[i][j+1]=('s',)
            for (nt,m,pieces) in options(j):
                if i+m>N or j+nt>M: continue
                c=0
                for k,p in enumerate(pieces):
                    role='w' if m==1 else ('b' if k==0 else ('e' if k==m-1 else 'm'))
                    c+=gcost(G[i+k],p,role)
                c+=0.35*(m-1)+(0.6 if nt==2 else 0)
                if d+c<D[i+m][j+nt]: D[i+m][j+nt]=d+c; B[i+m][j+nt]=('w',m,nt,pieces)
# backtrack
i,j=N,M; rows=[]
while i>0 or j>0:
    b=B[i][j]
    if b[0]=='n': rows.append((i-1,G[i-1],'<null>','','')); i-=1
    elif b[0]=='s': rows.append((None,'','<skip>',F[j-1][0],'')); j-=1
    else:
        _,m,nt,pieces=b
        words=' '.join(F[j-nt+t][0] for t in range(nt))
        for k in range(m-1,-1,-1):
            pc=pieces[k]
            lab=pc if m==1 else (pc+'-' if k==0 else ('-'+pc if k==m-1 else '-'+pc+'-'))
            rows.append((i-m+k,G[i-m+k],lab,words,str(j-nt)))
        i-=m; j-=nt
rows.reverse()
with open(out,'w',encoding='utf-8') as f:
    f.write('idx\tgroup\tpiece\tword\twordidx\tprior\tagree\n')
    for r in rows:
        g=r[1].rstrip('?'); pv=K.get(g,('','',''))
        agree=''
        if pv[0] and r[2] not in ('<null>','<skip>'):
            agree='Y' if norm(pv[0])==norm(r[2]) else 'N'
        f.write('\t'.join(['' if r[0] is None else str(r[0]),r[1],r[2],r[3],r[4],(pv[0]+'/'+pv[1]) if pv[0] else '',agree])+'\n')
print('cost',D[N][M],'N',N,'M',M)
