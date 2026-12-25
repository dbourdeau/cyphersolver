import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from accord import lire,D
def L(f):
    K={}
    for l in open(f,encoding='utf8'):
        p=l.rstrip('\n').split('\t')
        if len(p)>4 and p[0].isdigit():K[p[0]]=p[1:4]+[p[4]]+[p[5] if len(p)>5 else '']
    return K
N=L(D+'/key_1797.tsv');O=L(D+'/../../key_2.tsv')
c=[g for g in N if g in O and N[g][0]=='A'==O[g][0]]
eq=[g for g in c if N[g][1]==O[g][1]]
pr=[g for g in c if g not in eq and (N[g][1] in O[g][1] or O[g][1] in N[g][1])]
print('A communs',len(c),'identiques',len(eq),'incluses',len(pr),'autres',[(g,N[g][1],O[g][1]) for g in c if g not in eq and g not in pr])
for v in('090','091'):
    for (p,_,g),(_,_,h) in zip(lire('A',v),lire('B',v)):
        for x,y in zip(g,h):
            k=x.strip('?');print(p,x if x==y else x+'/'+y,'|',*N.get(k,['-']),'|',*O.get(k,['-']))
