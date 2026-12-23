"""usage: measure.py KEY.tsv cipher.txt LEX seed ncontrols barre marge -- couverture lexicale, cles permutees"""
import sys,random,unicodedata
def nz(w):
    w=unicodedata.normalize('NFD',w.lower()); return ''.join(c for c in w if 'a'<=c<='z').replace('j','i')
key=dict(l.rstrip('\n').split('\t')[:2] for l in open(sys.argv[1]) if l.strip() and l[0]!='#')
runs=[[]]
for l in open(sys.argv[2]):
    if l[0]=='#': continue
    for t in l.split():
        if t[0].isdigit(): runs[-1].append(t)
        elif runs[-1]: runs.append([])
runs=[r for r in runs if r]
lex={nz(w.strip()) for w in open(sys.argv[3]) if len(w.strip())>=2}|{'a','y','e','o','u'}; lex.discard(''); M=max(map(len,lex))
def score(k):
    c=t=0
    for r in runs:
        s=''.join(nz(k[g]) if g in k else '#' for g in r); n=len(s); b=[0]*(n+1)
        for i in range(1,n+1):
            b[i]=b[i-1]
            for L in range(1,min(M,i)+1):
                if s[i-L:i] in lex: b[i]=max(b[i],b[i-L]+L)
        c+=b[n]; t+=n
    return c/t
s0=score(key); rng=random.Random(int(sys.argv[4])); ks=list(key); vs=list(key.values()); W=[]
for _ in range(int(sys.argv[5])):
    v=vs[:]; rng.shuffle(v); W.append(score(dict(zip(ks,v))))
bar,mg=float(sys.argv[6]),float(sys.argv[7]); b=max(W)
for r in runs: print(''.join(key.get(g,'<'+g+'>') for g in r))
print(f'groups={sum(map(len,runs))} score={s0:.3f} controls: n={len(W)} best={b:.3f} mean={sum(W)/len(W):.3f} at_or_above={sum(w>=s0 for w in W)}')
print('CRITERION','MET' if s0>=bar and s0>=b+mg else 'NOT MET',f'(bar {bar}, margin {mg})')
