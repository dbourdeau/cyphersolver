"""KSV (catalogue 5918): rerun of the contributor's search over the cipher family, with shuffled texts as controls.

Family (issue #2052): set aside one letter or none (51 choices), reverse the consecutive pairs, subtract two shifts in
alternate blocks (block width 1-25, 26 x 26 shifts). 861,900 settings, ranked by a four-letter model of French built from
the corpus file given on the command line. The control runs the same search on random orders of the same 50 letters.

    python -X utf8 targets/figaro1885ksv/search_control.py lang/corpora/fr-gutenberg.txt [shuffles]
"""
import random
import re
import sys
import unicodedata
from pathlib import Path

import numpy as np

import decode


def model(path):
    t = Path(path).read_text(encoding='utf-8').lower().replace('œ', 'oe').replace('æ', 'ae')
    t = re.sub('[^a-z]', '', unicodedata.normalize('NFD', t))
    x = np.frombuffer(t.encode(), dtype=np.uint8).astype(np.int64) - 97
    prev = np.full(1, 1 / 26)
    for d in range(1, 5):
        h = np.zeros(len(x) - d + 1, dtype=np.int64)
        for j in range(d):
            h = h * 26 + x[j:j + len(h)]
        c = np.bincount(h, minlength=26 ** d).astype(float)
        ctx = c.reshape(-1, 26).sum(1).repeat(26)
        prev = (c + 10 * np.tile(prev, 26)) / (ctx + 10)
    return np.log(prev)


A, B = (g.ravel() for g in np.meshgrid(np.arange(26), np.arange(26), indexing='ij'))


def search(s, lm):
    """Every setting: (mean log-probability per four letters, omitted letter or 0, width, first shift, second shift)."""
    out, n = [], 0
    for omit in range(51):
        k = [c for i, c in enumerate(s) if i + 1 != omit]
        k = np.array([k[i ^ 1] if (i ^ 1) < len(k) else k[i] for i in range(len(k))])
        for w in range(1, 26):
            odd = (np.arange(len(k)) // w) % 2
            p = (k - np.where(odd, B[:, None], A[:, None])) % 26
            h = ((p[:, :-3] * 26 + p[:, 1:-2]) * 26 + p[:, 2:-1]) * 26 + p[:, 3:]
            sc = lm[h].mean(1)
            n += len(sc)
            for j in np.argsort(-sc)[:3]:
                out.append((float(sc[j]), omit, w, int(A[j]), int(B[j]), ''.join(chr(97 + c) for c in p[j])))
    return sorted(out, reverse=True), n


if __name__ == '__main__':
    lm = model(sys.argv[1])
    s = [ord(c) - 65 for c in decode.body()]
    top, n = search(s, lm)
    print(n, 'settings')
    for r in top[:5]:
        print('%.3f omit %d width %d shifts %d %d %s' % r)
    rng, best = random.Random(5918), []
    for _ in range(int(sys.argv[2]) if len(sys.argv) > 2 else 20):
        t = s[:]
        rng.shuffle(t)
        best.append(search(t, lm)[0][0][0])
    print('shuffled controls:', len(best), 'best %.3f mean %.3f' % (max(best), sum(best) / len(best)))
