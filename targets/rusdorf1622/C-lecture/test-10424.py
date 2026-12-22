# INDICATIF, non preenregistre : series de v0445 (une passe, un lecteur, image 800 px) ; cinq cles de lettres deja connues, temoins 5000
import re,random,json
exec(open('tests.py').read().split("pos=[")[0])
G=[[63,38,67,90,26,86],[70,77,81,38],[26,44,28,10],[46,45,63,81,81,44,29],[97,93,66,37],[97,81,6,7],[94,84,14],[20,45,38],[45,90,87,29],[74,97,81,26]]
T='/Users/bdudout/Documents/cypher/_shared/cyphersolver/targets/'
def tsv(f):
    k={}
    for l in open(f):
        a=l.rstrip('\n').split('\t')
        if a[0].isdigit() and len(a)>1 and len(a[0])<3 and a[1][:1].isalpha(): k[a[0]]=a[1][0].replace('j','i').replace('v','u')
    return k
KK={'10421':dict(K),'pawel1624':tsv(T+'pawel1624/key.tsv'),'casimir1629':tsv(T+'casimir1629/key.tsv'),'camerarius1630':tsv(T+'camerarius1630/key.tsv'),'camerarius1625':tsv(T+'camerarius1625/key.tsv')}
r={}
for l in open(T+'rusdorff1625/lasry2026/ctts/key.txt'):
    m=re.match(r'([\d|]+) - (\w)',l)
    if m:
        for x in m[1].split('|'):
            if len(x)<3: r[x]=m[2].lower()
KK['rusdorff1625']=r
for n,k in KK.items():
    g=[[k.get(str(x)) for x in s] for s in G];g=[[c if c in AL else None for c in map(lambda z:z or '?',s)] for s in g]
    a,b=L['fr'].sc([None]) ; f=lambda k:[sum(z) for z in zip(*[L['fr'].sc([k.get(str(x)) if k.get(str(x),'?') in AL else None for x in s]) for s in G])]
    t,c=f(k)
    if not c: print(n,len(k),'aucune couverture');continue
    ks=list(k);vs=list(k.values());rd=random.Random(1);w=0
    for _ in range(5000):
        rd.shuffle(vs);p,q=f(dict(zip(ks,vs)));w+=p/max(q,1)>=t/c
    print(n,'cle',len(k),'couv',c,'/',sum(map(len,G)),'score',round(t/c,3),'temoins>=',w,'/5000',[''.join(z or '.' for z in s) for s in g])
