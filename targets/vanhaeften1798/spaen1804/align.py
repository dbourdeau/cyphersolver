import sys,random,re
import os
W=os.path.dirname(os.path.abspath(__file__))+'/'
sys.path.insert(0,W+'../validation/src/pairs-2312')
import hae
MAP={'v':'','+':'-','o':'"','#':'+',':':'°'}
T=hae.load(W+'../validation/src/pairs-2312/TABLE-v5.tsv')
seq=[]
for l in open(W+'groups.txt'):
    t=l.split()
    if t[0].startswith('432'): seq+=[(t[0]+'.'+str(i),g) for i,g in enumerate(t[1:],1)]
end=[k for k,_ in seq].index('432.L13.2')+1
G=[(g[:-1]+MAP[g[-1]]) if g!='?' else 'hole' for _,g in seq[:end]]
raw=re.sub(r'-\n','',open(W+'clear_0432_a.txt').read().split('1804\n',2)[2])
C='';B=set()
for w in re.split(r"[\s.,;:-]+",raw):
    n=hae.norm(w)
    if n: B.add(len(C)); C+=n
B.add(len(C))
def share(T):
    A,_=hae.align(G,C,B,T); s=[a for a in A if T.get(a[0],('',''))[1]=='sure' and T[a[0]][0]]
    return sum(a[3]=='match' for a in s),len(s),A
m,n,A=share(T); print('sure values in place',m,'of',n,'groups',end)
rnd=random.Random(1804); ks=[k for k in T if T[k][1]=='sure']; vs=[T[k] for k in ks]; q=[]
for _ in range(200):
    rnd.shuffle(vs); U=dict(T); U.update(zip(ks,vs)); q.append(share(U)[0])
print('permuted max',max(q),'mean',sum(q)/200)
X,log,prop=hae.extend({'SP8':(G,C,B)},T)
A,_=hae.align(G,C,B,X)
print('start in clear at letter',A[0][1],'of',len(C))
for (k,g),(c,i,j,e) in zip(seq,A):
    o=T.get(c,('','-')); x=X.get(c,('','-'))
    print(k,g,c,C[i:j],e,'v5:',o[0],o[1],'new:' if o!=x else '',(x[0]+' '+x[1]+' '+log.get(c,'')) if o!=x else '',sep='\t')
