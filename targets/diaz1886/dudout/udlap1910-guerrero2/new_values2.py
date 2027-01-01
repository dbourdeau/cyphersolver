"""After the measurement, exploratory. usage: python3 -I -B new_values2.py values_1910.tsv new_values_lot1.tsv KEY_FROZEN.tsv values_later.tsv pairs.tsv out.tsv
Lists the numbers absent from the 140 (24 of #5680 + 116 of lot 1), with their difference to the same word in the 1886 tables."""
import collections,sys,unicodedata
def norm(s): return ''.join(c for c in unicodedata.normalize('NFD',s.lower()) if 'a'<=c<='z')
def tsv(p): return [l.rstrip('\n').split('\t') for l in open(p,encoding='utf-8') if l.strip()]
v24,v116,key,later,pairs,out=sys.argv[1:]
old={a[1].rstrip('?'):norm(a[2]) for a in tsv(v24) if a[0]=='GRO'}; old.update({a[0]:norm(a[1]) for a in tsv(v116)[1:]})
K=collections.defaultdict(set); W={}
for p in (key,later):
    for a in tsv(p):
        if a[0].isdigit(): K[norm(a[1])].add(int(a[0])); W.setdefault(int(a[0]),a[1])
P=[a+['']*(8-len(a)) for a in tsv(pairs)[1:]]; U=collections.defaultdict(list)
for a in P:
    n=a[2].rstrip('?')
    if n.isdigit() and n not in old: U[n].append(a)
seen={a[2].rstrip('?') for a in P}
print('groups',len(P),'distinct numbers',len(seen),'already in the 140',len(seen&set(old)),'new, complete',len(U),'incomplete',sum('.' in n for n in seen))
C=collections.Counter()
with open(out,'w',encoding='utf-8') as f:
    print('number\tword\tseen\tsheets\tdoubtful_number\tword_source\tdifferences_to_1886\t1886_at_constant\tremark',file=f)
    for n in sorted(U):
        v=U[n]; w=v[0][5]; ds=sorted(int(n)-k for k in K.get(norm(w),())) if w else []
        for d in ds: C[d]+=1
        k=int(n)-(1706 if 1856<=int(n)<=2094 else 1835) if (1856<=int(n)<=2094 or 3170<=int(n)<=7891) else None
        print(n,w or '-',len(v),'+'.join(sorted({x[0] for x in v})),'yes' if any('?' in x[2] for x in v) else '',v[0][6],' '.join(f'{d}({int(n)-d})' for d in ds) or '-',f'{k}={W.get(k,"-")}' if k else 'outside',v[0][7],sep='\t',file=f)
        if len({norm(x[5]) for x in v})>1: print('two words',n,[x[5] for x in v])
print('differences, two or more:',[x for x in C.most_common() if x[1]>1])
A=sorted([(int(n),w) for n,w in old.items()]+[(int(n),norm(v[0][5])) for n,v in U.items() if v[0][5]])
for lo,hi in ((1856,2160),(2170,8000)):
    L=[x for x in A if lo<=x[0]<=hi]; print('order',lo,hi,len(L),'neighbours out of alphabetical order:',[(a,b) for a,b in zip(L,L[1:]) if a[1]>b[1]])
