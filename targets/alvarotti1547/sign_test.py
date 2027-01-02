"""Do the word signs hold where they were not learned?
The word signs below are taken out of the key. On c. 626r alone each is left open, and the alignment says which letters it
covers; the value seen most often (at least twice) is kept. The key so made is then counted on c. 626v and 627v, which took
no part, beside the key without these signs and beside 100 shuffles of their values.  python3 sign_test.py   (some minutes)"""
import collections, multiprocessing, random
from align import align, figures, load_key, load_reading, status, words
SIGNS = '33 36 62 71 72 73 74 77 78 79 81 82 84 85 86 87 88 89 91 92 93'.split()
key, R = load_key(), load_reading()
F = {c: figures(c) for c in (626, 627)}
H = next(i for i, r in enumerate(words(F[626], key, R)) if r[4].startswith('626v'))
text = ''.join(w for w, _ in R[:H])
page1 = [f for f in F[626] if f[2].startswith('626r')]


def score(k):
    return [sum(status(r, k) != 'no' for r in words(F[c], k, R)[H:]) for c in (626, 627)]


base = {u: v for u, v in key.items() if u not in SIGNS}
known = dict(base)
print(f'c. 626r: words 1-{H}; c. 626v: {len(R) - H} words')
while True:
    seen = collections.defaultdict(collections.Counter)
    for a, b, u, p, q in align(page1, text, known, free=[u for u in SIGNS if u not in known]):
        if u in SIGNS and u not in known:
            seen[u][text[p:q]] += 1
    top = sorted(((c.most_common(1)[0][1] ** 2 / sum(c.values()), u) for u, c in seen.items() if c.most_common(1)[0][1] > 1), reverse=True)[:3]
    if not top:
        break
    for _, u in top:
        v, n = seen[u].most_common(1)[0]
        known[u] = [v]
        print(f'learned on 626r: {u} = {v} ({n} of {sum(seen[u].values())})', 'as in key.tsv' if v in key[u] else f'key.tsv has {key[u]}')
print('not learned:', ', '.join(u for u in SIGNS if u not in known))
print('words given on 626v, 627v: without the word signs', score(base), '; learned on 626r', score(known), '; key.tsv', score(key), flush=True)
random.seed(1)


def shuffled(v):
    return score({**base, **dict(zip(SIGNS, v))})


trials = [random.sample([key[u] for u in SIGNS], len(SIGNS)) for _ in range(100)]
with multiprocessing.get_context('fork').Pool(8) as pool:
    S = pool.map(shuffled, trials)
print('100 shuffles: best', [max(s[i] for s in S) for i in (0, 1)], 'mean', [round(sum(s[i] for s in S) / 100, 1) for i in (0, 1)])
