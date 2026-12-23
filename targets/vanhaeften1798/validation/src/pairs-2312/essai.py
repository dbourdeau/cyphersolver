import sys,time; sys.path.insert(0,'.')
from hae import *
a='anciens/'
P={n:([f'{a}chiffre/CHIFFRE-{n}.txt'],[f'{a}clairs/CLAIR-{n}.txt']) for n in('N29','N30','N31','N32','N33')}
P['N34']=([a+'chiffre-ecart/CHIFFRE-N34.txt'],[a+'clairs/ECART/CLAIR-N34.txt'])
P['N26']=([a+'chiffre-n26/CHIFFRE-N26.txt','|',a+'chiffre-n27/CHIFFRE-N27-v2.txt'],[a+'clairs-n26/CLAIR-N26-complet.txt'])
T=load(a+'table-v3/TABLE-VH-v3.tsv')
for n,(g,c) in P.items():
    G=groups(g);C,B=clear(c);t=time.time();A,s=align(G,C,B,T)
    S=[x for x in A if T.get(x[0],('',''))[1]=='sure']
    print(n,len(G),len(C),round(s),'surs places',sum(x[3]!='free' for x in S),'/',len(S),round(time.time()-t,1),'s')
# essai a blanc de la regle : valeurs connues cachees, retrouvees ?
import random
r=random.Random(5); known=[g for g in T if T[g][1]=='sure']; hid=set(r.sample(sorted(known),150))
T0={g:x for g,x in T.items() if g not in hid and x[1] in('sure','null')}
pc={n:(groups(g),*clear(c)) for n,(g,c) in P.items()}
TN,log,pr=extend(pc,T0)
f=[g for g in hid if TN.get(g,('',''))[1]=='sure']; ok=[g for g in f if TN[g][0]==T[g][0]]
print('caches 150, reposes surs',len(f),'justes',len(ok)); print([(g,TN[g][0],T[g][0],log.get(g)) for g in f if g not in ok][:40])
