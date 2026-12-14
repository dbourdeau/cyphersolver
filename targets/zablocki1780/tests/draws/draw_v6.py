import random
rows=[l.rstrip('\n').split('\t') for l in open('HELDOUT_v6_candidates.tsv')][1:]
rows.sort(key=lambda r:int(r[0]))
random.seed(20261112)
pick=sorted(random.sample(rows,3),key=lambda r:int(r[0]))
for r in pick: print('\t'.join(r))
