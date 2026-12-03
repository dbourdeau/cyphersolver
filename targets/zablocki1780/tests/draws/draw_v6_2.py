# Fresh held-out draw for the key v6.2 test. Reads HELDOUT_v6_candidates.tsv (frozen, 81 rows); prints the exclusions and the draw.
import random, sys
rows = [l.rstrip('\n').split('\t') for l in open(sys.argv[1])][1:]
USED = {119, 176, 205}                    # held-out set v6, tested with key v6.1: used up
TRAIN = set(range(199, 209))              # training block Nos 199-208 (199, 200, 201, 202, 207, 208 read or to be read)
ADJ = {n + d for n in USED | TRAIN for d in (-1, 1)} - USED - TRAIN   # neighbours by despatch number: 118, 120, 175, 177, 198, 209
out = [r for r in rows if int(r[0]) in USED | TRAIN | ADJ]
keep = sorted([r for r in rows if int(r[0]) not in USED | TRAIN | ADJ], key=lambda r: int(r[0]))
print('candidates in file:', len(rows))
print('excluded:', len(out), ' '.join(r[0] + ('(used)' if int(r[0]) in USED else '(train)' if int(r[0]) in TRAIN else '(adjacent)') for r in out))
print('adjacent numbers not in the candidate file:', sorted(ADJ - {int(r[0]) for r in rows}))
print('remaining:', len(keep), ' '.join(r[0] for r in keep))
random.seed(7)
pick = random.sample(keep, 3)
print('draw order:', ' '.join(r[0] for r in pick))
for r in sorted(pick, key=lambda r: int(r[0])): print('\t'.join(r))
