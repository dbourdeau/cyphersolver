"""Read the glossed 'Doublet' of 5 March 1632 with the Swedish chancery table (targets/fegraeus1632/key.tsv) and compare with the
reading that was learned from its glosses (column 4 of alignment_0305_original_doublet.tsv). After Andrew Sabo, issue #4576. Run from anywhere."""
import re
from collections import Counter
from pathlib import Path
T = Path(__file__).resolve().parents[2]
rows = lambda p: [l.rstrip('\n').split('\t') for l in p.read_text(encoding='utf-8').splitlines() if l.strip() and l[0] != '#']
K = {}
for r in rows(T / 'fegraeus1632/key.tsv')[1:]: K.setdefault(r[0], r[2])
groups = valued = same = 0; diff = Counter(); filled = 0
for r in rows(T / 'casimir1631/alignment_0305_original_doublet.tsv'):
    if len(r) < 4 or not re.match(r'^[\d{}|?]+(\.[\d{}|?]+)+$', r[2]): continue
    g = r[2].split('.'); old = re.findall(r'\[[^\]]*\]|.', r[3])
    groups += sum(x.isdigit() for x in g); valued += sum(x in K for x in g)
    if len(old) != len(g): continue
    for x, o in zip(g, old):
        if x not in K: continue
        if not o.isalpha(): filled += 1
        elif {o, K[x]} == {'i', 'y'} or o == K[x]: same += 1
        else: diff[f'{x}: {o} -> {K[x]}'] += 1
n = same + sum(diff.values())
print(f'groups {groups}, with a value {valued}; compared {n}, same {same} ({same / n:.1%}, i = y); open places filled {filled}')
print('different:', dict(diff))
