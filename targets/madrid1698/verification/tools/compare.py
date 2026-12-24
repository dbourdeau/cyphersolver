import re,sys,difflib,collections
a=collections.defaultdict(list);pg=None
for l in open(sys.argv[1],encoding='utf-8'):
    if l[0]=='@':pg=l[1:3]
    elif l[0]!='#':
        for n,_ in re.findall(r'\{([^=}]*)=\s*([^}]*)\}',l):a[pg]+=n.replace('?','').split()
b=collections.defaultdict(list)
for l in open(sys.argv[2]):
    t=l.replace('?','').split();b[t[0]]+=t[1:]
N=M=0
for k,v in b.items():
    A=a[k[:2]];s=''
    sm=difflib.SequenceMatcher(None,A,v,autojunk=False)
    m=sum(x.size for x in sm.get_matching_blocks());N+=len(v);M+=m
    ops=[(o,A[i:j],v[p:q]) for o,i,j,p,q in sm.get_opcodes() if o!='equal' and p!=q]
    print(k,m,len(v),ops)
print('agree',M,N,round(M/N,4))
