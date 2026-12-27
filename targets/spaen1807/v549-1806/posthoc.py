#!/usr/bin/env python3
# POST HOC (written after result.txt, not part of the protocol). Numbers without marks against the 1807 table,
# controls keep the digits of this page: hundreds, tens and units shuffled separately among groups of the same length.
import random,re,collections
A={re.match(r'\d+',l.split('\t')[0])[0] for l in open('../vienna_contribution/march/key.tsv') if l[0].isdigit()}
G=[re.match(r'\d+',t)[0] for l in open('groups.txt') if l.startswith('L') for t in l.split()[1:]]
H=sum(g in A for g in G); R=random.Random(549); r=[]
for i in range(10000):
    P=list(G)
    for n in (2,3):
        idx=[k for k,g in enumerate(G) if len(g)==n]
        cols=[[G[k][c] for k in idx] for c in range(n)]
        for c in cols: R.shuffle(c)
        for j,k in enumerate(idx): P[k]=''.join(c[j] for c in cols)
    r.append(sum(g in A for g in P))
print('bare numbers',len(A),'codes: H',H,'of',len(G),'| digit-shuffled mean %.2f max %d >=H %d of 10000'%(sum(r)/1e4,max(r),sum(x>=H for x in r)))
c=collections.Counter(g for g in G if g in A); print('distinct',len(c),c.most_common(8))
