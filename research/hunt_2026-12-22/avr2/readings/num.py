import re,collections
L=[re.sub(r'\s','',l) for l in open('n3284.txt')]
G=[]
for l in L:
    assert len(l)%2==0,(l,len(l)); G.append([int(l[i:i+2]) for i in range(0,len(l),2)])
X=[x for g in G for x in g]
if __name__=='__main__':
    print([len(g) for g in G]); print(len(X))
    c=collections.Counter(X)
    for a in range(1,10): print(a,[c[a*10+b] for b in range(10)])
    n=len(X); print('IC',sum(v*(v-1) for v in c.values())/n/(n-1))
    Y=[x for x in X if 17<=x<=57]
    for p in range(1,16):
        s=0
        for j in range(p):
            z=collections.Counter(Y[j::p]); m=sum(z.values()); s+=sum(v*(v-1) for v in z.values())/m/(m-1)
        print(p,round(s/p,4),end=' ')
    K=[int(x) for x in '12 15 34 85 25 46 40 36 70 29 35 39 39 42 89 97 18 45 41 29 22 26 41 27 31 15 25 17 26 21 28 26 53 55 37 43 42 62 53 17 24 40 35 42 25 27 38 26 54 57 63 21 28 49 36 46 51 53 40 46 23 43 37 44 25 35 29 35 17 51 99 43 25 44 15 25 23 26 66 35 26 76 42 19 33 25 26 21 28 42 48 13 42 31 53 50 41 28 81 24 29 12 52 62 73 51 54 55 12 15 16 12 10'.split()]
    c=collections.Counter(K); print()
    for a in range(1,10): print(a,[c[a*10+b] for b in range(10)])
