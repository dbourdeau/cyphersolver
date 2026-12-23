"""decode.py key.tsv transcription.txt [lexicon.json.gz]: apply the reciprocal alphabet, keeping capitals (they carry the chronograms)."""
import sys,re,random,gzip,json
K=dict(l.rstrip('\n').split('\t')[:2] for l in open(sys.argv[1],encoding='utf8') if l[0]!='#' and not l.startswith('cipher\t'))
T=open(sys.argv[2],encoding='utf8').read().split('\n')
T=[l for l in T if l and not l.startswith('# ')]
def dec(s,k): return ''.join(k.get(c.lower(),c.lower()).upper() if c.isupper() else k.get(c,c) for c in s)
def line(l,k):
    if l.startswith('## '): return l
    return ''.join(p if p.startswith('[') else dec(p,k) for p in re.split(r'(\[[^\]]*\])',l))
if len(sys.argv)<4: print('\n'.join(line(l,K) for l in T)); sys.exit()
L=json.load(gzip.open(sys.argv[3]))
W=set(L)
n=lambda w:w.lower().replace('v','u').replace('j','i')
W={n(w) for w in W}
def toks(k):
    t='\n'.join(line(l,k) for l in T if l[:3]!='## '); t=re.sub(r'\[[^\]]*\]|\{[^}]*\}',' ',t).replace('-\n','')
    return [n(w) for w in re.findall(r'[A-Za-zſ]+',t) if len(w)>=3]
def sc(k): t=toks(k); return sum(w in W for w in t)/len(t),len(t)
print('key',sc(K)); print('not in list:',[w for w in toks(K) if w not in W])
r=random.Random(20261222);A=list(K);b=[]
for _ in range(2000):
    v=[K[c] for c in A]; r.shuffle(v); b.append(sc(dict(zip(A,v)))[0])
b.sort(); print('controls: max %.3f median %.3f'%(b[-1],b[1000]))
