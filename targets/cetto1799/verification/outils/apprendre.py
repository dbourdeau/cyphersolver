"""Alignement continu groupes/clair (segmentation de Viterbi iteree) ; sortie : tsv des alignements et cle A/B."""
import re,sys,glob,unicodedata,math,collections,os
from multiprocessing import Pool
O=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def norm(s):
    s=s.replace('œ','oe').replace('æ','ae').replace('ç','c')
    return ''.join(c for c in unicodedata.normalize('NFD',s.lower()) if not unicodedata.combining(c))
def load(files):
    docs=[];cur=None;last=None
    for f in sorted(files):
        for l in open(f,encoding='utf8'):
            l=l.strip()
            if not l or l[0]=='#':continue
            if l[0]=='@':
                n=int(re.search(r'\d+',l).group())
                if cur is None or n-last>1 or n in(142,158,129,133,138,154) and l.endswith('R') : cur=[];docs.append(cur)
                last=n;tag=l;continue
            if '|' not in l: print('IGN',f,l,file=sys.stderr);continue
            a,b=l.split('|',1)
            gs=[(re.sub(r'\D','',g),'?' in g) for g in b.split()]
            gs=[g for g in gs if len(g[0])==4]
            words=re.findall(r'[a-z0-9]+',norm(a))
            cur.append((tag,words,gs))
    return docs
def prep(doc):
    T='';W=set([0]);gl=[];ls=[]
    for i,(tag,ws,gs) in enumerate(doc):
        st=len(T)
        for w in ws:T+=w;W.add(len(T))
        ls.append((st,len(T)))
        k=max(1,len(gs))
        for j,g in enumerate(gs):gl.append((g[0],g[1],i,st+(len(T)-st)*(j+.5)/k,tag))
    return T,W,gl
ML=16
LP=[.10,.05,.16,.14,.12,.10,.07,.06,.05,.04,.03,.025,.02,.015,.01,.008,.006]
def base(T,W,a,b):
    p=LP[b-a]*14.0**-(b-a)
    if b>a:
        if a not in W:p*=.35
        if b not in W:p*=.35
        for x in range(a+1,b):
            if x in W:p*=.25
    return p
AL=0.5
def vit(args):
    (T,W,gl),C,N=args
    m=len(T);INF=-1e18
    prev={0:0.0};bp=[]
    win=90
    for k,(g,q,i,c,tag) in enumerate(gl):
        cur={};b={};cg=C.get(g,{});n=N.get(g,0)
        for a,s in prev.items():
            for e in range(a,min(m,a+ML)+1):
                if abs(e-c)>win:continue
                p=(cg.get(T[a:e],0)+AL*base(T,W,a,e))/(n+AL)
                v=s+math.log(p)-((e+a)/2-c)**2/2/32**2
                if v>cur.get(e,INF):cur[e]=v;b[e]=a
        if not cur: raise SystemExit(f'bloc {tag} {g}')
        prev=cur;bp.append(b)
    e=max(prev,key=lambda x:prev[x]-(m-x)*2.5)
    out=[]
    for k in range(len(gl)-1,-1,-1):
        a=bp[k][e];out.append((gl[k][4],gl[k][0],gl[k][1],T[a:e]));e=a
    return out[::-1]
def init(P,R=30):
    occ=collections.defaultdict(list)
    tot=collections.Counter();nw=0
    for T,W,gl in P:
        for g,q,i,c,tag in gl:
            a=max(0,int(c)-R);b=min(len(T),int(c)+R)
            S={}
            for x in range(a,b):
                for y in range(x+1,min(b,x+13)+1):
                    s=T[x:y];w=(1 if x in W else .5)*(1 if y in W else .5)*(1 if not any(z in W for z in range(x+1,y)) else .5)
                    if w>S.get(s,0):S[s]=w
            occ[g].append(S);nw+=1
            for s in S:tot[s]+=1
    C={}
    for g,L in occ.items():
        n=len(L)
        if n<2:continue
        k=collections.Counter();w=collections.Counter()
        for S in L:
            for s,x in S.items():k[s]+=1;w[s]+=x
        best=[]
        for s,kk in k.items():
            if kk<2:continue
            p0=min(.98,(tot[s]-kk+.5)/(nw-n+1));f=min(.98,kk/n)
            if f<=p0:continue
            ll=kk*math.log(f/p0)+(n-kk)*math.log((1-f+1e-9)/(1-p0))
            best.append((ll+1.5*math.log(w[s]/kk)*1.0,s,kk))
        best.sort(reverse=True)
        if best and best[0][0]>3:C[g]={best[0][1]:best[0][2]*.7}
    return C,{g:len(L) for g,L in occ.items()}
def train(docs,it=8):
    P=[prep(d) for d in docs];C,N=init(P)
    with Pool() as po:
        for t in range(it):
            R=po.map(vit,[(p,C,N) for p in P])
            C=collections.defaultdict(collections.Counter)
            for r in R:
                for tag,g,q,s in r:
                    if not q:C[g][s]+=1
            N={g:sum(c.values()) for g,c in C.items()}
            C={g:dict(c) for g,c in C.items()}
            print(t,sum(max(c.values()) for c in C.values()),sum(N.values()),file=sys.stderr)
    return R,C
def key(C):
    K={}
    for g,c in C.items():
        n=sum(c.values());s,k=max(c.items(),key=lambda x:(x[1],len(x[0])))
        K[g]=('A' if k>=2 and k/n>=2/3 else 'B',s,k,n,c)
    return K
if __name__=='__main__':
    R,C=train(load(glob.glob(O+'/paires/v*.txt')))
    K=key(C)
    with open(O+'/alignements.tsv','w') as f:
        for r in R:
            for x in r:f.write('\t'.join(map(str,x))+'\n')
    with open(O+'/cle.tsv','w') as f:
        f.write('groupe\tgrade\tvaleur\taccord\toccurrences\tautres\n')
        for g in sorted(K):
            q,s,k,n,c=K[g];f.write(f"{g}\t{q}\t{s or '(nul)'}\t{k}\t{n}\t{'; '.join(f'{a or chr(8709)}:{b}' for a,b in sorted(c.items(),key=lambda x:-x[1]) if a!=s)}\n")
    c=[g for l in open(O+'/cible_136-137_lecteur1.txt') if l[0] not in'#@' for g in l.replace('?','').split()]
    print('groupes',sum(len(r) for r in R),'cle',len(K),'A',sum(v[0]=='A' for v in K.values()))
    print('cible: vus',sum(g in K for g in c),'A',sum(g in K and K[g][0]=='A' for g in c),'/',len(c))
