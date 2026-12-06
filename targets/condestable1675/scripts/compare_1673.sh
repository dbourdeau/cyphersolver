#!/bin/sh
# Code-by-code comparison of the 25 Oct 1673 letter with the 1675 keys (reading/compare_1673_1675.md).
# Run from the target folder: sh scripts/compare_1673.sh [OUTDIR]   (about 1 minute)
# 1. pairs: one letter's held-out groups (breaks and illegible groups dropped) against its whole reference.
# 2. key-anchored monotone alignment (scripts/anchored_align.py, PKEY 0.6) of
#    C1 (9 Oct 1675) with key v1 (control: a letter of 1675 the key never saw), 25 Oct 1673 with key v1, 25 Oct 1673 with key v2,
#    and 25 Oct 1673 with three shuffles of key v2 (null); then the same on 25 Oct 1673 with its reference cut after
#    "no puedo conformarme", where the held-out cipher ends (the rest of the translation renders the postscript f. 119r).
set -e
O="${1:-key_build/compare_1673}"; mkdir -p "$O"
python3 -I - "$O" <<'PY'
import json, sys
o = sys.argv[1]
for name, h, r in (('C1_1675', 'holdout_v1.txt', 'reference_v1.txt'), ('1673', 'holdout_v2.txt', 'reference_v2.txt')):
    t = [x for x in open('verification/' + h).read().split() if x not in ('|', '?')]
    ref = open('verification/' + r).read().strip()
    json.dump([{'tokens': t, 'plain': ref}], open(f'{o}/pairs_{name}.json', 'w'))
    if name == '1673':  # the reference cut where the held-out cipher ends; the rest renders the postscript f. 119r
        end = 'nopuedoconformarme'
        json.dump([{'tokens': t, 'plain': ref[:ref.index(end) + len(end)]}], open(f'{o}/pairs_1673cut.json', 'w'))
import random
L = [(l.rstrip('\n').split('\t') + [''])[:2] for l in open('verification/key_v2.tsv') if l.strip() and not l.startswith('#')]
for s in (1, 2, 3):
    random.seed(s); vals = [v for _, v in L]; random.shuffle(vals)
    open(f'{o}/shuffled_key_v2_{s}.tsv', 'w').write(''.join(f'{c}\t{v}\n' for (c, _), v in zip(L, vals)))
PY
A="python3 -I scripts/anchored_align.py"
$A verification/key_v1.tsv "$O/pairs_C1_1675.json" "$O/C1_1675_keyv1"
$A verification/key_v1.tsv "$O/pairs_1673.json" "$O/1673_keyv1"
$A verification/key_v2.tsv "$O/pairs_1673.json" "$O/1673_keyv2"
for s in 1 2 3; do $A "$O/shuffled_key_v2_$s.tsv" "$O/pairs_1673.json" "$O/1673_null$s"; done
$A verification/key_v1.tsv "$O/pairs_1673cut.json" "$O/1673cut_keyv1"
$A verification/key_v2.tsv "$O/pairs_1673cut.json" "$O/1673cut_keyv2"
for s in 1 2 3; do $A "$O/shuffled_key_v2_$s.tsv" "$O/pairs_1673cut.json" "$O/1673cut_null$s"; done
python3 -I - "$O/1673_keyv2_viterbi.tsv" <<'PY'
import sys
r = [l.rstrip('\n').split('\t') for l in open(sys.argv[1])]
print('25 Oct 1673, key v2, groups of key codes aligned to their key value, by stretch of 80 groups:')
for i in range(0, len(r), 80):
    ch = [x for x in r[i:i + 80] if x[2] != '[new]']; h = sum(1 for x in ch if x[1] == x[2])
    print(f'  groups {i + 1}-{min(i + 80, len(r))}: {h} of {len(ch)} ({h / max(len(ch), 1):.2f})')
PY
