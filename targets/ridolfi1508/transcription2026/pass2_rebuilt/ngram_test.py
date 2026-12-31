#!/usr/bin/env python3
"""Letter-sequence test of KEY_UNIFIED on a transcription of Ridolfi cc. 3r-4r, against permuted keys.

Written on 30 December 2026, after the results of 25 December were known: NOT pre-registered.
It replaces eval_blind.py, which I no longer have, and does not reproduce its figures (other language model).

Decode: each sign -> its key value, v->u, j->i. '[...]' signs, labels without a value and dual candidates
(labelA/labelB) give nothing and break the letter sequence. Score: mean natural-log probability per letter
in a letter 3-gram and 4-gram model (interpolated absolute discounting, d = 0.75). Model text: 400,000 words
drawn by frequency from the project's Italian word list (lang/lexicons/it.json.gz), written without spaces.
Two controls, 200 shuffled keys each, p = (controls at least as good + 1) / 201:
  free         the 137 key values shuffled among the 137 labels;
  same length  a value only changes place with values of the same number of letters.
The free control was run first and favours the shuffled keys: it puts whole words of the key ("quando",
"cardinalediroano") on frequent signs, and those words score as good Italian whatever the text is. The
same-length control was added after that result was seen. Both are reported.
Also: runs of four or more consonants per 1,000 letters (h counted as a consonant).

Usage: ngram_test.py TRANSCRIPTION.txt KEY_UNIFIED.tsv it.json.gz OUT.json"""
import sys, re, gzip, json, math, random, statistics as st
from collections import Counter
tr, keyf, lex, out = sys.argv[1:5]
SEED = 20261230
key = {}
for l in open(keyf, encoding='utf-8'):
    if l.strip() and not l.startswith('#'):
        f = l.rstrip('\n').split('\t'); key[f[0]] = f[1]
lines = [m.group(2).split() for m in (re.match(r'(p\d[ab]?_L\d+): (.*)$', l) for l in open(tr, encoding='utf-8')) if m]

def norm(s): return re.sub('[^a-z]', '', s.lower().replace('v', 'u').replace('j', 'i'))
W = json.load(gzip.open(lex)); words = [w for w in W if norm(w)]
text = ''.join(norm(w) for w in random.Random(SEED).choices(words, weights=[W[w] for w in words], k=400000))

class LM:
    def __init__(s, n):
        s.n = n; s.c = [Counter(text[i:i+k] for i in range(len(text)-k+1)) for k in range(1, n+1)]
        s.t = [Counter() for _ in range(n)]; s.d = [Counter() for _ in range(n)]
        for k in range(1, n):
            for g, v in s.c[k].items(): s.t[k][g[:-1]] += v; s.d[k][g[:-1]] += 1
        s.memo = {}
    def p(s, g):
        if g in s.memo: return s.memo[g]
        k = len(g)
        if k == 1: r = (s.c[0][g] + 1) / (len(text) + 26)
        else:
            low = s.p(g[1:]); h = g[:-1]; T = s.t[k-1][h]
            r = low if not T else (max(s.c[k-1][g] - .75, 0) + .75 * s.d[k-1][h] * low) / T
        s.memo[g] = r; return r
    def score(s, chunks):
        tot = n = 0
        for x in chunks:
            for i in range(len(x)):
                tot += math.log(s.p(x[max(0, i-s.n+1):i+1])); n += 1
        return tot / n

def decode(k):
    r = []
    for toks in lines:
        cur = ''
        for t in toks:
            v = None if t.startswith('[') or '/' in t else k.get(t)
            if v is None:
                if cur: r.append(cur)
                cur = ''
            else: cur += norm(v)
        if cur: r.append(cur)
    return r
def clusters(ch):
    n = sum(map(len, ch)); c = sum(len(re.findall('[bcdfghlmnpqrstxz]{4,}', x)) for x in ch); return c, n
lm3, lm4 = LM(3), LM(4)
labels, vals = list(key), list(key.values())
def measure(k):
    ch = decode(k); c, n = clusters(ch); return lm3.score(ch), lm4.score(ch), 1000 * c / n, c, n
real = measure(key)
def shuffled(kind, rng):
    if kind == 'free':
        v = vals[:]; rng.shuffle(v); return dict(zip(labels, v))
    k = {}
    for n in sorted({len(norm(v)) for v in vals}):
        lab = [l for l in labels if len(norm(key[l])) == n]; v = [key[l] for l in lab]; rng.shuffle(v); k.update(zip(lab, v))
    return k
res = {'signs': sum(map(len, lines)), 'letters': real[4], 'consonant runs >=4': real[3]}
for kind in ('free', 'same length'):
    rng = random.Random(SEED); ctl = [measure(shuffled(kind, rng)) for _ in range(200)]; res[kind + ' control'] = r = {}
    for i, nm in ((0, '3-gram log-prob per letter'), (1, '4-gram log-prob per letter'), (2, 'consonant runs >=4 per 1000')):
        c = [x[i] for x in ctl]; hit = sum(x <= real[i] for x in c) if i == 2 else sum(x >= real[i] for x in c)
        r[nm] = {'key': round(real[i], 3), 'control mean': round(st.mean(c), 3), 'control best': round(min(c) if i == 2 else max(c), 3),
                 'z': round((real[i] - st.mean(c)) / st.stdev(c), 2), 'p': round((hit + 1) / 201, 3)}
json.dump(res, open(out, 'w'), indent=1); print(json.dumps(res, indent=1))
