# EXPLORATOIRE, ecrit apres les resultats : ou se place le score de n123 parmi de vrais textes arabes chiffres, avec bruit de copie
import sys,random
D=__file__.rsplit('/',1)[0]; sys.path.insert(0,D)
import essai,lm
for M,n,m,vu in (('M0',258,35,-2.573),('M1',189,34,-2.496),('M2',194,55,-2.234)):
  for br in (0,.07,.15):
    rng=random.Random(7); X=[]
    for _ in range(60):
        t=essai.temoin(n,m,rng); al=sorted(set(t)); X.append(([x for x in t],[rng.choice(al) if rng.random()<br else x for x in t]))
    C=[essai.code(y) for _,y in X]; R=essai.solve([c[0] for c in C],40,400000); s=sorted(r[0] for r in R)
    ok=sum(sum(lm.AL[r[1][i]]==x[0] for i,x in zip(c[0],t))/n>=.6 for (t,_),c,r in zip(X,C,R))
    print(M,'bruit',br,'scores min/med/max',[round(s[i],2) for i in (0,30,59)],'textes notes <= n123 :',sum(x<=vu for x in s),'/60 ; cle retrouvee',ok,'/60',flush=True)
