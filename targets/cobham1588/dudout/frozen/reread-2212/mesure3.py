import re,random
src=open(__file__.replace("mesure3","mesure")).read().split("lex={}")[0]; exec(src)
L2=sorted({a for a in (l.split("\t")[0] for l in open("wordfreq.tsv")) if re.fullmatch("[a-z]{2}",a)})
row="R N"; d=dist("on",sets(row,S)); rng=random.Random(1588); ks=list(S); c=0
for _ in range(200):
    v=[S[a] for a in ks]; rng.shuffle(v); c+=dist("on",sets(row,dict(zip(ks,v))))<=d
w=[x for x in L2 if x!="on"]; w=rng.sample(w,200) if len(w)>200 else w
print("H3 C02b on distance",d,"| clés permutées",c,"/200 | mots témoins",sum(dist(x,sets(row,S))<=d for x in w),"/",len(w),"| lexique 2 lettres <=d:",[x for x in L2 if dist(x,sets(row,S))<=d])
