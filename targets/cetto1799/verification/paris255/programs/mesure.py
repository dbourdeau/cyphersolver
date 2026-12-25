"""Mesure du protocole. Usage : mesure.py cle.tsv vues..."""
import re,random,sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from apprendre import norm
from accord import lire
def cle(f):
    A={}
    for l in open(f,encoding='utf8'):
        p=l.rstrip('\n').split('\t')
        if len(p)>2 and p[1]=='A' and p[2]!='(nul)':A[p[0]]=p[2]
    return A
def charge(L,vs):
    D=[]
    for v in vs:
        r=lire(L,v)
        D.append(([[x.strip('?~') for x in g] for _,_,g in r],[re.sub('[^a-z0-9]','',norm(re.sub(r'\[.*?\]','',c))) for _,c,_ in r]))
    return D
def score(D,K,det=None):
    ok=n=0
    for G,T in D:
        off=[0]
        for t in T:off.append(off[-1]+len(t))
        X=''.join(T);ptr=0
        for i,r in enumerate(G):
            lo=off[max(0,i-1)];hi=off[min(len(T),i+2)]
            for g in r:
                if g not in K:continue
                n+=1;j=X.find(K[g],max(ptr,lo),hi)
                if j>=0:ok+=1;ptr=j+len(K[g])
                elif det is not None:det.append((g,K[g]))
    return ok,n
if __name__=='__main__':
    K=cle(sys.argv[1]);vs=sys.argv[2:]
    for L in 'AB':
        D=charge(L,vs);det=[];ok,n=score(D,K,det);R=random.Random(1799);gs=list(K);v=[K[g] for g in gs];P=[]
        for _ in range(200):
            R.shuffle(v);a,b=score(D,dict(zip(gs,v)));P.append(a/b if b else 0)
        tot=sum(len(r) for G,_ in D for r in G)
        print('lecteur',L,'groupes',tot,'A',n,'trouvés',ok,'%.3f'%(ok/n if n else 0),'témoins 200 max %.3f moy %.3f'%(max(P),sum(P)/200))
        for w in vs:
            a,b=score(charge(L,[w]),K);print('   ',w,a,b,'%.3f'%(a/b if b else 0))
        if L=='A':print('  échecs',det[:60])
