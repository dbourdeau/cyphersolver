"""Ciphertext-only recovery of the figure key, as first done on 2 Dec 2026.

    python scripts/solve.py        (from targets/musty1864; needs /usr/share/dict/words)

Tokens: words holding at least one figure 1-9 to which both blind readers gave the same first reading (agreement
"exact"), as reader A
wrote them; tokens with a bracketed alternative are left out. Letters are taken as plain. A hill-climb assigns a letter to each
figure to maximise the number of decoded tokens found in the word list (/usr/share/dict/words, Webster's Second,
"web2", plus "a" and "i"); 40 random starts, seed 1. Then, for each figure, the best score with any other letter.
Standard library only.
"""
import collections, csv, pathlib, random, re, string
HERE = pathlib.Path(__file__).resolve().parent.parent
words = {w.strip().lower() for w in open('/usr/share/dict/words', encoding='utf-8') if w.strip()} | {'a', 'i'}
toks = []
for r in csv.DictReader(open(HERE / 'transcription_musty1864.tsv', encoding='utf-8'), delimiter='\t',
                        quoting=csv.QUOTE_NONE):
    if r['agreement'] != 'exact':
        continue
    t = re.sub(r'\^.*', '', r['reader_a'].replace('ş', 's').lower())
    t = re.sub(r'[.,;:"\'=\-]+$', '', t)
    if any(c.isdigit() for c in t) and re.fullmatch(r'[a-z0-9]+', t) and not re.fullmatch(r'\d+', t):
        toks.append(t)
DIG = '123456789'
def score(m):
    tr = str.maketrans(m)
    return sum(1 for t in toks if t.translate(tr) in words)
random.seed(1)
found, best = collections.Counter(), None
for _ in range(40):
    m = {d: random.choice(string.ascii_lowercase) for d in DIG}
    s, up = score(m), True
    while up:
        up = False
        for d in DIG:
            for L in string.ascii_lowercase:
                if L == m[d]:
                    continue
                old, m[d] = m[d], L
                s2 = score(m)
                if s2 > s:
                    s, up = s2, True
                else:
                    m[d] = old
    k = ''.join(m[d] for d in DIG)
    found[(k, s)] += 1
    if best is None or s > best[1]:
        best = (k, s)
print('agreed tokens holding figures:', len(toks))
for (k, s), n in found.most_common(5):
    print('key 1-9 =', k, 'score', s, 'of', len(toks), 'in', n, 'of 40 starts')
m = dict(zip(DIG, best[0]))
for d in DIG:
    alt = max((score({**m, d: L}), L) for L in string.ascii_lowercase if L != m[d])
    print(d, '=', m[d], ': best other letter', alt[1], 'scores', alt[0])
