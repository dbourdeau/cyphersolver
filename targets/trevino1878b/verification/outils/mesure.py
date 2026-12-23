import random,sys
rows=[l.split('\t') for l in open('cle_gelee.tsv').read().splitlines()[1:]]
key={c:v for c,v,k in rows}
W=[(l.split('\t')[0].split(),l.rstrip('\n').split('\t')[1].lower().replace(' ','')) for l in open('mesure/fenetres_p61_p60.tsv')]
norm=lambda v,c:(v.lower().replace(' ','') if int(c)<400 or int(c)>=6800 else v.lower()[:4])
def best(vals,t):
    # plus grand nombre de valeurs placees dans l'ordre, sans chevauchement ; d[k]=fin minimale
    d={0:0}
    for v in vals:
        n=dict(d)
        for k,e in d.items():
            p=t.find(v,e)
            if p>=0 and p+len(v)<n.get(k+1,10**9): n[k+1]=p+len(v)
        d=n
    return max(d)
def score(key,det=False):
    a=b=0
    for cs,t in W:
        vs=[norm(key[c],c) for c in cs if c in key]; g=best(vs,t); a+=g;b+=len(vs)
        if det: print(g,len(vs),t,vs)
    return a,b
a,b=score(key,True); print('accord',a,b,round(a/b,3))
low=[c for c in key if int(c)<400]; mid=[c for c in key if int(c)>=400]
for seed in (1878,1879,1880):
    r=random.Random(seed); S=[]
    for _ in range(200):
        k={}
        for g in (low,mid):
            v=[key[c] for c in g]; r.shuffle(v); k.update(zip(g,v))
        S.append(score(k)[0]/b)
    print('temoins graine',seed,'max',round(max(S),3),'moyenne',round(sum(S)/200,3))
# ordre alphabetique
def frac(it): 
    P=[(x,y) for i,x in enumerate(it) for y in it[i+1:]]; return sum(x<=y for x,y in P)/len(P)
import unicodedata
A=[key[c] for c in sorted(low,key=int)][::-1]; B=[key[c] for c in sorted([c for c in mid if int(c)<6800],key=int)]
for n,L in (('syllabes, ordre inverse',A),('mots, ordre direct',B)):
    L=[x.replace('lla','lla') for x in L]; r=random.Random(1); m=max(frac(r.sample(L,len(L))) for _ in range(5000)); print(n,len(L),round(frac(L),4),'meilleur hasard /5000',round(m,3))
bad=[(int(x),key[x]) for x in low]; bad.sort()
