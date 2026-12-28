"""test2.py A.txt B.txt clear.txt key_frozen.tsv : test.py of 23 Dec 2026 run on two blocks of 1410,69-70 (see PROTOCOL.md).
Changes: the letter is cut in two where it passes into plain Spanish; R4c = tilde on 30, 33, 35, 36 kept apart from R4a."""
import sys,re,random,unicodedata,difflib
from decode import load,tok,lines
def norm(s):
    s=unicodedata.normalize('NFD',s.lower().replace('ç','z')); s=re.sub('[^a-z]','',s)
    return s.replace('v','u').replace('j','i').replace('y','i')
k=load(sys.argv[4])
C=' '.join(l.split('\t')[1].strip() for l in open(sys.argv[3],encoding='utf-8') if not l.startswith('#'))
def cut(a,b): i=C.index(a); return norm(C[i:C.index(b,i)+len(b)])
CLEAR=[cut('çerca de que andemos','a todos de su mano'),cut('y nos escriue se halla','encomienda su diligençia')]; clear=''.join(CLEAR)
def signs(f):
    P=[[],[]]; b=0
    for a,t in lines(f):
        t=' '.join(t)
        if 'correo va despachado' in t: b=1
        P[b]+=[x for x in re.sub(r'\[[^]]*\]','',t).split() if x not in('/','/?','~')]
    return P
def rule(t):
    m=re.match(r"^(\.?)(\d+)([+.@e|]?)([\^_v'%²†=¨]*)",t)
    if not m: return None
    d,n,mk,s=m.groups()
    if '²' in s: return 'R1'
    if n=='2' and mk: return 'R2'
    if d and n=='7': return 'R3'
    if '=' in s and n in('30','31','33','35','36'): return 'R4b'
    if '¨' in s and n=='15': return 'R5'
    if '%' in s: return 'R4c' if n in('30','33','35','36') else 'R4a'
def ed(a,b):
    p=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        q=[i]
        for j,y in enumerate(b,1): q.append(min(p[j]+1,q[-1]+1,p[j-1]+(x!=y)))
        p=q
    return p[-1]
INF=9e9
def run(f):
    r=[block(T,c) for T,c in zip(signs(f),CLEAR)]
    return r[0][0]+r[1][0],r[0][1]+r[1][1],(r[0][2]+r[1][2])/(r[0][4]+r[1][4]),r[0][3]+r[1][3]
def block(T,clear):
    N=len(T); L=len(clear); memo={}
    E=[]
    for x in T:
        y=tok(x,k,False); E.append(('W',12) if y.startswith('[') else ('W',4) if '?' in y or rule(x) else ('S',norm(y)))
    def cost(e,j,m):
        if j+m>L: return INF
        if e[0]=='W': return .1*m if m<=e[1] else INF
        key=(e[1],clear[j:j+m])
        if key not in memo: memo[key]=ed(*key)
        return memo[key]
    M=lambda e: e[1]+1 if e[0]=='W' else len(e[1])+3
    F=[[0]*(L+1)]
    for i in range(N):
        r=[INF]*(L+1)
        for j in range(L+1):
            if F[i][j]<INF:
                for m in range(min(M(E[i]),L-j+1)): r[j+m]=min(r[j+m],F[i][j]+cost(E[i],j,m))
        F.append(r)
    B=[None]*N+[[0]*(L+1)]
    for i in range(N-1,-1,-1): B[i]=[min(cost(E[i],j,m)+B[i+1][j+m] for m in range(min(M(E[i]),L-j+1))) for j in range(L+1)]
    def slot(i):
        b=min((F[i][j]+.1*m+B[i+1][j+m],m,j) for j in range(L+1) for m in range(min(5,L-j+1))); return clear[b[2]:b[2]+b[1]],clear[max(0,b[2]-6):b[2]]+'|'+clear[b[2]+b[1]:b[2]+b[1]+6]
    S=[slot(i) for i in range(N)]; hard=sum(len(e[1]) for e in E if e[0]=='S'); 
    return T,S,F[N][L],E,hard
rnd=random.Random(1577); R=[run(sys.argv[1]),run(sys.argv[2])]
print('signs',len(R[0][0]),len(R[1][0]),'clear letters',len(clear),'distance A %.3f B %.3f'%(R[0][2],R[1][2]))
sm=difflib.SequenceMatcher(None,R[0][0],R[1][0],False); eq=[(a+x,b+x) for a,b,n in sm.get_matching_blocks() for x in range(n)]
print('agreement %.3f'%(len(eq)/max(len(R[0][0]),len(R[1][0]))),'valid' if max(R[0][2],R[1][2])<=.35 else 'TEST VOID')
common={a for a,_ in eq}; cb={b for _,b in eq}
for r in('R1','R2','R3','R4a','R4b','R4c','R5'):
    for name,(T,S,_,E),keep in(('both',R[0],common),('A only',R[0],range(10**6)),('B only',R[1],range(10**6))):
        occ=[i for i,x in enumerate(T) if rule(x)==r and i in keep]; ok=[]
        for i in occ:
            w=norm(tok(T[i],k,True)); ok.append(S[i][0]==w)
            if name=='both' or (name=='B only' and i not in cb) or (name=='A only' and i not in common): print('  ',r,name,T[i],'rule',repr(w),'clear',repr(S[i][0]),S[i][1],'OK' if ok[-1] else 'NO')
        n=len(occ); rate=sum(ok)/n if n else 0; best=0
        if name=='both':
            pool=[i for i,e in enumerate(E) if e[0]=='S']
            for _ in range(200):
                if n: best=max(best,sum(S[p][0]==norm(tok(T[i],k,True)) for p,i in zip(rnd.sample(pool,n),occ))/n)
            v='NOT TESTABLE' if n<3 else 'PASSES' if rate>=.8 and rate>best else 'FAILS'
            print(r,'BOTH %d/%d best of 200 draws %.2f => %s'%(sum(ok),n,best,v))
        else: print(r,name,'%d/%d'%(sum(ok),n))
