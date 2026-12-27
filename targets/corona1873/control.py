"""Could the reading be an accident? Two tests. Python standard library only; under a minute.

1. Each key telegram is decoded with a key built from the others only: how many letters agree with its clear text?
2. The values of the key are dealt out at random to the same numbers, 5000 times. Each output, and the true one, is scored
by the best cut into Spanish words (the repository's word list)."""
import gzip, json, math, pathlib, random, re
from collections import Counter
import decode, derive_key
SAME = {t: ['10903 p. 53', '10905 p. 63'] for t in ('10903 p. 53', '10905 p. 63')}  # copies of one telegram are left out together
H = pathlib.Path(__file__).resolve().parent
U = Counter()
for w, f in json.load(gzip.open(H.parents[1] / 'lang/lexicons/es.json.gz')).items():
    if decode.fold(w) and f > 5: U[decode.fold(w)] += f
T = sum(U.values()); LOG = {w: math.log10(f / T) for w, f in U.items() if len(w) > 1 or w in 'aeouy'}


def score(s):
    best = [0] + [-1e9] * len(s)
    for i in range(1, len(s) + 1):
        best[i] = max(best[j] + LOG.get(s[j:i], -5 * (i - j)) for j in range(max(0, i - 15), i))
    return best[-1]


for src in derive_key.FILES:
    R = decode.rows(src); ids = list(dict.fromkeys(r['telegram'] for r in R)); good = total = 0
    for t in ids if len(ids) > 1 else []:
        K, _ = derive_key.build([r for r in R if r['telegram'] not in SAME.get(t, [t])])
        P = [(a, b) for r in R if r['telegram'] == t and r['clear text'][0] != '*' and len(r['cipher'].split()) == len(derive_key.letters(r['clear text'])) for a, b in zip(r['cipher'].split(), derive_key.letters(r['clear text']))]
        g = sum(K.get(a) == b for a, b in P); good += g; total += len(P); print(f'  {t}: {g} of {len(P)} letters from the other telegrams')
    if total: print(f'{src}: {good} of {total} letters ({good / total:.3f})')

for doc in decode.DOCS:
    K = {k: v for k, v in decode.key(doc).items() if len(v) == 1}; ks = list(K); random.seed(1873)
    parts = [[u for u in p.split() if u in K] for p in re.split(r'[{][^}]*[}]', decode.body(doc))]
    f = lambda k: sum(score(''.join(k[u] for u in p)) for p in parts if p)
    true = f(K); S = []
    for _ in range(5000):
        v = list(K.values()); random.shuffle(v); S.append(f(dict(zip(ks, v))))
    print(f'{doc}: key {true:.1f}; {len(S)} random keys: best {max(S):.1f}, mean {sum(S) / len(S):.1f}, as good as the key {sum(s >= true for s in S)}')
