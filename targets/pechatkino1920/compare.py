"""Russian Wikipedia comparison, fixed packing. Numpy and the repository corpus required."""
import gzip
import numpy as np
from replay import D, abc, edition, read, key, route

corpus=D.parent/'stomoniakov1921/ru_wiki_corpus.txt.gz'
s=gzip.decompress(corpus.read_bytes()).decode('utf8').lower().translate(str.maketrans('ёйъэ','еиье'))
x=np.array([1+abc.index(c) for c in s if c in abc],dtype='i')
weights=[]
q=x
for k in (2,3,4):
    q=q[:-1]*30+x[k-1:]
    weights.append(np.rint(1000*np.log1p(np.bincount(q,minlength=30**k))).astype('i'))

def score(tables, codes):
    a=tables[:,codes]
    q=a
    total=0
    for k,w in enumerate(weights,2):
        q=q[:,:-1]*30+a[:,k-1:]
        total+=w[q].sum(axis=1)
    return total/(1000*len(codes))

rng=np.random.default_rng(20261214)
def encode(row):
    return [0]+[1+abc.index(c) for c in row]

def rank(label,values):
    print(label, 'rank', 1+int((values[1:]>=values[0]).sum()), 'of',len(values))

words,other=[line.split() for line in read('heads.txt').splitlines()]
h=key['indicator']
heads=[h]+words+other
assert len(set(heads))==len(heads)==3231 and len(words)==583
codes=[int(p) if p in key['map'] else 0 for p in edition()]
tabs=np.array([encode(route(name)) for name in heads],dtype='i')
full=score(tabs,codes)
rank('nine-letter words plus indicator',full[:1+len(words)])
rank('all heads plus indicator',full)
rank('last 13 triples only, all heads',score(tabs,codes[33:]))
draws=set()
while len(draws)<10000:
    draw=''.join(rng.permutation(list(h)))
    if draw!=h:
        draws.add(draw)
names=[h]+sorted(draws)
scores=score(np.array([encode(route(name)) for name in names]),codes)
rank('sampled anagrams',scores)
print('best anagram',names[scores.argmax()])
random=np.array([encode(route(h))]+[[0,*(rng.permutation(29)+1)] for _ in range(10000)])
rank('random alphabets',score(random,codes))
