"""Blind check of the key: the solver gets only the signs of transcription.txt. It is told that a/b is row a, place b of a table
whose rows are one alphabet of 28 letters, each begun at some letter, and it looks for the 12 first letters that make the text most
like Russian (mean log frequency of four letters in a row). It does not know that they make a word.
    python solve.py [shuffles]          numpy; about 20 seconds for 100 shuffles
The language model is made from ../psrriga1912/rules_1901.txt and page26_1901.txt (the key book of that target: rules for
railway passengers, 1901, old spelling turned into the 28 letters), so nothing outside the repository is needed. It is small; a model of novels gives a wider gap (NOTES.md)."""
import pathlib, random, re, sys
import numpy as np
H = pathlib.Path(__file__).resolve().parent
rows = lambda n: [l.split('\t') for l in (H / n).read_text(encoding='utf-8').splitlines() if l and not l.startswith('#')]
AB = 'абвгдежзиклмнопрстуфхцчшщыюя'
N = len(AB)
TRUE = np.array([AB.index(r[1]) for r in rows('key.tsv') if r[0].isdigit()])


def model():
    t = ''.join((H.parent / 'psrriga1912' / f).read_text(encoding='utf-8') for f in ('rules_1901.txt', 'page26_1901.txt')).lower()
    t = re.sub(r'^#.*$', '', t, flags=re.M)
    for a, b in ('ѣе', 'іи', 'йи', 'ѳф', 'ёе', 'ѵи', 'эе'):
        t = t.replace(a, b)
    x = np.array([AB.index(c) for c in re.sub(f'[^{AB}]', '', t)])
    print(len(x), 'letters in the model')
    p = np.full(N, 1 / N)                                   # each order backs off to the one below it
    for n in range(1, 5):
        idx = sum(x[i:len(x) - n + 1 + i] * N ** (n - 1 - i) for i in range(n))
        c = np.bincount(idx, minlength=N ** n).reshape(-1, N).astype(float)
        low = np.tile(p.reshape(-1, N), (len(c) // max(1, p.size // N), 1)) if n > 1 else p.reshape(1, N)
        p = ((c + 4 * low) / (c.sum(1, keepdims=True) + 4)).reshape(-1)
    return np.log(p).reshape((N,) * 4)


LM = model()
SEG = [[(int(a) - 1, int(b) - 1 if b != '#' else None) for a, b in re.findall(r'(\d+)/(\d+|#)', r[1])] for r in rows('transcription.txt')]


def fours(segs):
    q = np.array([s[i:i + 4] for s in segs for i in range(len(s) - 3) if all(b is not None for _, b in s[i:i + 4])])
    return q[:, :, 0], q[:, :, 1]


def score(K, R, C):
    x = (K[R] + C) % N
    return float(LM[x[:, 0], x[:, 1], x[:, 2], x[:, 3]].mean())


def climb(R, C, rnd, starts):
    """Change one row at a time to its best letter until nothing gets better; best of `starts` random beginnings."""
    best, used = (-99, None), sorted(set(R.ravel()))
    for _ in range(starts):
        K = np.array([rnd.randrange(N) for _ in range(12)])
        cur, go = score(K, R, C), True
        while go:
            go = False
            rnd.shuffle(used)
            for r in used:
                sc = []
                for v in range(N):
                    K[r] = v
                    sc.append(score(K, R, C))
                K[r] = v = int(np.argmax(sc))
                if sc[v] > cur + 1e-9:
                    cur, go = sc[v], True
        if cur > best[0]:
            best = (cur, K.copy())
    return best


word = lambda K: ''.join(AB[i] for i in K)
text = lambda K, segs: ' | '.join(''.join('?' if b is None else AB[(K[a] + b) % N] for a, b in s) for s in segs)
same = lambda K: int((K == TRUE).sum())
rnd = random.Random(1911)
R, C = fours(SEG)
print(f'the key of key.tsv            {score(TRUE, R, C):.3f}  {word(TRUE)}')
b = climb(R, C, rnd, 40)
print(f'found from all signs          {b[0]:.3f}  {word(b[1])}  {same(b[1])} of 12 letters\n   {text(b[1], SEG)}')
h = climb(*fours(SEG[5:]), rnd, 40)                         # the address only
print(f'found from stretches 6-10     {h[0]:.3f}  {word(h[1])}  {same(h[1])} of 12 letters; it reads stretches 1-5 as\n   {text(h[1], SEG[:5])}')
n = int(sys.argv[1]) if len(sys.argv) > 1 else 100
flat, res = [x for s in SEG for x in s], []
for _ in range(n):                                          # the same search on the signs in a random order
    f = flat[:]
    rnd.shuffle(f)
    it = iter(f)
    res.append(climb(*fours([[next(it) for _ in s] for s in SEG]), rnd, 12)[0])
res = np.array(res)
print(f'{n} shuffled orders          mean {res.mean():.3f}, sd {res.std():.3f}, best {res.max():.3f}; the true order is {(b[0] - res.mean()) / res.std():.1f} sd above the mean')
