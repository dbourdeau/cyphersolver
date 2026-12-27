import re,json;exec(open('outils/mesure.py').read().split("def jetons")[0])
A,B,C=[m.rd(f'../lecteurs/r4/{x}/final.tsv') for x in 'ABC']
n1=m.rd('../lecteurs/n1/interligne_n1.tsv')
P={**m.rd('clair_A_principal.tsv'),**m.rd('clair_C_principal.tsv')}
for k,v in n1.items():
    if k[0]=='B': P[k]=re.sub(r'(?i)uel\w*\W*(groot|gro|gr)?\W*(\[\.\.\.\])?\W*achtb','uw gro achtb',v)
N,L=m.apprend({**A,**B,**C},P)
for x in sorted(N,key=lambda x:-sum(N[x].values())): print(x,sum(N[x].values()),dict(N[x].most_common(6)))
# initiales de mots, tous mots de meme rang quand la ligne a le meme nombre de mots
from collections import Counter,defaultdict
I=defaultdict(Counter)
for k in P:
    a=m.chif({**A,**B,**C}[k]); b=m.clair(P[k])
    if len(a)==len(b):
        for u,v in zip(a,b): I[u[0]][v[0]]+=1
print('initiales c',I['c'],'e',I['e'],'g',I['g'],'b',I['b'],'5',I['5'])
