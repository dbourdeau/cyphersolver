# Held-out draw for the key v6.4 test. Reads READING_TARGETS.tsv and PARALLEL_TEXTS.tsv (text only); opens no image and no despatch text.
# Run: python3 -I scripts/draw_v6_4.py READING_TARGETS.tsv PARALLEL_TEXTS.tsv
import random, sys, re
rt = [l.rstrip('\n').split('\t') for l in open(sys.argv[1]) if not l.startswith('#')]
H = rt[0]; rt = [r + [''] * (len(H) - len(r)) for r in rt[1:]]
pt = {}
for l in open(sys.argv[2]):
    if l.startswith('#'): continue
    r = l.rstrip('\n').split('\t')
    if len(r) > 7 and r[2].isdigit(): pt.setdefault(int(r[2]), []).append(r)
PFOLD = {66, 83, 96, 111, 121, 131, 151, 160, 180, 188, 214, 224, 236}     # the 13 P folders in the key
OWN = {199, 200, 201, 202, 207}                                            # own pairs of v6-v6.2 (key_v6_2_inputs.txt, align_v6_2_base, v62parts)
SPENT = {108, 162, 185, 302, 303}                                          # held-out sets 2 and 3, in key v6.3
NEW = {301}                                                                # held-out for v6.3, goes into v6.4
TRAIN = PFOLD | OWN | SPENT | NEW
TESTS = {119, 176, 205, 108, 162, 185, 302, 303, 301}
READ = {248, 249} | set(range(258, 276)) | {279, 280, 282, 284, 285, 286, 288, 289, 290, 291, 292, 293, 294, 296, 297, 298, 300}  # reading batches b1-b3 (file names): their review lists feed v6.4
OPENED = {71: 'P71: both headers and the first clear line read at full size, pages on disk', 208: 'fetched for training then dropped, pages on disk'}
NEIGH = {n + d for n in TRAIN | READ for d in (-1, 1)} - TRAIN - READ
cand, out = [], []
for r in rt:
    if not r[0].isdigit(): continue
    n = int(r[0])
    if not r[5].startswith('yes'): continue                 # a clear copy (fair copy F or loose clear sheet), not O/A only
    if 'not located' in r[3]: out.append((n, 'no cipher located')); continue
    if 'barred' in r[10] or 'barred' in r[11]: out.append((n, 'barred range')); continue
    if n in TESTS and n in TRAIN: out.append((n, 'test, now training')); continue
    if n in TESTS: out.append((n, 'test, spent')); continue
    if n in TRAIN: out.append((n, 'training')); continue
    if n in READ: out.append((n, 'read in a reading batch')); continue
    if n in OPENED: out.append((n, 'partly opened: ' + OPENED[n])); continue
    if n in NEIGH: out.append((n, 'neighbour (+-1) of training or reading-batch No ' + '/'.join(str(m) for m in (n - 1, n + 1) if m in TRAIN | READ))); continue
    cand.append(n)
    p = pt.get(n, [])
    pf = [x for x in p if x[5] == 'F']
    print('CAND\t%d\t%s\tcipher %s %s\tclear %s\tPARALLEL_TEXTS: %s\t%s' % (n, r[1], r[2], r[3], r[6],
          ('F row %s s%s, cipher scan %s' % (pf[0][0], pf[0][1], pf[0][7] or 'not named')) if pf else 'no F row (pair from READING_TARGETS only)',
          'doubt: ' + r[13] if '?' in r[1] + r[13] else ''))
cand = sorted(set(cand))
for n, why in sorted(out): print('OUT\t%d\t%s' % (n, why))
import collections
print('excluded by reason:', dict(collections.Counter(re.sub(r' No .*|: .*', '', w) for _, w in out)), 'total', len(out))
print('candidates:', len(cand), ' '.join(map(str, cand)))
random.seed(20261204)
pick = random.sample(cand, 2)
print('draw (seed 20261204):', pick)
random.seed(9)
order = random.sample(cand, len(cand))
print('replacement order (seed 9, random.sample of all candidates; first No not already drawn is taken):', [n for n in order if n not in pick][:6])
