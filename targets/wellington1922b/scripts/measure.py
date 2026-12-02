"""Held-out measurement (PROTOCOL.md). Usage:
  python3 -I scripts/measure.py scripts GROUPS KEY SLIPFILE LETTERPREFIX SLIPIMAGE [first_line] [last_line]
Decodes every non-red group of LETTERPREFIX (for L4: every group; the whole letter is red ink but these are the
number-letter groups) with KEY ('?' for a sign not in the key), joins them in order (D), joins the slip lines (S), and
scores S1 = matched letters (difflib matching blocks, autojunk off) / len(D). Strict words: a slip word is clean only
if every letter of it falls in a matching block. Controls: 1000 keys with the same signs and the letters randomly
permuted among them (seed 20261128); same score."""
import sys, difflib, random, re
sys.path.insert(0, sys.argv[1])
from signs import load, signs, norm_plain
_, _, gpath, kpath, spath, prefix, simg = sys.argv[:7]
lo = int(sys.argv[7]) if len(sys.argv) > 7 else None; hi = int(sys.argv[8]) if len(sys.argv) > 8 else None
key = {}
for line in open(kpath, encoding='utf-8'):
    if line.startswith('#'): continue
    p = line.rstrip('\n').split('\t'); key[p[0]] = p[1]
seq = []
for r in load(gpath):
    if not r[0].startswith(prefix + '.'): continue
    if prefix != 'L4' and 'red' in r[5].lower(): continue
    seq += signs(r[4])
words = []
for r in load(spath):
    if r[0] != simg: continue
    n = int(r[1])
    if (lo is not None and n < lo) or (hi is not None and n > hi): continue
    for w in re.split(r'[\s\-]+', r[2]):
        w = norm_plain(w)
        if w: words.append(w)
S = ''.join(words)
def score(k):
    D = ''.join(k.get(x, '?') for x in seq)
    sm = difflib.SequenceMatcher(None, D, S, autojunk=False)
    matched = [False] * len(S); tot = 0
    for b in sm.get_matching_blocks():
        tot += b.size
        for j in range(b.b, b.b + b.size): matched[j] = True
    clean = 0; pos = 0
    for w in words:
        if all(matched[pos:pos + len(w)]): clean += 1
        pos += len(w)
    return tot / len(D), clean, D
s1, clean, D = score(key)
unknown = sum(1 for x in seq if x not in key)
rng = random.Random(20261128)
sg = list(key); letters = [key[x] for x in sg]; ctrl = []
for _ in range(1000):
    rng.shuffle(letters); ctrl.append(score(dict(zip(sg, letters)))[0])
ctrl.sort()
print(f'signs {len(seq)}; unknown signs {unknown}; slip letters {len(S)}; slip words {len(words)}')
print(f'S1 {s1:.3f}; strict clean slip words {clean} of {len(words)}')
print(f'controls (1000 permuted keys): max {ctrl[-1]:.3f}, 99th pct {ctrl[989]:.3f}, median {ctrl[500]:.3f}')
print(f'PASS {s1 >= 0.80 and s1 > ctrl[-1]} (rule: S1 >= 0.80 and S1 > every control)')
print('decode:', D)
