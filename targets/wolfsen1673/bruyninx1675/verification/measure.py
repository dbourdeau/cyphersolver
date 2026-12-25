"""Measure announced in protocol_fr.md. python3 -I -B measure.py KEY.tsv PAIRS.txt HEEMSKERCK_KEY.tsv (standard library only)
KEY.tsv: targets/wolfsen1673/key.tsv as at commit 2c22ba03d13 (tables 36, 44, 43, 76), before anything was added from this letter."""
import re, sys, random
from collections import Counter, defaultdict
norm = lambda s: re.sub('[^a-z]', '', s.lower()).translate(str.maketrans('jyv', 'iiu'))
KEY = defaultdict(dict)
for l in open(sys.argv[1], encoding='utf-8'):
    t, c, v = l.rstrip('\n').split('\t')[:3]
    if t.isdigit() and len(v) == 1: KEY[t].setdefault(int(c), norm(v))
H = {}
for l in open(sys.argv[3], encoding='utf-8'):
    c, v = l.rstrip('\n').split('\t')[:2]
    if c.isdigit() and len(v.split('/')[0]) == 1: H[int(c)] = norm(v)
W, drop, codes = [], [], []
for l in open(sys.argv[2], encoding='utf-8'):
    if l[0] == '#': continue
    lab, *ws = l.split()
    for w in ws:
        d, g = w.split('=', 1)
        if g == '~': continue
        if g[0] == '<': codes.append((lab, d, g)); continue
        W.append((lab, [int(x) for x in d.split('.')], g))
M = [w for w in W if '?' not in w[2] and len(w[1]) == len(norm(w[2]))]
drop = [w for w in W if w not in M]
P = [(n, e) for _, ns, g in M for n, e in zip(ns, norm(g))]
ALLN = [n for _, ns, _ in W for n in ns]; ALLG = ''.join(norm(g) for *_, g in W)
def main(k): return sum(k.get(n) == e for n, e in P) / len(P)
def lcs(k):
    a = [k.get(n, '#') for n in ALLN]; prev = [0] * (len(ALLG) + 1)
    for x in a:
        cur = [0]
        for j, y in enumerate(ALLG): cur.append(prev[j] + 1 if x == y else max(prev[j + 1], cur[j]))
        prev = cur
    return prev[-1] / max(len(ALLN), len(ALLG))
def show(name, k):
    r = random.Random(275); ks, a, b = list(k), [], []
    for _ in range(200):
        v = list(k.values()); r.shuffle(v); s = dict(zip(ks, v)); a.append(main(s)); b.append(lcs(s))
    cov = [(n, e) for n, e in P if n in k]; ok = sum(k[n] == e for n, e in cov)
    print(f'{name}: letters {ok} of {len(P)} ({main(k):.3f}); on the {len(cov)} numbers the table has {ok}; 200 shuffled: mean {sum(a)/200:.3f}, best {max(a):.3f}'
          f' | all words, common subsequence {lcs(k):.3f}; best shuffled {max(b):.3f}')
print(f'{len(W)} words in letters, {len(ALLN)} numbers; measured {len(M)} words, {len(P)} numbers; {len(codes)} word codes not counted')
print('left out (unequal length or doubtful letter):', *(f'{l} {".".join(map(str, n))}={g}' for l, n, g in drop), sep='\n   ')
show('table 76', KEY['76'])
print('misses:', *(f'{l} {".".join(map(str, ns))} gives {"".join(KEY["76"].get(n, "#") for n in ns)}, decipherment {g}' for l, ns, g in M if [KEY['76'].get(n) for n in ns] != list(norm(g))), sep='\n   ')
print('For comparison:')
for t in ('44', '36', '43'): show('table ' + t, KEY[t])
show('heemskerck1675', H)
bad = [w for w in W if '?' in w[2] or [KEY['76'].get(n) for n in w[1]] != list(norm(w[2]))]
n = len(W) + len(codes)
print(f'Words: {n - len(bad)} of {n} written as in the decipherment or word codes with their gloss; not: ' + ', '.join(w[2] for w in bad))
print('numbers of table 76 used here:', *(f'{a}={KEY["76"].get(a, "#")}({c})' for a, c in sorted(Counter(ALLN).items())))
