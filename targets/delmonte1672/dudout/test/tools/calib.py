# Étalonnage : couverture (mots >=4 lettres) de fragments d'italien en clair (3-12 mots consécutifs pris dans la fin du corpus de nonciatures), et des mêmes fragments aux lettres mélangées.
import sys,random
def norm(s): return s.lower().replace('v','u').replace('j','i').replace('y','i')
lex={norm(w.strip()) for w in open(sys.argv[1]) if len(w.strip())>=4}
words=open(sys.argv[2]).read().split()[-20000:]
rnd=random.Random(7)
def cov(texts):
    tot=c=0
    for t in texts:
        t=norm(t);n=len(t);tot+=n;b=[0]*(n+1)
        for i in range(1,n+1):
            b[i]=b[i-1]
            for L in range(4,16):
                if i>=L and t[i-L:i] in lex: b[i]=max(b[i],b[i-L]+L)
        c+=b[n]
    return c/tot
fr=[]
for _ in range(29):
    i=rnd.randrange(len(words)-12); k=rnd.randint(2,8); fr.append(''.join(words[i:i+k]))
sh=[''.join(rnd.sample(f,len(f))) for f in fr]
print('clair',round(cov(fr),4),'melange',round(cov(sh),4),'n',sum(map(len,fr)))
