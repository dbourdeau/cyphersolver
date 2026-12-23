"""Controls for the reading of 26 July 1864: repeats, each word from the other fourteen, shuffled signs, planted messages.

    python controls/controls.py TEXT      TEXT = Arrangoiz 1871-72 (mejicodesde1808h34arra), source of the planted passages
"""
import collections, math, random, re, sys, unicodedata
import solve as S

BEAM = 20000
where, count, value = collections.defaultdict(set), collections.Counter(), {}
for k, g in S.WORDS:
    for i, s in enumerate(g):
        where[s].add(k)
        count[s] += 1
        if k in S.CLAIM:
            assert value.get(s, S.CLAIM[k][i]) == S.CLAIM[k][i], s
            value[s] = S.CLAIM[k][i]
rep = [s for s in value if len(where[s]) > 1]
print(f'{sum(count.values())} signs, {len(count)} different, {len(value)} with a value (l of la included), no conflict')
print(f'{len(rep)} values stand in two or more words and cover {sum(count[s] for s in rep)} signs; {len(value) - len(rep)} in one word')

print('\neach word on the key from the other fourteen')
for k, g in S.USE:
    m = {}
    for k2, g2 in S.USE:
        if k2 != k:
            m.update(zip(g2, S.CLAIM[k2]))
    fits = [(lp, w) for lp, w in S.BYLEN[len(g)] if all(m.get(s) in (None, c) for s, c in zip(g, w))
            and all(w[g.index(s)] == w[i] for i, s in enumerate(g))]
    a, b = (S.CLAIM.get(x, x) for x in S.NB[k])
    sc = sorted(((lp + (S.pair(a, w) if a else 0) + (S.pair(w, b) if b else 0), w) for lp, w in fits), reverse=True)
    share = 1 / sum(math.exp(x - y) for x, _ in sc for y, w in sc if w == S.CLAIM[k])
    print(f'  {S.CLAIM[k]:10s}{"".join(m.get(s, "_") for s in g):10s} {len(sc):3d} fit, share {share:.2f}: {" ".join(w for _, w in sc[:6])}')

random.seed(1)
print('\nreading, beam', BEAM, ':', round(S.solve(S.USE, BEAM, 1, S.NB)[0][0], 1))
flat, got = [s for _, g in S.USE for s in g], []
for _ in range(30):
    x = flat[:]
    random.shuffle(x)
    it = iter(x)
    st = S.solve([(k, [next(it) for _ in g]) for k, g in S.USE], BEAM, 1, S.NB)
    got.append(round(st[0][0], 1) if st else None)
print('signs shuffled 30 times: no filling', got.count(None), 'times; best scores of the others', [x for x in got if x is not None])

with open(sys.argv[1], encoding='utf-8', errors='replace') as f:
    t = unicodedata.normalize('NFD', f.read().lower())
t = ''.join(c for c in t if unicodedata.category(c) != 'Mn')
TOK = re.findall(r'[a-z]+', re.sub(r'-\s*\n\s*', '', t))
MASK = [int(c) for c in '0001000000111001000010001001110011111']      # clear and cipher words in runs like the letter's


def plant(alpha=2.6):
    """A passage enciphered with a growing stock of signs per letter, about as many different signs as in the letter."""
    while True:
        i = random.randrange(20000, len(TOK) - 60)
        p = TOK[i:i + 45]
        if all(w in S.LEX for w in p):
            break
    stock, n = collections.defaultdict(list), [0]

    def enc(c):
        L = stock[c]
        if random.random() < alpha / (len(L) + alpha):
            n[0] += 1
            L.append(f'q{n[0]}')
            return L[-1]
        L.append(random.choice(L))
        return L[-1]
    name = {j: f'W{j}' for j, m in enumerate(MASK) if m}
    words = [(name[j], [enc(c) for c in p[j]]) for j in name]
    nb = {name[j]: (name.get(j - 1, p[j - 1]), name.get(j + 1, p[j + 1])) for j in name}
    return words, nb, {name[j]: p[j] for j in name}


right = total = whole = 0
for _ in range(24):
    words, nb, truth = plant()
    st = S.solve(words, BEAM, 1, nb)
    g = sum(st[0][2][k] == v for k, v in truth.items()) if st else 0
    right, total, whole = right + g, total + len(truth), whole + (g == len(truth))
print(f'24 planted passages: {right} of {total} words right, {whole} passages wholly right')
