# mesure unique du protocole. usage : mesure.py table suite clair
import sys,random,collections,re
T={l.split('\t')[0]:l.split('\t')[1].split('|') for l in open(sys.argv[1]).read().split('\n')[1:] if l}
C=[l.split('\t')[1].strip() for l in open(sys.argv[2]) if l.strip()]
X=re.sub('[^a-z]','',open(sys.argv[3]).read().replace('j','i').replace('v','u'))
C=[c for c in C]; n=len(X); NEG=-10**9
def dp(T,trace=False):
    D=[0]+[NEG]*n; B=[]
    for c in C:
        E=[NEG]*(n+1); b=[None]*(n+1)
        dq=collections.deque()
        for j in range(n+1):
            while dq and D[dq[-1]]<=D[j]: dq.pop()
            dq.append(j)
            while dq[0]<j-14: dq.popleft()
            if D[dq[0]]>=0: E[j]=D[dq[0]]; b[j]=(dq[0],None)
        for v in T.get(c,()):
            L=len(v); i=X.find(v)
            while i>=0:
                if D[i]>=0 and D[i]+L>E[i+L]: E[i+L]=D[i]+L; b[i+L]=(i,v)
                i=X.find(v,i+1)
        D=E; B.append(b)
    if not trace: return D[n]
    out=[];j=n
    for c,b in zip(reversed(C),reversed(B)): i,v=b[j]; out.append((c,X[i:j],v)); j=i
    return D[n],out[::-1]
def base(T,out=None):
    # variantes : la longueur comptee est celle retenue, sinon la premiere valeur de la liste
    if out is None: return sum(len(T[c][0]) for c in C if c in T)
    return sum(len(v) if v else len(T[c][0]) for c,_,v in out if c in T)
def acc(T):
    g,o=dp(T,True); return g/max(1,base(T,o)),g,o
a,g,o=acc(T); known=[c for c in C if c in T]
print('nombres',len(C),'connus',len(known),'distincts',len(set(known)),'lettres du clair',n)
print('accord %.4f = %d/%d ; nombres connus justes %d/%d ; lettres couvertes %.3f'%(a,g,base(T,o),sum(1 for c,_,v in o if v),len(known),g/n))
random.seed(20261225); K=sorted(T); r1=[];r2=[]
for _ in range(1000):
    V=[T[k] for k in K]; random.shuffle(V); r1.append(acc(dict(zip(K,V)))[0])
G=collections.defaultdict(list)
for k in K: G[len(T[k][0])].append(k)
for _ in range(1000):
    t={}
    for L in sorted(G):
        V=[T[k] for k in G[L]]; random.shuffle(V); t.update(zip(G[L],V))
    r2.append(acc(t)[0])
m=max(r1+r2)
print('temoins melange libre max %.4f moyenne %.4f ; meme longueur max %.4f moyenne %.4f'%(max(r1),sum(r1)/1000,max(r2),sum(r2)/1000))
print('REUSSITE' if a>=.85 and a>=m+.30 and len(known)>=40 else 'ECHEC')
with open(sys.argv[4],'w') as f:
    for c,x,v in o: f.write(f"{c}\t{x}\t{'|'.join(T.get(c,[]))}\t{'juste' if v else 'faux' if c in T else 'inconnu'}\n")
