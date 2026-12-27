"""Control: how well do shuffled keys of the same sheet read the letter-spelled words of the three letters?
The values of the letter signs of key.tsv are permuted among those signs; each shuffled key is applied to the same signs with
the same word limits (units.tsv). Counted: (a) spelled words of three signs or more that stand in the project's French period
word list (lang/lexicons/fr.json.gz); (b) spelled words equal to the gloss of the time. python targets/gondi1593key41/control.py"""
import gzip, json, random
from decode import key, rows, norm, H
LEX = {norm(w) for w in json.load(gzip.open(H.parents[1] / 'lang' / 'lexicons' / 'fr.json.gz', 'rt', encoding='utf-8'))}
K = {s: v for s, (v, p) in key().items() if p == 'letter'}
U = [(d, s.replace('?', '').split(), norm(g)) for d, s, g in rows('units.tsv')]
W = [u for u in U if all(t in K for t in u[1]) and len(u[1]) >= 3]
def score(m):
    p = [norm(''.join(m[t] for t in u[1])) for u in W]
    return sum(x in LEX for x in p), sum(x == u[2] for x, u in zip(p, W))
N, rng, vals, res = 5000, random.Random(1593), list(K.values()), []
for _ in range(N):
    rng.shuffle(vals); res.append(score(dict(zip(K, vals))))
real = score(K)
print('letter signs on the sheet:', len(K), '; spelled words of 3+ signs:', len(W))
for i, n in enumerate(('in the French word list', 'equal to the gloss')):
    x = [r[i] for r in res]
    print('%s: sheet key %d of %d; %d shuffled keys: mean %.2f, best %d, at or above the sheet key %d' % (n, real[i], len(W), N, sum(x) / N, max(x), sum(v >= real[i] for v in x)))
