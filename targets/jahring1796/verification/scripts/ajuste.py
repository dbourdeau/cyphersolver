# Ajustement sur L01-L07 SEULEMENT. Ecrit cle_gelee.tsv (meilleure hypothese) et ajustement.txt
import sys,random; sys.path.insert(0,sys.argv[1]+'/scripts')
from commun import *
W=sys.argv[1]; T=lire(W+'/transcription.txt'); fit=[T['L%02d'%i] for i in range(1,8)]; t=''.join(fit)
lm=LM(W+'/corpus_de_norm.txt'); random.seed(1796); out=[]
dig=[d for d in '345679']
def climb(k,free):
    best=lm.score(appl(k,t)); ch=True
    while ch:
        ch=False
        for c in free:
            for v in AZ:
                o=k.get(c); k[c]=v; s=lm.score(appl(k,t))
                if s>best+1e-12: best=s; ch=True
                else: k[c]=o
    return best,k
used=[d for d in dig if d in t]
for sh in range(26):                                   # H1 decalage + chiffres libres
    b=None
    for r in range(20):
        k={a:AZ[(i-sh)%26] for i,a in enumerate(AZ)}; k.update({d:random.choice(AZ) for d in used})
        x=climb(k,used)
        if b is None or x[0]>b[0]: b=(x[0],dict(x[1]))
    out.append((b[0],'H1 decalage %d'%sh,b[1]))
kw='constantinopolitanus'                              # H2 cle de jahring1792 (chiffres = ?, sautes)
def porta(c,K):
    x=AZ.index(c);j=AZ.index(K)//2
    return AZ[13+(x+j)%13] if x<13 else AZ[(x-13-j)%13]
F={'porta':porta,'vig':lambda c,K:AZ[(AZ.index(c)-AZ.index(K))%26],'beau':lambda c,K:AZ[(AZ.index(K)-AZ.index(c))%26],'var':lambda c,K:AZ[(AZ.index(c)+AZ.index(K))%26]}
for n,f in F.items():
    for mode in ('continu','par ligne'):
        for off in range(20):
            for av in (0,1):
                s='';i=off
                for l in fit:
                    if mode!='continu': i=off
                    for c in l:
                        if c in AZ: s+=f(c,kw[i%20]); i+=1
                        else: s+='?'*(1-av); i+=av
                out.append((lm.score(s),'H2 %s %s dep%d avance%d'%(n,mode,off,av),None))
S=sorted(set(t)-{'?'})                                 # H3 substitution libre (plusieurs signes -> une lettre permis)
best=None
for r in range(60):
    k={c:random.choice('enisratdhulcgmobwfkzvp') for c in S}; x=climb(k,S)
    if best is None or x[0]>best[0]: best=(x[0],dict(x[1]))
out.append((best[0],'H3 substitution libre (60 departs)',best[1]))
out.sort(key=lambda x:-x[0]); 
with open(W+'/ajustement.txt','w') as f:
    f.write('signes ajustes %d\n'%len(t))
    for s,n,k in out[:25]: f.write('%.3f %s\n'%(s,n))
    for h in ('H1','H2','H3'):
        s,n,k=next(o for o in out if o[1].startswith(h)); f.write('meilleur %s : %.3f %s\n'%(h,s,n))
        if k: f.write('   '+' '.join(a+'='+b for a,b in sorted(k.items()))+'\n   '+' / '.join(appl(k,l) for l in fit)+'\n')
h1=next(o for o in out if o[1][:2]=='H1'); h3=next(o for o in out if o[1][:2]=='H3'); k=h3 if h3[0]>=h1[0]+.15 else h1
with open(W+'/cle_gelee.tsv','w') as f:
    f.write('# '+k[1]+', ajustee sur L01-L07 seulement\n# signe\tclair\n')
    for a,b in sorted(k[2].items()): f.write(a+'\t'+b+'\n')
