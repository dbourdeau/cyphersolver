import sys;sys.path.insert(0,sys.argv[1]+'/scripts')
from score import *
D=sys.argv[1];k=cle(D+'/entrees/key_depot.tsv');L=lexique(D+'/entrees/lexique_es_mesure.txt',4);M=max(map(len,L))
R=[l.rstrip('\n').split('\t') for l in open(D+'/transcriptions/retenue.tsv',encoding='utf-8')]
r=[x[2].split() for x in R if x[0] in('311','315')]
s=score(k,r,L,M);t=temoins(k,r,L,M);m=max(t)
n=sum(map(len,r));v=sum(g in k for x in r for g in x)
print('PRINCIPALE 311+315 : suites',len(r),'nombres',n,'avec valeur',v)
print('score %.4f ; meilleur temoin %.4f ; moyenne temoins %.4f ; ecart %.4f'%(s,m,sum(t)/len(t),s-m))
print('VERDICT','ATTEINT' if s>=.85 and s>=m+.30 else 'NON ATTEINT')
for q in('311','315','305'):
    z=[x[2].split() for x in R if x[0]==q];print('descriptif',q,'score %.4f'%score(k,z,L,M),'meilleur temoin %.4f'%max(temoins(k,z,L,M)))
