"""usage: measure_pair.py KEY CIPHER CLAIR [n seed] : part des lettres du chiffre qui s'alignent (LCS) sur le clair ; temoins = valeurs de la cle permutees"""
import sys,random,unicodedata
def nz(w):
    w=unicodedata.normalize('NFD',w.lower()); return ''.join(c for c in w if 'a'<=c<='z')
key={}
for l in open(sys.argv[1]):
    p=l.rstrip('\n').split('\t')
    if p[0].isdigit() and p[1]!='?': key[p[0]]=p[1]
g=[t for l in open(sys.argv[2]) if l[0]!='#' for t in l.split() if t.isdigit()]
clair=nz(' '.join(l for l in open(sys.argv[3]) if l[0]!='#'))
def lcs(a,b):
    p=[0]*(len(b)+1)
    for x in a:
        q=[0]
        for j,y in enumerate(b): q.append(p[j]+1 if x==y else max(p[j+1],q[j]))
        p=q
    return p[-1]
def score(k):
    s=''.join(k.get(x,'#') for x in g); return lcs(s,clair)/max(len(s),len(clair))
s0=score(key); n=int(sys.argv[4]) if len(sys.argv)>4 else 200; r=random.Random(int(sys.argv[5]) if len(sys.argv)>5 else 1878)
ks=list(key); vs=list(key.values()); W=[]
for _ in range(n):
    v=vs[:]; r.shuffle(v); W.append(score(dict(zip(ks,v))))
print(f'groupes={len(g)} sans_valeur={sum(x not in key for x in g)} clair={len(clair)} score={s0:.3f} temoins n={n} max={max(W):.3f} moy={sum(W)/n:.3f}')
