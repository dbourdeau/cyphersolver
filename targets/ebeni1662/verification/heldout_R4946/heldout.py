# heldout.py PAGES : share of cipher words (3+ letters, no lost sign) found in the period word list, true key vs 1000 permuted keys
import sys,os,random; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from common import *
key={l.split('\t')[0]:l.split('\t')[1] for l in open(os.path.join(BASE,'key.tsv'),encoding='utf8').read().split('\n')[1:] if l}
from collections import Counter
lex={w for w,c in Counter(open(os.path.join(BASE,'work/train.txt')).read().split()).items() if len(w)>=3}
W=[[s for s,_ in w] for l,ws in parse() if l[0] in sys.argv[1] for w in ws if len(w)>=3 and all(s!='_' for s,_ in w)]
def share(k): return sum(fold(''.join(k[s] for s in w)) in lex for w in W)/len(W)
t=share(key); rnd=random.Random(1662); n=[]
for _ in range(1000):
    v=list(key.values()); rnd.shuffle(v); n.append(share(dict(zip(key,v))))
n.sort(); print(f'pages {sys.argv[1]} words {len(W)} true {t:.3f} shuffled median {n[500]:.3f} best {n[-1]:.3f}')
