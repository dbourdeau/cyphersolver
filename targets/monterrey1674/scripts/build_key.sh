#!/bin/sh
# Rebuild key v2's code-to-value table from the settled training texts (about 6 minutes).
# Run from the target folder: sh scripts/build_key.sh OUTDIR
# 1. pairs (30 Mar parts 1-2, 8 Apr runs 1-2) from the settled files; 2. monotone EM alignment seeded with the
# hand anchors in key_build/seed_v2.json, segments up to 10 letters; 3. each code's majority segment;
# 4. compare code and value with verification/key_v2.tsv (key.tsv was key v2 until 3 Dec 2026; it is now key v3, see build_key_v3.sh). On 3 Dec 2026 this gave the same value for every one of the 184 codes;
# the agreement counts (column 4 of the key v2 table) differ by one or two at seven codes, so the 2 Dec run's exact
# segment limit is not recorded; the values, which are what was frozen and tested, are reproduced.
set -e
O=${1:-/tmp/monterrey1674_key}
mkdir -p "$O"
python3 -I scripts/build_pairs.py "$O/pairs.json"
LMAX=10 SEED=key_build/seed_v2.json python3 -I scripts/em_align.py "$O/pairs.json" "$O/em" > "$O/em.log"
python3 -I scripts/key_from_viterbi.py "$O/em_viterbi.tsv" "$O/key_rebuilt.tsv"
python3 -I - "$O/key_rebuilt.tsv" verification/key_v2.tsv <<'PY'
import sys
a = {l.split('\t')[0]: l.split('\t')[2] for l in list(open(sys.argv[1]))[1:] if l.split('\t')[0] != '?'}  # '?' = illegible group, not a code
b = {l.rstrip('\n').split('\t')[0]: (l.rstrip('\n').split('\t') + [''])[1] for l in open(sys.argv[2]) if not l.startswith('#')}
diff = sorted(c for c in set(a) | set(b) if a.get(c) != b.get(c))
print(f'codes rebuilt {len(a)}, in key_v2.tsv {len(b)}, value differences {len(diff)}', diff[:20])
sys.exit(1 if diff else 0)
PY
