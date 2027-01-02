"""The shifts of the number disk from the cipher numbers alone: every setting tried, no clear word, no key, no decipherment.

    python solve.py [corpus] [shuffles]     corpus: default ../../lang/corpora/es-gutenberg.txt (built by lang/corpora.py)

Bands of 26 numbers (01-26, 27-52, 53-78, 79-00), each an A-Z alphabet moved by one shift. Score = mean natural-log
probability of a letter after the two before it, inside each run. Needs numpy. The band 27-52 (blanks) and 79-00 (a second row) are left out; that they do not fit one shift is what showed their use."""
import itertools, pathlib, random, sys, unicodedata
import numpy as np
import decode
BANDS = [0, 2]        # bands searched; numbers of the other bands break the text


def model(fn):
    t = unicodedata.normalize('NFD', open(fn, encoding='utf-8').read().upper())
    a = np.array([ord(c) - 65 for c in t if 'A' <= c <= 'Z']); n = np.full((26, 26, 26), 0.1)
    np.add.at(n, (a[:-2], a[1:-1], a[2:]), 1)
    return np.log(n / n.sum(2, keepdims=True))


def prep(R):
    x = [(-1, 0)]
    for r in R:
        for c in r:
            v = int(c) if c.isdigit() else -1; v = 100 if v == 0 else v; b = (v - 1) // 26
            x.append((BANDS.index(b), (v - 1) % 26) if v > 0 and b in BANDS else (-1, 0))
        x.append((-1, 0))
    b, o = np.array(x).T; i = np.arange(2, len(b)); i = i[(b[i] >= 0) & (b[i - 1] >= 0) & (b[i - 2] >= 0)]
    return b, o, i


def solve(R, M):
    b, o, i = prep(R); best = []
    for head in itertools.product(range(26), repeat=max(0, len(BANDS) - 2)):
        k = np.array([head + t for t in itertools.product(range(26), repeat=min(2, len(BANDS)))])
        p = lambda j: (o[j] + k[:, b[j]]) % 26
        s = M[p(i - 2), p(i - 1), p(i)].mean(1); j = s.argsort()[::-1][:3]
        best += [(float(s[x]), tuple(int(y) for y in k[x])) for x in j]
    return sorted(best, reverse=True)[:3]


if __name__ == '__main__':
    fn = sys.argv[1] if len(sys.argv) > 1 else pathlib.Path(__file__).resolve().parents[2] / 'lang' / 'corpora' / 'es-gutenberg.txt'
    M = model(fn); R = [r for X in decode.runs().values() for r in X]
    print('three best settings:', [(round(s, 3), k) for s, k in solve(R, M)])
    random.seed(1); f = [c for r in R for c in r]; top = []
    for _ in range(int(sys.argv[2]) if len(sys.argv) > 2 else 20):
        random.shuffle(f); j = iter(f); top.append(solve([[next(j) for _ in r] for r in R], M)[0][0])
    print('best of', len(top), 'shuffles of the same numbers:', round(max(top), 3))
