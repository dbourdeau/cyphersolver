import sys,random
sys.path.insert(0,'C:/Users/dbour/cypher-hunt500b')
from lang import lm
T=''.join(open(__file__.replace('kd.py','kct.txt')).read().split()); n=len(T); print(n)
def dec(order,k=10):
    q,r=divmod(n,k); cols={}; p=0
    for c in order:
        L=q+(1 if c<r else 0); cols[c]=T[p:p+L]; p+=L
    return ''.join(cols[i%k][i//k] for i in range(n))
o=[2,7,9,3,1,6,5,0,8,4]
P=dec(o); print(P.replace('X',' '))
m=lm.load('pl-modern')
def sc(s):
    t=''.join(' ' if c=='X' else (c.lower() if c.isalpha() else ' ') for c in s)
    return m.score(t)/len(t) if hasattr(m,'score') else None
print('true',sc(P))
random.seed(1); v=[]
for _ in range(2000):
    oo=o[:]; random.shuffle(oo); v.append(sc(dec(oo)))
v.sort(); print('shuffled max',v[-1],'median',v[1000], 'n>=true',sum(x>=sc(P) for x in v))
