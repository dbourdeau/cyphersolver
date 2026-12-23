# usage: score.py learn | test ; clear text file per part
import sys,random
from learn import norm,groups
key={}
for l in open('key_src.txt'):
    for p in l.split():
        k,v=p.split('=',1); key[k]=norm(v) if v!='VMd' else '*'
def lev(a,b):
    p=list(range(len(b)+1))
    for i,c in enumerate(a,1):
        q=[i]
        for j,d in enumerate(b,1): q.append(min(p[j]+1,q[-1]+1,p[j-1]+(c!=d)))
        p=q
    return p[-1]
part=sys.argv[1]
A,B,F=((1,1),(2,25),'clear_learn.txt') if part=='learn' else ((3,1),(4,7),'clear_test.txt')
g=[x for x in groups(A,B) if x!='|']
t=norm(''.join(l for l in open(F) if l[0]!='#'))
def sim(k):
    d=''.join(k.get(x,'') for x in g)
    import re; d=re.sub(r'(.)\1+',r'\1',d); return 1-lev(d,t)/max(len(d),len(t))
cov=sum(x in key for x in g)/len(g); s=sim(key)
random.seed(20261223); ks=list(key); sh=[]
for _ in range(200):
    v=[key[k] for k in ks]; random.shuffle(v); sh.append(sim(dict(zip(ks,v))))
print(part,'groups',len(g),'coverage %.3f similarity %.3f best shuffled %.3f'%(cov,s,max(sh)))
if part=='test': print('PASS' if cov>=.70 and s>=.60 and s>=max(sh)+.20 else 'FAIL')
