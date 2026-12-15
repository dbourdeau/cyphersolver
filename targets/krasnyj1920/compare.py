"""Fixed-setting comparison. Uses the Stomoniakov Russian corpus in this repository."""
import gzip
import numpy as np
from replay import D, docs, decode, alphabet, key, read, row

abc = key['alphabet']
corpus = D.parent/'stomoniakov1921/ru_wiki_corpus.txt.gz'
s = gzip.decompress(corpus.read_bytes()).decode('utf8').lower().translate(str.maketrans('ёйъэ','еиье'))
letters = np.array([1+abc.index(c) for c in s if c in abc], dtype=np.int32)
weights=[]
codes=letters
for k in (2,3,4):
    codes=codes[:-1]*30+letters[k-1:]
    weights.append(np.rint(1000*np.log1p(np.bincount(codes,minlength=30**k))).astype('i'))

heads=read(D/'heads.txt').split()
assert len(set(heads))==len(heads) and key['indicator'] not in heads
rng=np.random.default_rng(20261214)
tables=np.array([[0]+[1+abc.index(c) for c in r] for r in [row]+[alphabet(h) for h in heads]])
random=np.array([[0,*list(rng.permutation(29)+1)] for _ in range(10000)])
tables=np.vstack((tables,random))

def test(label,runs):
    totals=np.zeros(len(tables),dtype='int64')
    for run in runs:
        x=tables[:,[int(p) if p.isdigit() and 1<=int(p)<=29 else 0 for p in run]]
        ix=x
        for k,w in enumerate(weights,2):
            ix=ix[:,:-1]*30+x[:,k-1:]
            totals+=w[ix].sum(axis=1)
    n=sum(map(len,runs))
    print(label,n,'slots, score %.4f'%(totals[0]/(1000*n)))
    for name,scores in [('keywords',totals[1:len(heads)+1]),('random',totals[len(heads)+1:])]:
        print(name,'rank',1+int((scores>=totals[0]).sum()),'of',1+len(scores))

for label in ['Hughes_8_initial','edition']:
    pairs=[p for mode,i,gs,ps,_ in decode(docs[0]) if mode==label for p in ps]
    test(label+' prefix',[pairs[:111]])
    test(label+' ending',[pairs[111:]])
    test(label+' whole',[pairs])
