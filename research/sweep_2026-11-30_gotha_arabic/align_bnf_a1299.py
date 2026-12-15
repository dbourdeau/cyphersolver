"""Align the Paris (BnF Arabe 2764 view 76) sign lines with the Gotha A 1299 rows (106r, 106v).
Reads A1299_tokens_v2.txt and BnF2764_view76_tokens.txt. Run: python -I align_bnf_a1299.py
Both transcriptions are one reader's hand reading; the reader had seen the other copy first. Strokes are merged into
blocks. Strict = exact token match; loose treats the hooked 4 and the S sign as one glyph class (my guess: same shape).
Null: shuffle the Paris tokens of the line 5000 times, same ratio.
"""
import random
from difflib import SequenceMatcher


def load(fn):
    d = {}
    for l in open(fn, encoding='utf8'):
        if l.startswith('#') or not l.strip():
            continue
        k, t = l.rstrip('\n').split('\t')
        d[k] = t.split()
    return d


def norm(ts, loose=False):
    out, cur = [], 0
    for t in ts:
        if t.startswith('x_'):
            continue
        if set(t) == {'|'}:
            cur += len(t)
            continue
        if cur:
            out.append('|' * cur)
            cur = 0
        out.append('4' if (loose and t == 'S') else t)
    if cur:
        out.append('|' * cur)
    return out


A = load('A1299_tokens_v2.txt')
P = load('BnF2764_view76_tokens.txt')
pairs = [('106r_r1', 'A'), ('106r_r2', 'B'), ('106r_r3', 'C'), ('106v_r1', 'D'), ('106v_r3', 'E'), ('106r_r1', 'D'), ('106v_r1', 'A')]
random.seed(3)
for loose in (False, True):
    print(('LOOSE (4 = S)' if loose else 'STRICT'), '=' * 40)
    for a, p in pairs:
        X, Y = norm(A[a], loose), norm(P[p], loose)
        sm = SequenceMatcher(None, X, Y, autojunk=False)
        r = sm.ratio()
        null = []
        for _ in range(5000):
            s = Y[:]
            random.shuffle(s)
            null.append(SequenceMatcher(None, X, s, autojunk=False).ratio())
        m = sum(null) / len(null)
        sd = (sum((x - m) ** 2 for x in null) / len(null)) ** .5
        pv = sum(1 for x in null if x >= r) / len(null)
        blocks = [' '.join(X[i:i + n]) for i, j, n in sm.get_matching_blocks() if n >= 3]
        print(f'A1299 {a} vs Paris {p}: ratio {r:.2f}  null {m:.2f}+-{sd:.2f}  P={pv:.4f}  tokens {len(X)}/{len(Y)}')
        if blocks:
            print('    shared stretches (>=3 tokens):', blocks)
