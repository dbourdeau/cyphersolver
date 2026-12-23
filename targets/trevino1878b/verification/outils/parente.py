import sys,random
T={}
for f in ('cle_gelee.tsv','ajouts_apres_test.tsv'):
    for l in open(f):
        c,v,k=l.rstrip('\n').split('\t')
        if k=='word': T[v]=int(c)
P={}
for l in open(sys.argv[1]).read().splitlines()[1:]:
    c,v,k=l.split('\t')[:3]
    if 400<=int(c)<6700: P[v]=int(c)
S=sorted(set(T)&set(P))
for w in S: print(w,'patino',P[w],'trevino',T[w],'ecart',T[w]-P[w])
def pairs(d): return sum(1 for i,a in enumerate(S) for b in S[i+1:] if a[0]==b[0] and d[a]==d[b]), sum(1 for i,a in enumerate(S) for b in S[i+1:] if a[0]==b[0])
print('paires de meme initiale, ecart identique :',pairs({w:T[w]-P[w] for w in S}))
# encadrement : ordre alphabetique commun apres decalage par initiale
