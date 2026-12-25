"""Mesures 1 à 3 du protocole. usage: mesure.py DOSSIER CORPUS"""
import sys,random;L=sys.argv[1];sys.path.insert(0,L+'/outils')
from contextes import *
from aligne import PP
from math import log
random.seed(1900);NT=2000
def charge(n): return {l.split('\t')[0]:norm(l.split('\t')[1]) if n!='G' else l.split('\t')[1].strip() for l in open(f'{L}/final/cle-{n}.tsv').read().strip().split('\n')[1:]}
KZ,KP,KG=map(charge,'ZPG');C,T,sd=prep(L)
def mel(K):
    g=list(K);v=[K[x] for x in g];random.shuffle(v);return dict(zip(g,v))
# 1. lot G
clair=norm(open(L+'/final/clair-15709.txt',encoding='utf-8').read())
cod=[t[1] for t in C['15709']]
def lcsal(K):
    s=[K.get(g) for g in cod];n,m=len(s),len(clair)
    D=[[0]*(m+1) for _ in range(n+1)]
    for i in range(n+1):
        for j in range(m+1):
            if i==0 or j==0:D[i][j]=-(i+j);continue
            e=0 if s[i-1] is None else (1 if s[i-1]==clair[j-1] else -1)
            D[i][j]=max(D[i-1][j-1]+e,D[i-1][j]-1,D[i][j-1]-1)
    i,j,ok=n,m,0
    while i and j:
        e=0 if s[i-1] is None else (1 if s[i-1]==clair[j-1] else -1)
        if D[i][j]==D[i-1][j-1]+e: ok+=(e==1);i-=1;j-=1
        elif D[i][j]==D[i-1][j]-1:i-=1
        else:j-=1
    cov=sum(x is not None for x in s);return ok/cov,ok,cov
r=lcsal(KG);w=sorted(lcsal(mel(KG))[0] for _ in range(NT))
print('G 15709 accord',round(r[0],3),r[1:],'groupes',len(cod),'lettres du clair',len(clair),'témoins max',round(w[-1],3),'médiane',round(w[NT//2],3));print(' ',''.join(KG.get(g,'?') for g in cod))
# 2. retrait d'une pièce
def loo(nom,ps,seed):
    V,A=apprend(C,T,ps,seed)
    paires={k:[(C[k][i][1],v) for i,v in A[k] if C[k][i][0]=='g' and C[k][i][1] and v] for k in ps}
    tot=ok=al=0;par={};cles={}
    for k in ps:
        c=defaultdict(Counter)
        for q in ps:
            if q!=k:
                for g,v in paires[q]:c[g][v]+=1
        cles[k]=cle(c);cv=[(g,v) for g,v in paires[k] if g in cles[k]];o=sum(cles[k][g]==v for g,v in cv);par[k]=(o,len(cv),sum(t[0]=='g' for t in C[k]));ok+=o;tot+=len(cv)
    w=[]
    for _ in range(NT):
        o=0
        for k in ps:
            m=mel(cles[k]);o+=sum(m.get(g)==v for g,v in paires[k])
        w.append(o/tot)
    print(nom,'retrait d\'une pièce',ok,'/',tot,round(ok/tot,3),'témoins max',round(max(w),3));print('  ',par)
loo('Z',Z,sd);loo('P',PP,KP)
com=set(KZ)&set(KP);print('Z/P valeurs communes',len(com),'égales',sum(KZ[g]==KP[g] for g in com),sorted(g for g in com if KZ[g]==KP[g]))
# 3. trigrammes
cor=norm(open(sys.argv[2],encoding='utf-8',errors='ignore').read());cor=re.sub('[0-9]','',cor)
tri=Counter(cor[i:i+3] for i in range(len(cor)-2));N=sum(tri.values())
def sc(toks,K):
    runs=[''];
    for t in toks:
        v=K.get(t[1]) if t[0]=='g' else None
        if v:runs[-1]+=v
        else:runs.append('')
    x=[log((tri[r[i:i+3]]+.1)/(N+.1*17576)) for r in runs for i in range(len(r)-2)]
    return sum(x)/len(x) if x else -99
for k,K in(('15106',KZ),('15125',KZ),('15989',KP),('15993',KP)):
    g=[t for t in C[k] if t[0]=='g'];s=sc(C[k],K);w=[sc(C[k],mel(K)) for _ in range(NT)]
    print(k,'couverts',sum(t[1] in K for t in g),'/',len(g),'score',round(s,3),'témoins max',round(max(w),3),'moy',round(sum(w)/NT,3),'au-dessus',sum(x>=s for x in w))
    print('  ',' '.join(f'«{t[1]}»' if t[0]=='c' else K.get(t[1],f'[{t[1]}]') for t in C[k]))
