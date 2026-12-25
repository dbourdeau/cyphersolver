# APRES la mesure v4 : alignement de f. 188 (page dépensée) pour compléter les codes. Pas une mesure.
from dec4 import *
def pp188():
    H=MS+'/holdout-f188/'
    N=[x for a,x in cipher_segments([(H+'E_f188r.txt','188r')]) if a=='N']
    T=txt('holdout-f188/CLAIR-f188v-v1.txt','188v').replace('conces- so','concesso')
    for a,b in SUBX: T=T.replace(a,b)
    a=T.index('se ne promovesse');b=T.index("nconveniente");c=T.index("riu");d=T.index('sebene');e=T.index(', e che sia assai');f=T.index("Circa l'inst")
    return [('188.%d'%i,n,p) for i,(n,p) in enumerate(zip(N,[T[:a],'i'+T[b:c],T[d:e],T[f:]]))]
SUBX=[("N[ostro] Sig[nore]",'Sua Santita'),(' et ',' e ')]
if __name__=='__main__':
    k=K()
    by=json.load(open('alignement-v4.json'))
    for L,d in by.items():
        for t,vs in d.items():
            for v,n in vs.items(): k.c[t][v]+=n
    for t,v in V.items():
        if t[0]!='1': k.c[t][v]+=3
    for n,c,p in pp188():
        P,E=nw(p); x,o=align(c,P,k); print('##',n); print(show(o,E))
