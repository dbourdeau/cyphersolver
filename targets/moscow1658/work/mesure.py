import math,random,collections,re
K={'b':{},'d':{}}
for l in open('cles_v1.tsv'):
    if l[0]!='#': a,c,p=l.rstrip('\n').split('\t'); K[a][c]=p
W=[(l.split()[0],l.split()[1:]) for l in open('holdout_132.txt') if l[0]!='#']
N=lambda s:s.replace('v','u').replace('j','i')
tri=collections.Counter();bi=collections.Counter();A=set()
for l in open('lexique-gutenberg-da.txt'):
    p=l.split()
    if len(p)!=2 or not p[1].isdigit(): continue
    w='  '+N(p[0].lower())+' ';n=int(p[1]);A|=set(w)
    for i in range(len(w)-2): tri[w[i:i+3]]+=n;bi[w[i:i+2]]+=n
def sc(k):
    s=0;m=0
    for a,t in W:
        w='  '+N(''.join(k[a].get(c,'#') for c in t))+' '
        for i in range(len(w)-2): s+=math.log((tri[w[i:i+3]]+.1)/(bi[w[i:i+2]]+.1*40));m+=1
    return s/m
print([(a,''.join(K[a].get(c,'#') for c in t)) for a,t in W]); s=sc(K)
r=random.Random(3);g=0;best=-99
for _ in range(5000):
    q={}
    for a in K:
        v=list(K[a].values());r.shuffle(v);q[a]=dict(zip(K[a],v))
    x=sc(q);g+=x>=s;best=max(best,x)
print('vrai %.3f, meilleur temoin %.3f, temoins >= vrai %d/5000, cles echangees %.3f'%(s,best,g,sc({'b':K['d'],'d':K['b']})))
