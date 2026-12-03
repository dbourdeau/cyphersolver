#!/usr/bin/env python3
"""score_detail.py - per-group listing for the eustis1812 H1 test, run ONCE right after measure.py on the same frozen files.
Uses measure.py's own norm() and load_key() (imported from the upstream clone given as argv[1]).
Prints, per group: number, key value (normalised), reference token, verdict:
  agree / disagree / not_in_key / skipped (reference '?').
Also prints the counts by verdict and, for information only, how the result moves if each noted alternative reading
(settled_groups.tsv column alternatives_noted) were taken instead (no change to the registered score).
usage: python3 -I score_detail.py <path-to-repo/tools/holdout> <verification-folder> <settled_groups.tsv>
"""
import csv, os, sys
sys.path.insert(0, sys.argv[1])
import measure
base = sys.argv[2]
key = measure.load_key(os.path.join(base, 'key_v1.tsv'))
groups = open(os.path.join(base, 'holdout_v1.txt'), encoding='utf-8').read().split()
ref = open(os.path.join(base, 'reference_v1.txt'), encoding='utf-8').read().split()
assert len(groups) == len(ref)
counts = {}
print('idx\tnumber\tkey_value\treference\tverdict')
for i, (g, r) in enumerate(zip(groups, ref), 1):
    kv = key.get(g)
    if r == '?':
        v = 'skipped'
    elif kv is None:
        v = 'not_in_key'
    elif kv == ('' if r == '-' else measure.norm(r)):
        v = 'agree'
    else:
        v = 'disagree'
    counts[v] = counts.get(v, 0) + 1
    print(f'{i}\t{g}\t{kv if kv is not None else "-"}\t{r}\t{v}')
print('counts', counts)
print('alternatives (information only):')
for row in csv.DictReader(open(sys.argv[3], encoding='utf-8'), delimiter='\t'):
    for alt in [a for a in row['alternatives_noted'].split('|') if a]:
        print(f"  idx {row['idx']}: {row['number_settled']} -> {alt}: key value {key.get(alt, '-')}; reference {row['reference_token']}")
