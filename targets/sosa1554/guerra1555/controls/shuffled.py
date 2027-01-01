#!/usr/bin/env python3
"""The key against 1000 shuffled keys. Standard library, seeded.   python shuffled.py SPANISH_TEXT ... > SHUFFLED.txt   (from the controls folder)
The values of the bases are permuted among the bases, those of the five marks among the marks, those of the bare signs among the bare signs.
The word signs (G, D, X) and the cancelled h: are left out and break the text. Score = mean over all 4-letter sequences of
log10((count + 0.01) / (N + 0.01 * 26**4)), the counts from the Spanish texts given (none of them is this account). u = v, i = j = y."""
import collections, math, random, re, sys, unicodedata
from pathlib import Path
SEED, N = 20270101, 1000
H = Path(__file__).resolve().parent
K = collections.defaultdict(dict)
for l in (H.parent / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:]:
    k, s, v = l.split('\t')[:3]
    K[k][s] = v


def norm(s):
    s = ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if 'a' <= c <= 'z' or c == ' ')
    return s.replace('v', 'u').replace('j', 'i').replace('y', 'i').replace(' ', '')


toks = []
for l in (H.parent / 'transcription.txt').read_text(encoding='utf-8').splitlines():
    if l[0] != '#':
        toks += re.sub(r'\{[^}]*\}', ' ', l).split()[1:]


def decode(bare, base, mark):
    out = []
    for t in toks:
        out.append(' ' if t in K['word'] or t in K['null'] else bare[t] if t in bare else base[t[:-1]] + mark[t[-1]])
    return [norm(p) for p in ''.join(out).split()]


def grams(ps):
    return [p[i:i + 4] for p in ps for i in range(len(p) - 3)]


C, seen = collections.Counter(), []
for f in sys.argv[1:]:
    t = Path(f).read_text(encoding='utf-8')
    t = '\n'.join(l for l in t.splitlines() if not l.startswith('#') and '](' not in l)
    w = norm(t)
    C.update(grams([w]))
    seen.append(f"  {'/'.join(Path(f).parts[-3:])}: {len(w)} letters")
tot = sum(C.values())


def score(ps):
    g = grams(ps)
    return sum(math.log10((C[x] + .01) / (tot + .01 * 26 ** 4)) for x in g) / len(g)


def shuf(d, r):
    v = list(d.values())
    r.shuffle(v)
    return dict(zip(d, v))


r = random.Random(SEED)
real = score(decode(K['bare'], K['base'], K['mark']))
S = [score(decode(shuf(K['bare'], r), shuf(K['base'], r), shuf(K['mark'], r))) for _ in range(N)]
m = sum(S) / N
sd = (sum((x - m) ** 2 for x in S) / N) ** .5
print('Shuffled keys. Written by shuffled.py.\nSpanish texts:\n' + '\n'.join(seen))
print(f'{tot} sequences of 4 letters; seed {SEED}\nkey {real:.3f}; {N} shuffled keys: best {max(S):.3f}, mean {m:.3f}, sd {sd:.3f}; as good or better: {sum(x >= real for x in S)}')
