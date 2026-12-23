import random
from base import load
K={}
for l in open('gel/cle_gelee.tsv').read().split('\n')[1:]:
    if l: a=l.split('\t'); K[int(a[0]),int(a[1])]=a[2]
n=load('gel/copie_B_4592.txt'); i2=[i for i,x in enumerate(n) if x==17][1]
n[351]=57  # copy A (clerk's draft) against copy B's 51, as laid down in the protocol
assert n[352]==61
clear="engesteltendehaerhomoonderaddresvandengriffiertebeichtenwathysalhebbengedaenendegeeffectueert".replace('beichten','berichten').replace('v','u').replace('j','i')
def seq(part,k=None):
    o=[]
    for x in part:
        if x<25:k=x
        else:o.append((k,x))
    return o
H=seq(n[i2:])
def lcs(a,b):
    p=[0]*(len(b)+1)
    for c in a:
        q=[0]
        for j,d in enumerate(b): q.append(p[j]+1 if c==d else max(p[j+1],q[j]))
        p=q
    return p[-1]
norm=lambda s:s.replace('v','u')
dec=''.join(K[h] for h in H); print(dec); print(len(H),lcs(norm(dec),clear),lcs(norm(dec),clear)/len(H))
R=random.Random(1687); w=[]
for _ in range(1000):
    m={}
    for r in range(3):
        c=list(range(25+24*r,49+24*r)); d=c[:]; R.shuffle(d); m.update(zip(c,d))
    w.append(lcs(norm(''.join(K[k,m[x]] for k,x in H)),clear)/len(H))
print('witnesses max',max(w),'median',sorted(w)[500])
T=seq(n[:i2]); o='';p=None
for k,x in T:
    if k!=p:o+=f' [{k}]';p=k
    o+=K[k,x]
print('training part:',o)
