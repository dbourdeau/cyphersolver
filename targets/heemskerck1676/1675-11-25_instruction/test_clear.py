# usage: test_clear.py key.tsv transcription.txt clear.txt ; letters only, three-digit codes left out ; LCS / decoded letters ; 1000 shuffled keys, seed 3950
import csv,random,re,sys,unicodedata
K={int(r['code']):r['letter'] for r in csv.DictReader(open(sys.argv[1]),delimiter='\t')}
def norm(s):
    s=unicodedata.normalize('NFD',s.lower()); s=''.join(c for c in s if 'a'<=c<='z'); return s.replace('v','u').replace('j','i')
toks=[t for l in open(sys.argv[2]) if not l.startswith('#') for t in l.split() if t!='.']
C=norm(re.sub(r'\[[^\]]*\]',' ',' '.join(l for l in open(sys.argv[3]) if not l.startswith('#'))))
num=[int(t) for t in toks if t[0]!='{' and len(t)<3]
def lcs(a,b):
    n=len(a); m=(1<<n)-1; p={}
    for i,c in enumerate(a): p[c]=p.get(c,0)|(1<<i)
    v=m
    for c in b:
        u=v&p.get(c,0); v=((v+u)|(v-u))&m
    return n-bin(v).count('1')
def sc(K):
    d=norm(''.join(K.get(x,'') for x in num)); return lcs(d,C)/len(d),len(d)
s,n=sc(K); R=random.Random(3950); w=[]; ks=list(K); vs=list(K.values())
for _ in range(1000): R.shuffle(vs); w.append(sc(dict(zip(ks,vs)))[0])
print(f'numbers={len(num)} valued={sum(x in K for x in num)} letters_D={n} letters_C={len(C)} score={s:.4f} best_of_1000={max(w):.4f} mean={sum(w)/1000:.4f}')
