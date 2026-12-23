import sys; sys.path.insert(0,'.')
from appar import *
CL={'N22':['clair-a/N22.txt'],'N23':[a+'clairs-n23/CLAIR-N23.txt'],'N26':[a+'clairs-n26/CLAIR-N26-complet.txt'],'N27':[a+'clairs-n27/CLAIR-N27-complet.txt'],'N31':[a+'clairs/CLAIR-N31.txt']}
F={'v0084R':a+'chiffre-n26/CHIFFRE-N26.txt','v0087R-88L':a+'chiffre-n27/CHIFFRE-N27-v2.txt','v0090R':'copie-c2/v0090R.txt','v0090L':'copie-c2/v0090L.txt','v0091L':'copie-c2/v0091L.txt','v0093':t+'0093.txt'}
for f,p in F.items():
    G=groups([p])
    for n,c in CL.items():
        C,B=clear(c);A,s=align(G,C,B,S3);X=[x for x in A if S3.get(x[0],('',''))[1]=='sure']
        print(f,n,len(G),round(s),sum(x[3]!='free' for x in X),len(X),'span',A[0][1],A[-1][2],'/',len(C))
