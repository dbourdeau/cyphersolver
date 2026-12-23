"""EXPLORATOIRE, apres coup : meme regle (valeur A dans l'ordre, a une ligne pres) mais meilleur appariement d'ensemble
au lieu du premier trouve. Usage : mesure_ordre.py dossier_L2 cle1.tsv ..."""
import sys,os,re,random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from mesure import cle,charge
from mesure_L2 import lignes,ARG
V='042 070 071 138 154 211'.split()
def meilleur(D,K):
    ok=n=0;pv=[]
    for G,T in D:
        off=[0]
        for t in T:off.append(off[-1]+len(t))
        X=''.join(T);F={0:0};m=0
        for i,r in enumerate(G):
            lo=off[max(0,i-1)];hi=off[min(len(T),i+2)]
            for g in r:
                if g not in K:continue
                m+=1;s=K[g];N=dict(F)
                for c,p in F.items():
                    j=X.find(s,max(p,lo),hi)
                    if j>=0 and j+len(s)<N.get(c+1,1<<30):N[c+1]=j+len(s)
                b=max(N);F={c:p for c,p in N.items() if c>b-25}
        ok+=max(F);n+=m;pv.append('%.3f'%(max(F)/m))
    return ok,n,pv
def L2():
    D=[]
    for v in V:
        r=lignes(v);D.append(([[x.strip('?~') for x in g] for _,_,g in r],[re.sub('[^a-z0-9]','',c) for _,c,_ in r]))
    return D
for f in ARG:
    K=cle(f)
    for nom,D in(('A',charge('A',V)),('B',charge('B',V)),('L2',L2())):
        ok,n,pv=meilleur(D,K);R=random.Random(1799);gs=list(K);u=[K[g] for g in gs];P=[]
        for _ in range(200):
            R.shuffle(u);a,b,_x=meilleur(D,dict(zip(gs,u)));P.append(a/b)
        print(os.path.basename(f),'clair',nom,ok,n,'%.3f'%(ok/n),'temoins 200 max %.3f moy %.3f'%(max(P),sum(P)/200),*pv,flush=True)
