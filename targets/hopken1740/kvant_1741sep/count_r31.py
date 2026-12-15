"""Round 32 (9 Dec 2026): count Viktor Kvant's marked reading of the ten bare pages R0003636_00090L-00095L (PR #1636).
A word marked sure by him is read. A word he marks context_only is read here only when every context-only group in it
has a value confirmed in this folder's key_1741.tsv (built from the 1740 glosses before his work) and the key's output
is the word; probable, supplied and hole words are holes.
Run from the repository root: python targets/hopken1740/kvant_1741sep/count_r31.py"""
import csv, re, pathlib
from collections import Counter
H = pathlib.Path(__file__).resolve().parent
P = H / 'r31_2026-12-09'
K = {}
for l in open(H.parent / 'key_1741.tsv', encoding='utf8'):
    if l.startswith('#'):
        continue
    p = l.rstrip('\n').split('\t')
    if len(p) >= 5:
        K[p[0]] = (p[1], p[4])
prov = {r['code']: r['provenance'] for r in csv.DictReader(open(P / 'key_hopken_1741_provenance.tsv', encoding='utf8'), delimiter='\t')}
R = list(csv.DictReader(open(P / 'reading_10pages_marked.tsv', encoding='utf8'), delimiter='\t'))
D = {}
for r in csv.DictReader(open(P / 'bare_10pages_D.tsv', encoding='utf8'), delimiter='\t'):
    D.setdefault(r['page'], []).extend(t for t in re.sub(r'\[PLAIN:[^\]]*\]', ' ', r['text']).split() if t.isdigit())


def n(s):
    s = s.lower().replace('w', 'v').replace('å', 'a').replace('ä', 'a').replace('ö', 'o').replace('é', 'e')
    return re.sub('[^a-z]', '', s)


Dall = sum(D.values(), [])
Rall = [g for r in R for g in r['groups'].split()]
# the two files put 93L-93R and 94R-95L in a different order: compare the group runs as blocks
print('replay (same groups, same order within each dispatch):', sorted(map(tuple, [Rall[:1228], Rall[1228:1592], Rall[1592:]])) == sorted(map(tuple, [Dall[:1228], Dall[1228:1461], Dall[1461:]])) or sorted([Rall[:1228], Rall[1228:1592], Rall[1592:]]) == sorted([Dall[:1228], Dall[1461:], Dall[1228:1461]]), len(Dall), 'groups')
print('his statuses:', dict(Counter(r['status'] for r in R)))
read = Counter(); tot = Counter(); up = []
for r in R:
    s = r['section']; tot[s] += 1
    ok = r['status'] == 'sure'
    if r['status'] == 'context_only':
        gs = r['groups'].split()
        ctx = [g for g in gs if prov.get(g) == 'context_only']
        dec = ''.join(K[g][0] if g in K else '?' for g in gs)
        if all(g in K and K[g][1] == 'confirmed' for g in ctx) and n(dec) == n(r['word']):
            ok = True; up.append(r['word'])
    read[s] += ok
for s in tot:
    print(f'{s}: {read[s]} read of {tot[s]} ({read[s]/tot[s]:.3f})')
print(f'all: {sum(read.values())} read of {sum(tot.values())} ({sum(read.values())/sum(tot.values()):.3f}); '
      f'context-only words confirmed by key_1741: {len(up)} ({", ".join(up)})')
