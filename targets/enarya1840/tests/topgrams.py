import re,collections
def m(f): return {r.split('\t')[0]:'+'.join(p.split('/')[0] for p in r.rstrip('\n').split('\t')[1].split('+')) for r in open(f,encoding='utf8') if '\t' in r}
A=m('../signs_reader1.tsv');B=m('../signs_reader2.tsv');K=[k for k in A if A[k]!='?' and B[k]!='?'];L=[k.split('.')[0] for k in K]
for d in (1,-1):
  for k in (2,3):
    for nm,f in (('A',lambda x:A[x]),('B',lambda x:B[x]),('both',lambda x:A[x]+'|'+B[x])):
        c=collections.Counter(tuple(f(K[i+j]) for j in range(k)) for i in range(len(K)-k+1) if L[i]==L[i+k-1]);
        if d==1: print(k,nm,[(' '.join(g),n) for g,n in c.most_common(8)])
c=collections.Counter(L);print('lines',len(c),'signs',len(K))
# first and last sign of the line
for r,X in (('A',A),('B',B)):
    first=collections.Counter();last=collections.Counter();prev=None
    for i,k in enumerate(K):
        if i==0 or L[i]!=L[i-1]: first[X[k]]+=1
        if i==len(K)-1 or L[i]!=L[i+1]: last[X[k]]+=1
    print(r,'left end',first.most_common(6),'right end',last.most_common(6),'all',collections.Counter(X[k] for k in K).most_common(8))
