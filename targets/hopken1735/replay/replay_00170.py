"""Own replay (not the contributor's script) of the held-out test on R0003581_00170 (3 March 1736), sent on issue #1312
on 9 Dec 2026. The key is the one filed here on 5 Dec 2026 (contributor_kvant/nyckel_full.tsv, commit 3b364f57a5e, in main;
also public as Zenodo 10.5281/zenodo.24869542 of 5 Dec); the two blind transcriptions are from Zenodo v2
(10.5281/zenodo.25002877, contributor_kvant/v2_2026-12-09/). Reports A-B agreement, the share of cipher groups the key
values, and a shuffle control: the key's values permuted among its codes 1000 times (seed 1), each decode scored with the
repository's sv-modern 5-gram letters model; z of the real key against the shuffles.
Run from the repository root: python -I targets/hopken1735/replay/replay_00170.py"""
import re, random, statistics, sys
sys.path.insert(0, '.')
from lang import lm
H = 'targets/hopken1735/contributor_kvant/'
key = {}
for l in list(open(H + 'nyckel_full.tsv', encoding='utf-8'))[1:]:
    p = l.rstrip('\n').split('\t')
    if len(p) > 1 and p[1]: key[p[0]] = p[1]
def groups(f):
    out = []
    for l in list(open(H + 'v2_2026-12-09/' + f, encoding='utf-8'))[1:]:
        out += re.findall(r'\b[12]\d{3}\b', l.split('\t', 1)[1])
    return out
A, B = groups('A_00170.tsv'), groups('B_00170.tsv')
print('groups: A', len(A), 'B', len(B), '| same position, same group:', sum(a == b for a, b in zip(A, B)))
cov = sum(g in key for g in B)
print('B groups with a value in the 5 Dec key:', cov, 'of', len(B), '(%.1f%%)' % (100 * cov / len(B)))
m = lm.load('sv-modern')
def score(k):
    t = ''.join(k.get(g, '') for g in B)
    return m.per_char(t)
real = score(key)
codes, vals = list(key), list(key.values())
rnd = random.Random(1); sc = []
for _ in range(1000):
    rnd.shuffle(vals); sc.append(score(dict(zip(codes, vals))))
mu, sd = statistics.mean(sc), statistics.pstdev(sc)
print('sv-modern per-letter score: real key %.4f; shuffles mean %.4f sd %.4f best %.4f; z = %.2f; real beats %d of 1000'
      % (real, mu, sd, max(sc), (real - mu) / sd, sum(real > s for s in sc)))
print('decode of B with the key:'); print(' '.join(key.get(g, '[%s]' % g) for g in B))
