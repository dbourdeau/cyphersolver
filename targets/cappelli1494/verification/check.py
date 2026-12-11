"""Reproduce the zero-pair result without depending on an external Italian lexicon."""
from pathlib import Path
import random

root = Path(__file__).resolve().parent
keys = dict(zip('byQmLDOwoS', 'intedrcosa'))
lines = []
for row in (root / '228-first-two.tsv').read_text().splitlines():
    groups = row.split('\t')[1].split('|')
    lines.append([group.split() for group in groups])

def possible_pairs(key):
    count = 0
    for words in lines:
        full = [len(w) >= 3 and all(sign in key for sign in w) for w in words]
        count += sum(a and b for a, b in zip(full, full[1:]))
    return count

observed = possible_pairs(keys)
assert observed == 0, 'This shortcut requires zero structurally eligible pairs.'
values = list(keys.values())
rng = random.Random(2563)
controls = []
for i in range(999):
    rng.shuffle(values)
    controls.append(possible_pairs(dict(zip(keys, values))))
print(f'{observed} adjacent fully determined pairs, {controls.count(0)} of 999 permutation controls also zero.')
