"""Re-run of the continuous-index solver posted in issue #2037 (jgs), with the repository's French corpus.

The search routine (crad) and the scoring are the author's, unchanged. Only the language model differs: the
author's five Project Gutenberg books are replaced by lang/corpora/fr-gutenberg.txt (fetched by
`python -m lang.corpora fr-gutenberg`). The printed markers are used only to infer the period 37 and are then
ignored. No plaintext, opening or key is supplied.  Usage: python -X utf8 rerun_local.py <fr-gutenberg.txt> [seed]
"""
import re, sys, unicodedata
from pathlib import Path
import numpy as np

def numbers(s):
    return np.frombuffer(s.lower().encode('ascii'), dtype=np.uint8).astype(np.int32) - 97
def text(x):
    return ''.join(chr(65 + int(i)) for i in x)
def corpus(file):
    raw = Path(file).read_text(encoding='utf-8')
    return numbers(re.sub('[^a-z]', '', unicodedata.normalize('NFD', raw.lower().replace('œ', 'oe').replace('æ', 'ae'))))
def model(file):
    s = corpus(file)
    prob = [np.array([1 / 26])]
    for d in range(1, 5):
        h = np.zeros(len(s) - d + 1, dtype=np.int32)
        for j in range(d):
            h = h * 26 + s[j:j + len(h)]
        c = np.bincount(h, minlength=26 ** d)
        prob.append((c + 10 * np.tile(prob[-1], 26)) / (10 + np.repeat(c.reshape(-1, 26).sum(axis=1), 26)))
    return [np.log(p) for p in prob]
def score(x):
    h = ((x[:, :-3] * 26 + x[:, 1:-2]) * 26 + x[:, 2:-1]) * 26 + x[:, 3:]
    return lm[4][h].sum(axis=1)
def crad(s, k, n=96, seed=1909):
    rng = np.random.default_rng(seed)
    idx = np.arange(len(s)) % k
    opts = np.arange(26, dtype=np.int32)
    weights = lm[1][(s[:, None] + opts) % 26]
    prior = np.array([weights[idx == j].sum(0) for j in range(k)])
    keys = rng.integers(0, 26, (n, k), dtype=np.int32)
    keys[:n // 2] = (prior + 1.6 * rng.gumbel(size=(n // 2, k, 26))).argmax(2)
    for it in range(30):
        d = min(4, 2 + it // 3)
        temp = 2.4 * max(0, 1 - it / 26)
        for j in rng.permutation(k):
            a = np.where(idx == j)[0]
            starts = (a[:, None] - np.arange(d)).ravel()
            starts = starts[(starts >= 0) & (starts + d <= len(s))]
            col = starts + (j - starts) % k
            h = np.zeros((n, len(starts)), dtype=np.int32)
            x = (s + keys[:, idx]) % 26
            for i in range(d):
                h = 26 * h + x[:, starts + i]
            m = (26 ** (d - 1 - col + starts)).astype(np.int32)
            ix = h[:, :, None] + m[None, :, None] * ((s[col, None] + opts) % 26 - x[:, col, None])
            w = lm[d][ix].sum(axis=1)
            keys[:, j] = (w + temp * rng.gumbel(size=w.shape)).argmax(axis=1)
    y = (s + keys[:, idx]) % 26
    win = np.argmax(score(y))
    print('Best of', n, 'starts. Same key at finish', int(np.all(keys == keys[win], axis=1).sum()))
    print('Key', *keys[win])
    print(text(y[win]))

groups = """1 Agdtpkeonlpw 13 ibfzenyrz 22 dtcmzjwgrod 33 yqanrkyobqrg
8 iqoshkjczkajayhpc 25 dogakyeyypqdkzalfnnw 8 bbncrxmgwgalfzcc
24 qhmbnlnwmfbnevqmr 4 lyeesbargprynjaq 20 bjqacrybehlwhy
34 aahfialxsnwhbakgicm 17 kper""".lower().split()
pos = list(map(int, groups[::2]))
jumps = [a + len(t) - b for a, t, b in zip(pos, groups[1::2], pos[1:])]
period = max(set(jumps) - {0}, key=jumps.count)
print('Index differences', jumps, 'period', period)
lm = model(sys.argv[1])
crad(numbers(''.join(groups[1::2])), period, seed=int(sys.argv[2]) if len(sys.argv) > 2 else 1909)
