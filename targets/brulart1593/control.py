"""Control: how well do shuffled keys of the same sheet read the letter-spelled cipher of both letters?
The values of the 57 letter signs of key.tsv are permuted among those signs (word signs and nulls stay as they are);
each shuffled key is applied to the same signs with the same word limits as the reading. Counted: how many of the 13
spelled words are in the project's French period word list (lang/lexicons/fr.json.gz). No model file is needed.
python targets/brulart1593/control.py"""
import gzip, json, pathlib, random
from decode import key, H
LIMITS = ['46 32', '35 18 22 26 30 18 32', '16 TB', '42 46 26 42 25 23 25', 'TH 46', '37 32', '18 NAB', 'TB 44', 'E 32',
          '18 T', '28 18 37 35', '36 TH 42 25 10 22 23', '16 23 42']        # word limits of the reading, sign by sign
LEX = json.load(gzip.open(H.parents[1] / 'lang' / 'lexicons' / 'fr.json.gz', 'rt', encoding='utf-8'))
def known(w): return w.replace('j', 'i').replace('v', 'u') in LEX
def score(m): return sum(known(''.join(m[s] for s in w.split())) for w in LIMITS)
K = {s: v[0][0].rstrip('?') for s, v in key().items() if v[0][1] == 'letter'}
N, rng = 20000, random.Random(1593)
signs, vals, res = list(K), list(K.values()), []
for _ in range(N):
    rng.shuffle(vals); res.append(score(dict(zip(signs, vals))))
real = score(K)
print('letter signs on the sheet:', len(K), '; spelled words:', len(LIMITS))
print('sheet key: %d of %d words in the list; not in it: %s' % (real, len(LIMITS), [w for w in (''.join(K[s] for s in x.split()) for x in LIMITS) if not known(w)]))
print('%d shuffled keys: mean %.2f, best %d; at or above the sheet key: %d' % (N, sum(res) / N, max(res), sum(r >= real for r in res)))
