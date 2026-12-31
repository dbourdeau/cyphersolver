"""Exploratory. New Guerrero numbers against the 1886 table: how many follow the fewest constants, against 200 shuffles; and alphabetical order.
usage: python3 -I -B steps_new.py new_values.tsv"""
import collections,random,re,sys,unicodedata
def norm(s): return ''.join(c for c in unicodedata.normalize('NFD',s.lower()) if 'a'<=c<='z' or c==' ')
R=[l.rstrip('\n').split('\t') for l in open(sys.argv[1],encoding='utf-8')][1:]
E=[(int(r[0]),[int(k) for k in re.findall(r'\((\d+)\)',r[5])]) for r in R]; E=[e for e in E if e[1]]
def common(p,m):
    c=collections.defaultdict(set)
    for n,ks in p:
        for k in ks: c[n-k].add(n)
    got=set();o=[]
    for _ in range(m):
        d=max(c,key=lambda q:(len(c[q]-got),-q)); o.append((d,len(c[d]-got))); got|=c[d]
    return len(got),o
r=random.Random(19101119)
print('new numbers',len(R),'with an entry in the 1886 tables',len(E))
for m in (2,3,4):
    w=[]
    for _ in range(200):
        k=[e[1] for e in E]; r.shuffle(k); w.append(common([(e[0],x) for e,x in zip(E,k)],m)[0])
    print(m,'constants',*common(E,m),'best of 200 shuffles',max(w))
# published bands of #5680, applied as they stand
B=((1856,2068,1706),(2151,2157,1716),(7272,7891,1835)); I=[(n,k) for n,k in E if any(a<=n<=b for a,b,_ in B)]
ok=[n for n,k in I if any(a<=n<=b and n-d in k for a,b,d in B)]; print('new numbers inside the published bands',len(I),'agree',len(ok),[n for n,_ in I if n not in ok])
for lo,hi in ((1856,2160),(2170,8000)):
    L=[(int(x[0]),norm(x[1])) for x in R if lo<=int(x[0])<=hi]; print('order',lo,hi,len(L),'neighbours out of alphabetical order:',[(a,b) for a,b in zip(L,L[1:]) if a[1]>b[1]])
