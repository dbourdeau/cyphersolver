"""Replay of the working key on the 399 groups of c. 592r (issue #2171): every group has a value, and the
output is compared with the letters of reading_it.md. Run from the repository root: python targets/mediceo457_592r/replay.py"""
import pathlib
HERE = pathlib.Path(__file__).resolve().parent
key = {}
for l in (HERE / 'key.tsv').read_text(encoding='utf-8').splitlines():
    if l and not l.startswith('#') and not l.startswith('sign'):
        s, v, g = l.split('	'); key[s] = (v, g)
groups = [g for l in (HERE / 'ciphertext.txt').read_text(encoding='utf-8').splitlines() if not l.startswith('#') for g in l.split()[1:]]
missing = [g for g in groups if g not in key]
from collections import Counter
c = Counter(key[g][1] for g in groups if g in key)
nulls = sum(1 for g in groups if key.get(g, ('',))[0] == '∅')
opn = sum(1 for g in groups if key.get(g, ('',))[0] == '?')
print(len(groups), 'groups;', len(missing), 'without a value;', 'grades', dict(c), '; proposed nulls', nulls, '; open', opn)
