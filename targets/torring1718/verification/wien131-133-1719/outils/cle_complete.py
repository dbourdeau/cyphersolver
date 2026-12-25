# cle_complete.py cle-publiee.tsv gloses-1719.tsv : C confirmee par la meme glose -> grade de la glose ; nombre nouveau -> grade de la glose ; rien d'autre ne change
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from commun import norm
P=[l.rstrip('\n').split('\t') for l in open(sys.argv[1])];G=[l.rstrip('\n').split('\t') for l in open(sys.argv[2])][1:]
K={p[0]:p for p in P[1:]};n=c=0
AFF={'uenir':'venir','deuant':'devant','iuge':'juge','plaiser':'plaisir','tente':'tenté','traite':'traité'}
for g in G:
    k=K.get(g[0]);src='gloss, Wien 132-133'
    if not k: K[g[0]]=[g[0],AFF.get(g[1],g[1]),g[2],g[3],src];n+=1
    elif k[2]=='C' and norm(k[1])==g[1]: K[g[0]]=[g[0],k[1],g[2],g[3],src+' (was C)'];c+=1
print('\t'.join(P[0]))
for x in sorted(K,key=int): print('\t'.join(K[x]))
print('nouveaux',n,'confirmes',c,file=sys.stderr)
