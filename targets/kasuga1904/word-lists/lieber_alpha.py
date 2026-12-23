"""Book 1 words found in Lieber, by letter range, with the same changed-vowel decoy as ad.py.
Usage: lieber_alpha.py <lists> <targets/kasuga1904>. 200 decoy draws; the first column of decoys (seed 7) is the one ad.py prints."""
import sys,re,random,unicodedata,pathlib,collections
L=pathlib.Path(sys.argv[1]); K=pathlib.Path(sys.argv[2])
def norm(s): return ''.join(c for c in unicodedata.normalize('NFD',s.lower()) if not unicodedata.combining(c))
W=[l.split('\t')[0] for l in (K/'key.tsv').read_text(encoding='utf-8').splitlines()[1:]]
i='liebersstandard00liebgoog'
raw=collections.Counter(re.findall(r'[a-z]+',norm((L/i/(i+'_djvu.txt')).read_text(encoding='utf-8',errors='replace'))))
S={t for t in raw if 3<=len(t)<=12}
def decoy(w,r):
    v=[j for j,c in enumerate(w) if c in 'aeiou']; j=r.choice(v) if v else r.randrange(len(w))
    return w[:j]+r.choice([c for c in 'aeiou' if c!=w[j]])+w[j+1:]
print(f'{"range":10}{"words":>6}{"found":>7}{"share":>8}{"decoy seed 7":>14}{"decoy mean/max of 200":>24}')
for lab,ws in (('a-d',[w for w in W if w[0] in 'abcd']),('e',[w for w in W if w[0]=='e']),('e-t',[w for w in W if w[0] in 'efghijklmnopqrst']),('f-t',[w for w in W if w[0] in 'fghijklmnopqrst']),('a-z',W)):
    n=len(ws); f=sum(w in S for w in ws)
    def dec(seed):
        r=random.Random(seed); return sum(decoy(w,r) in S for w in ws)
    d=[dec(s) for s in range(200)]
    print(f'{lab:10}{n:>6}{f:>7}{f/n:>8.1%}{dec(7)/n:>14.1%}{sum(d)/200/n:>15.1%} /{max(d)/n:>6.1%}')
es=sorted(w for w in W if w[0]=='e')
print('e words found:',' '.join(w for w in es if w in S)); print('e words not found:',' '.join(w for w in es if w not in S))
low=[w for w in es if w<='enrubanais']
print(f'e words up to "enrubanais" (last E- headword seen in the OCR): {sum(w in S for w in low)} of {len(low)} found; after it: {sum(w in S for w in es if w>"enrubanais")} of {len(es)-len(low)}')
print('f-t found (times seen in the whole OCR text):',' '.join(f'{w}({raw[w]})' for w in sorted(W) if w[0]>='f' and w in S))
