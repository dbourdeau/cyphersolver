"""Rule of ADDENDUM-A.md for the fifth word. python3 fifth.py KEY"""
import sys, bisect
V=['lanfrteaos','lanprteaos','lamprtcaos','lanpteaos','lanfrtcaos']
K=[l.split('\t') for l in open(sys.argv[1],encoding='utf-8').read().splitlines()[1:]]
def d(a,b):
    p=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        q=[i]
        for j,y in enumerate(b,1): q.append(min(p[j]+1,q[-1]+1,p[j-1]+(x!=y)))
        p=q
    return p[-1]
D=sorted((min(d(v,k[0]) for v in V),k) for k in K)
m=D[0][0]; print('smallest distance',m)
for x in D[:6]: print('  ',x)
C=sorted(k[0] for k in K); I={k[0]:k for k in K}; i=bisect.bisect(C,V[0])
print('neighbours'); [print('  ',I[c]) for c in C[max(0,i-4):i+4]]
for n in range(1,7): print('share of key words with another entry within',n,round(sum(any(a!=b and d(a,b)<=n for b in C) for a in C)/len(C),3))
print('four published words in key:',[(w,I.get(w)) for w in('equissimo','proscrever','alcovitar','acarreto')])
for w in('equissimo','acarreto'):
    i=bisect.bisect(C,w); print(w,'between',I[C[i-1]],I[C[i]] if i<len(C) else None)
