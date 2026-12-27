"""Sign counts, index of coincidence and repeated bigrams of the Stockholm bowl against 10,000 shuffles within lines. python bowl_stats.py [file]"""
import sys,os,random
from collections import Counter
f=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(__file__),'bowl_stockholm.txt')
L=[l.split()[1:] for l in open(f,encoding='utf-8') if l[0].isdigit()]
s=[x for l in L for x in l]; c=Counter(x for x in s if x!='?'); n=sum(c.values())
print('signs',len(s),'read',n,'classes',len(c),dict(c.most_common())); print('IC %.4f'%(sum(v*(v-1) for v in c.values())/n/(n-1)))
def rep(L,k):
    g=Counter(tuple(l[i:i+k]) for l in L for i in range(len(l)-k+1) if '?' not in l[i:i+k]); return sum(v-1 for v in g.values() if v>1),g
random.seed(3)
for k in (2,3,4):
    r,g=rep(L,k); X=[]
    for _ in range(10000):
        M=[l[:] for l in L]; [random.shuffle(l) for l in M]; X.append(rep(M,k)[0])
    print(k,'-grams repeated',r,'shuffled mean %.1f'%(sum(X)/1e4),'p(>=) %.3f'%(sum(x>=r for x in X)/1e4),'p(<=) %.3f'%(sum(x<=r for x in X)/1e4),[''.join(a)+str(v) for a,v in g.most_common(6) if v>1])
