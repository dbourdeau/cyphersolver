"""Does LB 892 behave like writing? python stats.py. Tests against within-line and whole-text shuffles, with real texts as controls."""
import collections,random,sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
L={k:v for k,v in (l.split() for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'signs.txt'),encoding='utf-8') if l[0]!='#')}
AB=[v for k,v in L.items() if k[0] in 'AB']; M=[v for k,v in L.items() if k[0]=='M']
def ioc(T):
    c=collections.Counter(x for t in T for x in t if x!='?');n=sum(c.values());return sum(v*(v-1) for v in c.values())/n/(n-1),n,len(c)
def grams(T,n):
    c=collections.Counter()
    for t in T:
        for i in range(len(t)-n+1):
            if '?' not in t[i:i+n]: c[t[i:i+n]]+=1
    return c
def rep(T,n): return sum(v-1 for v in grams(T,n).values())
def cross(a,b,n):
    x,y=grams(a,n),grams(b,n);return sum(v*y[k] for k,v in x.items())   # matching pairs of places, not kinds: kinds alone fall in real text too
def shuf(T,r):
    s=[x for t in T for x in t if x!='?'];r.shuffle(s);it=iter(s);return [''.join(x if x=='?' else next(it) for x in t) for t in T]
def p(f,obs,N=5000):
    r=random.Random(1);v=[f(r) for _ in range(N)];return sum(v)/N,(sum(x>=obs for x in v)+1)/(N+1)
if __name__=='__main__':
    for n,T in (('LB 892',AB),('Munich A',M),('both',AB+M)):
        i,k,s=ioc(T);print(f'{n}: {k} clear signs, {s} kinds, IoC {i:.4f}, IoC x kinds {i*s:.2f}',collections.Counter(''.join(T).replace('?','')).most_common(9))
        for g in (2,3,4):
            o=rep(T,g);m,q=p(lambda r:rep(shuf(T,r),g),o);print(f'  repeated {g}-grams {o}, shuffled mean {m:.2f}, p={q:.4f}',[x for x,c in grams(T,g).items() if c>1 and g>2])
        o=sum(a==b!='?' for t in T for a,b in zip(t,t[1:]));m,q=p(lambda r:sum(a==b!='?' for t in shuf(T,r) for a,b in zip(t,t[1:])),o);print(f'  doubled signs {o}, shuffled {m:.2f}, p(>=)={q:.4f}')
    for g in (2,3):
        o=cross(AB,M,g);m,q=p(lambda r:cross(shuf(AB,r),shuf(M,r),g),o);print(f'shared {g}-grams LB 892 / Munich {o}, shuffled {m:.2f}, p={q:.4f}',sorted(set(grams(AB,g))&set(grams(M,g))) if g>2 else '')
    # copying from the line above: same sign within 1 place in the next line
    def vert(T): return sum(1 for a,b in zip(T,T[1:]) for i,x in enumerate(b) if x!='?' and x in a[max(0,i-1):i+2])
    for n,T in (('A',AB[:8]),('B',AB[8:]),('Munich',M)):
        def lineperm(r): t=T[:];r.shuffle(t);return vert(t)
        o=vert(T);m,q=p(lambda r:vert(shuf(T,r)),o);m2,q2=p(lineperm,o);print(f'sign repeated from line above, {n}: {o}; shuffled signs {m:.2f} p={q:.3f}; shuffled lines {m2:.2f} p={q2:.3f}')
    a,b=set(''.join(AB))-{'?'},set(''.join(M))-{'?'};print('only LB 892',a-b,'only Munich',b-a,'shared',len(a&b))
