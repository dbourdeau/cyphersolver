"""Control: does key.tsv give Spanish on the ten telegrams, more than the same letters shuffled among its numbers?
usage: python3 control.py lang/lexicons/es.json.gz
Score = mean log-probability of letter pairs inside runs of numbers, letter pairs taken from the word list.
Second test: the key is built only from telegrams j27a, j27b, jl02a, jl02b (the first four) and scored on the other six."""
import collections, gzip, json, math, os, random, sys, unicodedata
import replay
d = json.load(gzip.open(sys.argv[1]))
W = d if isinstance(d, (dict, list)) else []
if isinstance(W, dict) and len(W) < 50: W = max((v for v in W.values() if isinstance(v, (dict, list))), key=len)
def f(s): return ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if 'a' <= c <= 'z')
B, U = collections.Counter(), collections.Counter()
for w in W:
    w = f(w if isinstance(w, str) else w[0])
    for a, b in zip(w, w[1:]): B[a + b] += 1; U[a] += 1
def lp(a, b): return math.log((B[a + b] + .5) / (U[a] + 13))
K = {k: v for k, v in replay.key().items() if len(v) == 1}
D = replay.docs()
def runs(labels):
    out = []
    for l in labels:
        r = []
        for u, v in D[l] + [(None, '')]:
            if u in K: r.append(u)
            else:
                if len(r) > 1: out.append(r)
                r = []
    return out
def score(k, rs):
    s = n = 0
    for r in rs:
        for a, b in zip(r, r[1:]):
            if a in k and b in k: s += lp(k[a], k[b]); n += 1
    return s / n
def test(k, rs, name, seed):
    x = score(k, rs); random.seed(seed); R = []; ks, vs = list(k), list(k.values())
    for _ in range(5000):
        random.shuffle(vs); R.append(score(dict(zip(ks, vs)), rs))
    m = sum(R) / len(R); sd = (sum((r - m) ** 2 for r in R) / len(R)) ** .5
    print(f'{name}: {x:.3f}; 5,000 shuffled: mean {m:.3f}, best {max(R):.3f}, sd {sd:.3f}; z = {(x-m)/sd:.1f}; as good: {sum(r >= x for r in R)}')
tok = [u for t in D.values() for u, v in t if u]
print(f'{len(tok)} numbers; key has {len(K)} one-letter numbers covering {sum(u in K for u in tok)}')
test(K, runs(D), 'full key on all ten', 1908)
train = ['j27a', 'j27b', 'jl02a', 'jl02b']
seen = {u for l in train for u, v in D[l] if u}
KA = {u: K[u] for u in seen if u in K}
test(KA, runs([l for l in D if l not in train]), f'key from the first four only ({len(KA)} numbers) on the other six', 1909)
