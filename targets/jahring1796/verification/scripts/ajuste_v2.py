import sys,random,itertools; sys.path.insert(0,sys.argv[1]+'/scripts')
from commun import *
W=sys.argv[1]; T=lire(W+'/transcription.txt'); fit=[T['L%02d'%i] for i in range(1,8)]; t=''.join(fit)
lm=LM(W+'/corpus_de_norm.txt'); random.seed(1796); out=[]
used=[d for d in '345679' if d in t]; sc=lambda k: lm.score(appl(k,t))
A25=AZ.replace('j','')
def pairs(k):
    best=sc(k); ch=True
    while ch:
        ch=False
        for a,b in itertools.combinations(used,2):
            for x in AZ:
                for y in AZ:
                    o=(k[a],k[b]); k[a],k[b]=x,y; s=sc(k)
                    if s>best+1e-12: best=s; ch=True
                    else: k[a],k[b]=o
    return best,k
for nom,A in (('H1',AZ),('H1b sans j',A25)):
    for sh in range(len(A)):
        k={a:A[(i-sh)%len(A)] for i,a in enumerate(A)}; k.setdefault('j','i'); k.update({d:random.choice(AZ) for d in used})
        s,k=pairs(k); out.append((s,'%s decalage %d'%(nom,sh),dict(k)))
L=sorted(c for c in set(t) if c in AZ); best=None
for r in range(300):
    v=list(AZ); random.shuffle(v); k={d:random.choice(AZ) for d in used}; b=-99
    k.update(zip(L,v)); b=sc(k); ch=True
    while ch:
        ch=False
        for i in range(len(L)):
            for j in range(i+1,26):
                v[i],v[j]=v[j],v[i]; k.update(zip(L,v)); s=sc(k)
                if s>b+1e-12: b=s; ch=True
                else: v[i],v[j]=v[j],v[i]; k.update(zip(L,v))
        for d in used:
            for x in AZ:
                o=k[d]; k[d]=x; s=sc(k)
                if s>b+1e-12: b=s; ch=True
                else: k[d]=o
    if best is None or b>best[0]: best=(b,'H3 injective (300 departs)',dict(k))
out.append(best); out.sort(key=lambda x:-x[0])
h1=next(o for o in out if o[1][:2]=='H1'); K=best if best[0]>=h1[0]+.15 else h1
with open(W+'/ajustement_v2.txt','w') as f:
    for s,n,k in out[:12]: f.write('%.3f %s\n'%(s,n))
    for o in (h1,best): f.write('%s : %.3f\n   %s\n   %s\n'%(o[1],o[0],' '.join(a+'='+b for a,b in sorted(o[2].items())),' / '.join(appl(o[2],l) for l in fit)))
    f.write('RETENUE : %s\n'%K[1])
with open(W+'/cle_gelee_v2.tsv','w') as f:
    f.write('# '+K[1]+', ajustee sur L01-L07 seulement\n# signe\tclair\n')
    for a,b in sorted(K[2].items()): f.write(a+'\t'+b+'\n')
