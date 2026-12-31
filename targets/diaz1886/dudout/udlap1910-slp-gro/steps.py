"""After the measurement, exploratory. For every pair whose word has a number in the 1886 table, the difference number_1910 - number_1886.
usage: python3 -I -B steps.py pairs.tsv KEY_FROZEN.tsv values.tsv"""
import collections,random,sys,unicodedata
def norm(s):
    s=unicodedata.normalize('NFD',s.lower()); return ''.join(c for c in s if 'a'<=c<='z')
T=collections.defaultdict(dict)
def add(p,src):
    for l in open(p,encoding='utf-8'):
        c=l.rstrip('\n').split('\t')
        if c[0].isdigit(): T[norm(c[1])].setdefault(int(c[0]),src)
add(sys.argv[2],'frozen'); add(sys.argv[3],'later')
P=[l.rstrip('\n').split('\t') for l in open(sys.argv[1],encoding='utf-8')][1:]
B={'2790':'SLP','4976':'SLP','5087':'SLP','3887':'GRO'}
rows={}
for r in P:
    n=r[2].rstrip('?')
    if not n.isdigit() or r[3]=='?' : continue
    rows.setdefault((B[r[0]],int(n),r[3]),[]).append(r[0])
out=[];no=[]
for (b,n,w),f in sorted(rows.items()):
    c=T.get(norm(w))
    if not c: no.append((b,n,w)); continue
    # several numbers for one word (e.g. syllable and word): all are listed
    out.append((b,n,w,sorted((n-k,k,s) for k,s in c.items())))
print('governor\tnumber\tplain\tnumber_1886\tdifference\ttable')
for b,n,w,c in out:
    for d,k,s in c: print(b,n,w,k,d,s,sep='\t')
print('# no entry in the 1886 tables:',' '.join(f'{b}:{n}={w}' for b,n,w in no))
def common(o,b,m):
    """numbers explained when the m best constants are chosen after the fact"""
    c=collections.defaultdict(set)
    for g,n,w,x in o:
        if g==b:
            for d,_,_ in x: c[d].add(n)
    got=set();cs=[]
    for _ in range(m):
        if not c: break
        d=max(c,key=lambda q:(len(c[q]-got),-q)); cs.append((d,len(c[d]-got))); got|=c[d]
    return len(got),cs
R=random.Random(19101124)
for b,m in (('SLP',3),('GRO',3)):
    me=[x for x in out if x[0]==b]; real=common(out,b,m); w=[]
    for _ in range(200):
        cols=[x[3] for x in me]; nums=[x[1] for x in me]; R.shuffle(cols)
        w.append(common([(b,n,'',[(n-k,k,s) for _,k,s in c]) for n,c in zip(nums,cols)],b,m)[0])
    print('#',b,'pairs with an entry',len(me),'explained by',m,'constants',real,'best of 200 shuffles',max(w))
