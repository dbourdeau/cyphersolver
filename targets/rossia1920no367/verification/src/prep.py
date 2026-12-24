# Prepare : (1) chiffre 367 nettoye ; (2) deux textes artificiels abimes ; (3) temoins melanges. Graines fixes.
import random,re,json
S='$WORK/scratchpad/l12227'
ns={};exec(open(S+'/wbh_x1_transcriptions.py').read().split('import sys')[0],ns)
def clean(groups):
    out=[]
    for g in groups:
        if len(g)==6: g=g[:5]          # lettre en trop : on retire la 6e (decalage local seulement)
        out.append(g)
    return ''.join(out)
g=ns['T']['367'].split(); c=clean(g); assert len(c)==910, len(c)
open(S+'/ct367.txt','w').write(c)
def enc(pt,W,p):
    N=len(pt); L=[N//W+(c<N%W) for c in range(W)]
    return ''.join(''.join(pt[r*W+col] for r in range(L[col])) for col in p)
def damage(ct,rng,ins=6,dele=8,sub=0.04):
    gr=[ct[i:i+5] for i in range(0,len(ct),5)]
    idx=rng.sample(range(len(gr)),ins+dele)
    for i in idx[:ins]:
        j=rng.randrange(6); gr[i]=gr[i][:j]+rng.choice('aeiost')+gr[i][j:]
    for i in idx[ins:]:
        j=rng.randrange(5); gr[i]=(gr[i][:j]+gr[i][j+1:])+'.'
    s=[]
    for x in gr:
        s.append(''.join(ch if (ch=='.' or rng.random()>sub) else rng.choice('abcdefghiklmnoprstuvxyz') for ch in x))
    return s
held=open(S+'/lm/heldout_lwow.txt').read()
syn={}
for name,W,seed,start in (('synA26',26,11,1000),('synB24',24,12,9000)):
    rng=random.Random(seed); pt=held[start:start+910]
    p=list(range(W)); rng.shuffle(p)
    gr=damage(enc(pt,W,p),rng); c2=clean(gr); assert len(c2)==910
    open(S+'/ctl/%s.txt'%name,'w').write(c2); syn[name]={'W':W,'perm':p,'plain':pt}
json.dump(syn,open(S+'/ctl/syn_truth.json','w'))
for i in range(8):
    rng=random.Random(1000+i); l=list(c); rng.shuffle(l); open(S+'/ctl/shuf367_%d.txt'%i,'w').write(''.join(l))
print(c[:100])
