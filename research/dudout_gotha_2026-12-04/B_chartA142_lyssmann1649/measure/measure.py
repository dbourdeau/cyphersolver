# Mesure unique pièce B (Gotha Chart. A 142 f. 219) — voir PREREG-B.md
import sys,re,random,itertools
keyf,trf,lexf=sys.argv[1:4]
K={}
for l in open(keyf,encoding='utf-8'):
    c,v=l.rstrip('\n').split('\t'); K[c]=v.split(',')
def norm(w):
    w=w.lower().replace('ß','ss')
    w=w.translate(str.maketrans('äöüjyv','aouiiu'))
    w=w.replace('th','t').replace('dt','t')
    w=re.sub(r'(.)\1+',r'\1',w)
    return w
LEX=set(norm(x.strip()) for x in open(lexf,encoding='utf-8') if x.strip())
toks=[]
for l in open(trf,encoding='utf-8'):
    p,ln,part,txt=l.rstrip('\n').split('\t')
    if part!='CONTROLE': continue
    toks+= [t for t in txt.split() if re.search(r'[a-zß&ü]',t)]
def hit(tok,key):
    if '?' in tok: return False
    sets=[]
    for ch in tok:
        if ch not in key: return False
        sets.append(key[ch])
    n=1
    for s in sets: n*=len(s)
    if n>20000: return False
    return any(norm(''.join(c)) in LEX for c in itertools.product(*sets))
def score(key): return sum(hit(t,key) for t in toks)/len(toks)
m=score(K)
rng=random.Random(20261204); syms=list(K); vals=[K[s] for s in syms]; wit=[]
for _ in range(200):
    v=vals[:]; rng.shuffle(v); wit.append(score(dict(zip(syms,v))))
mx=max(wit)
print(f'jetons controle: {len(toks)}')
print(f'MESURE = {m:.3f}   max temoins = {mx:.3f}   moyenne temoins = {sum(wit)/len(wit):.3f}')
print('REUSSITE' if (m>=0.85 and m>=mx+0.30) else 'ECHEC')
