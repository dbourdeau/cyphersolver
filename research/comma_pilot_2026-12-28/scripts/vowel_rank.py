"""Re-rank vowelkeys.py rows: letters that fall in known words after deciphering, counting only words that changed in two letters or more
(or one letter in a word under 5) and that were rare before. The random keys are the control.
usage: python -X utf8 vowel_rank.py rows.tsv vocab_dir out.tsv"""
import sys, os, re, unicodedata, collections
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import core
from core import wdf
rf, vd, of = sys.argv[1:4]
df = np.load(os.path.join(vd, 'df.npy'), mmap_mode='r'); memo = {}
def f(w):
    if w not in memo: x = core.enc(w); memo[w] = int(wdf(x, 0, len(x), df)) if len(x) >= 3 and (x >= 1).all() and (x <= 23).all() else 0
    return memo[w]
R = []; C = collections.Counter()
for l in open(rf, encoding='utf8'):
    c = l.rstrip('\n').split('\t')
    if c[2] == 'reversed' or re.search('Hébreu|Hebr|Arabe', c[3]): continue
    a = re.findall(r'[a-z]+', c[7].lower()); b = re.findall(r'[a-z]+', c[8].lower())
    if len(a) != len(b): continue
    H = {}
    for u, v in zip(a, b):
        d = sum(p != q for p, q in zip(u, v))
        if len(v) >= 4 and d >= (2 if len(v) > 4 else 1) and len(set(v)) > 2 and f(v) >= 60 and f(u) <= 6: H[v] = len(v)
    s = sum(H.values())
    if len(H) >= 2: R.append((s, len(H), c[2], c[3], c[4], c[5] + c[6], c[7], ' '.join(H))); C[c[2], min(s // 5 * 5, 25)] += 1
R.sort(key=lambda r: -r[0])
with open(of, 'w', encoding='utf8') as g:
    for r in R: g.write('\t'.join(map(str, r)) + '\n')
print(os.path.basename(rf), len(R), 'control best', max([r[0] for r in R if r[2].startswith('control')] or [0]))
