import sys,json,re,random,itertools
key=json.load(open(sys.argv[1])); test=open(sys.argv[2]).read(); lex=set(open('lexique-epoque.txt').read().split())
from lexnorm import norm
toks=[w for w in re.sub(r'#.*?#|\[\?\]',' ',test).split()]
def score(k):
    tot=ok=0
    for t in toks:
        s=[k.get(c,['?']) for c in t]; tot+=len(t); n=1
        for x in s:n*=len(x)
        if n<=4096 and any(norm(''.join(c)) in lex for c in itertools.product(*s)): ok+=len(t)
    return ok/tot
g=sorted(key); v=[key[x] for x in g]; ctl=[]
for seed in range(200):
    w=v[:]; random.Random(seed).shuffle(w); ctl.append(score(dict(zip(g,w))))
print(sys.argv[2],len(toks),'score %.4f max temoin %.4f moy %.4f'%(score(key),max(ctl),sum(ctl)/200))
