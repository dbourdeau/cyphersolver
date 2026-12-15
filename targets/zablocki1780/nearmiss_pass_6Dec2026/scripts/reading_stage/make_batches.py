# AI work (Claude Opus 5.5, for Malcolm McBratney), not checked by a person.
"""Batches and decoys for the 1792 readings (prereg s5, C5). python -I make_batches.py PIECES.tsv out.tsv
8 batches in date order (7 x 5 + 1 x 4 = 39). One decoy per batch: a real piece of another batch, chosen and
placed with random.Random(20261204 + b); it is decoded later with key v8 S/P values shuffled by the same seed.
Labels R01.. run in reading order across batches."""
import sys, random
ids = [l.split('\t')[0] for l in open(sys.argv[1], encoding='utf-8') if not l.startswith('id\t')]
assert len(ids) == 39
sizes = [5]*7 + [4]; batches = []; i = 0
for s in sizes: batches.append(ids[i:i+s]); i += s
rows = []; n = 0
for b, bat in enumerate(batches, 1):
    rng = random.Random(20261204 + b)
    others = [p for p in ids if p not in bat]
    src = rng.choice(others); pos = rng.randint(0, len(bat))
    seq = [('real', p) for p in bat]; seq.insert(pos, ('decoy', src))
    for kind, p in seq:
        n += 1; rows.append('R%02d\t%d\t%s\t%s\t%s' % (n, b, kind, p, (20261204 + b) if kind == 'decoy' else ''))
open(sys.argv[2], 'w', encoding='utf-8', newline='\n').write(
    '# AI work (Claude Opus 5.5, for Malcolm McBratney), not checked by a person. Coordinator only: readers never see this.\n'
    'label\tbatch\tkind\tpiece\tperm_seed\n' + '\n'.join(rows) + '\n')
print('\n'.join(r for r in rows if 'decoy' in r))
