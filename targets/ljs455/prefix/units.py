from collections import Counter
from prep import *
T=[l.split() for l in open('../transcription.txt') if l.strip()]
def units(t):
    o=[];i=0
    while i<len(t):
        if t[i]=='A' and i+1<len(t) and t[i+1]!='|': o.append('A'+t[i+1]);i+=2
        else: o.append(t[i]);i+=1
    return o
U=[(t[0],units(t[1:])) for t in T]
if __name__=='__main__':
    for h,u in U: print(h,' '.join(u))
    a=[x for h,u in U for x in u if x!='|']; c=Counter(a); n=len(a)
    print(n,len(c),'IoC',sum(v*(v-1) for v in c.values())/n/(n-1)); print(c.most_common(40))
    base=sorted({x.lstrip('A') or 'A' for x in a}); 
    print('sign bare/prefixed'); 
    for b in sorted(base,key=lambda b:-(c[b]+c['A'+b])): print(b,c[b],c['A'+b],end=' ; ')
    print()
    big=Counter(p for h,u in U for p in zip(u,u[1:])); print([(k,v) for k,v in big.most_common(25)])
    s=''.join(open(f'corpus/{x}.let',encoding='utf8').read()[:200000] for x in ['jaldaki','jawbari'])
    C=Counter(s);m=len(s);print('Arabic IoC',sum(v*v for v in C.values())/m/m)
