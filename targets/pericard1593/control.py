"""Control: the 27 letter values of key.tsv are permuted among the letter signs, 20,000 times, and each shuffled key is
applied to the same signs with the word limits of the reading. Counted: spelled words that stand in the project's French
word list (lang/lexicons/fr.json.gz). The limits are those of the reading, so the test favours the reading's own key.
python targets/pericard1593/control.py"""
import gzip, json, random
from decode import H, key, norm, runs
LEN = [[7, 2, 4, 8, 2, 8], [8, 2, 6], [3, 8, 2, 2, 3, 8, 2, 6], [2, 8], [], [2, 4, 7]]
LEX = json.load(gzip.open(H.parents[1] / 'lang' / 'lexicons' / 'fr.json.gz', 'rt', encoding='utf-8'))
K = {s: v for s, (v, part, _) in key().items() if part == 'letter'}
W = []
for r, n in zip(runs(), LEN):
    s = [norm(t) for t in r if norm(t) in K]
    assert sum(n) == len(s), (sum(n), len(s))
    for m in n: W.append(s[:m]); s = s[m:]
def words(k): return [''.join(k[s] for s in w) for w in W]
def score(k): return sum(w in LEX for w in words(k))
N, rng = 20000, random.Random(1593)
signs, vals, res = list(K), list(K.values()), []
for _ in range(N): rng.shuffle(vals); res.append(score(dict(zip(signs, vals))))
real = score(K)
print('spelled words:', len(W), '; letter signs in the key:', len(K))
print('recovered key: %d in the list; not in it: %s' % (real, [w for w in words(K) if w not in LEX]))
print('%d shuffled keys: mean %.2f, best %d; at or above the recovered key: %d' % (N, sum(res) / N, max(res), sum(x >= real for x in res)))
