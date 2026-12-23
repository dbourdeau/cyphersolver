import sys,random,json
sys.path.insert(0,sys.argv[1]+'/outils')
from lib import *
D=sys.argv[1]
K=cle(D+'/gel/key_1908.tsv'); C,G=chiffre(D+'/copieA/chiffre.txt'); T=clair(D+'/copieA/clair.txt'); L=listes(D+'/copieA/listes.tsv')
for p in L: T[p]=' '.join(v for _,_,v in L[p])
code=[c for c,(v,k) in K.items() if 'plain' not in k and v]
EXCL={'16','50'}
P=[p for p in C if p in T and p not in EXCL]
tk={p:mots(T[p]) for p in P}
tot=sum(len(C[p]) for p in P)
cache={}
def pos(p,val):
    q=(p,val)
    if q not in cache: cache[q]=[(j,j+len(val)) for j in positions(val,tk[p])]
    return cache[q]
S=set(code); items={p:[w for w in C[p] if w in S] for p in P}
def score(M,tous):
    r={}
    for p in P:
        seq=[]
        for w in items[p]:
            vs=M[w] if tous else M[w][:1]
            sp=[]
            for v in vs: sp+=pos(p,v)
            seq.append(sp)
        r[p]=aligne(seq,len(tk[p]))
    return r
M={c:K[c][0] for c in code}
n=sum(len(items[p]) for p in P)
r1=score(M,False); r2=score(M,True)
rnd=random.Random(1904); w1=[];w2=[]
vals=[M[c] for c in code]
for i in range(2000):
    s=vals[:]; rnd.shuffle(s); X=dict(zip(code,s))
    w1.append(sum(score(X,False).values())/n)
    if i<200: w2.append(sum(score(X,True).values())/n)
out=dict(pieces=P,mots=tot,couverts=n,principal=sum(r1.values()),principal_part=round(sum(r1.values())/n,4),toutes_valeurs=sum(r2.values()),toutes_part=round(sum(r2.values())/n,4),temoins=len(w1),meilleur_temoin=round(max(w1),4),moyenne_temoins=round(sum(w1)/len(w1),4),meilleur_temoin_toutes_200=round(max(w2),4),par_piece={p:[len(C[p]),len(items[p]),r1[p],r2[p]] for p in P})
json.dump(out,open(D+'/final/mesure1.json','x'),indent=1,ensure_ascii=False); print(json.dumps(out,ensure_ascii=False))
