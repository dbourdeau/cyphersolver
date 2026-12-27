# cle tiree d'une paire copie/clair par alignement (EM dur), sans valeur donnee a la main
import re,math,json,sys
from collections import Counter,defaultdict
def rd(f): return dict(l.rstrip('\n').split('\t',1) for l in open(f) if '\t' in l)
def chif(s):
    s=re.sub(r'\[\d+\]\??',' ',s); s=re.sub(r"[?/.,:;()='#&]",'',s).lower()
    return [w for w in s.split() if not w.isdigit()]
def clair(s):
    s=re.sub(r'[^a-z ]','',re.sub(r'\d+',' ',s.lower()).replace('ij','y').replace('j','j'))
    return s.split()
def dp(c,p,sc,gap=-3.0):
    n,m=len(c),len(p); D=[[0]*(m+1) for _ in range(n+1)];B={}
    for i in range(n+1):
        for j in range(m+1):
            if i==j==0: continue
            o=[]
            if i and j: o.append((D[i-1][j-1]+sc(c[i-1],p[j-1]),'d'))
            if i: o.append((D[i-1][j]+gap,'u'))
            if j: o.append((D[i][j-1]+gap,'l'))
            D[i][j],B[i,j]=max(o)
    i,j=n,m;r=[]
    while i or j:
        b=B[i,j]
        if b=='d': i-=1;j-=1;r.append((c[i],p[j]))
        elif b=='u': i-=1;r.append((c[i],None))
        else: j-=1;r.append((None,p[j]))
    return r[::-1]
def apprend(C,P,it=30):
    lignes=[(list(''.join(chif(C[k]))),list(''.join(clair(P[k])))) for k in sorted(P) if k in C]
    N=defaultdict(Counter)
    for c,p in lignes:            # depart : position relative
        for i,x in enumerate(c):
            for d in (-2,-1,0,1,2):
                j=round(i*len(p)/max(1,len(c)))+d
                if 0<=j<len(p): N[x][p[j]]+=1/(1+abs(d))
    for t in range(it):
        q=Counter(y for _,p in lignes for y in p);T=sum(q.values())
        S={x:sum(v.values()) for x,v in N.items()}
        def sc(x,y): return math.log((N[x][y]+0.3*q[y]/T*5)/(S[x]+1.5)/(q[y]/T))
        M=defaultdict(Counter)
        for c,p in lignes:
            for x,y in dp(c,p,sc,-2.0):
                if x and y: M[x][y]+=1
                elif x: M[x]['-']+=0
        N=M
    return N,lignes
if __name__=='__main__':
    C,P=rd(sys.argv[1]),rd(sys.argv[2]); N,L=apprend(C,P)
    for x in sorted(N,key=lambda x:-sum(N[x].values())): print(x,sum(N[x].values()),dict(N[x].most_common(5)))
    cle={x:v.most_common(1)[0][0] for x,v in N.items() if v}
    ok=sum(N[x][cle[x]] for x in cle);print('ajuste',ok,sum(sum(v.values()) for v in N.values()),'signes',sum(len(c) for c,_ in L),'clair',sum(len(p) for _,p in L))
    if len(sys.argv)>3: json.dump({'cle':cle,'effectifs':{x:dict(v) for x,v in N.items()}},open(sys.argv[3],'x'),indent=1,sort_keys=True)
