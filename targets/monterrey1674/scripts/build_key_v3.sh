#!/bin/sh
# Rebuild key v3 from the settled training texts and compare each code's value with verification/key_v3.tsv (= key.tsv).
# About 25 minutes. Run from the target folder: sh scripts/build_key_v3.sh [OUTDIR]
# 1. pairs (scripts/build_pairs_v4.py, compared with key_build/pairs_v4.json); 2. monotone EM alignment, segments up to
# 10 letters, seeded with key_build/seed_v2.json, 30 iterations; 3. each code's majority segment; 4. compare.
set -e
O=${1:-/tmp/monterrey1674_key_v3}
mkdir -p "$O"
python3 -I scripts/build_pairs_v4.py "$O/pairs.json"
python3 -c "import json,sys; sys.exit(0 if json.load(open('$O/pairs.json'))==json.load(open('key_build/pairs_v4.json')) else 1)"
LMAX=10 SEED=key_build/seed_v2.json python3 -I scripts/em_align.py "$O/pairs.json" "$O/em" > "$O/em.log" 2>&1
python3 -I scripts/key_from_viterbi.py "$O/em_viterbi.tsv" "$O/key_rebuilt.tsv"
python3 -I - "$O/key_rebuilt.tsv" verification/key_v3.tsv <<'PY'
import sys
a = {l.split('\t')[0]: l.split('\t')[2] for l in list(open(sys.argv[1]))[1:]}
b = {l.rstrip('\n').split('\t')[0]: (l.rstrip('\n').split('\t') + [''])[1] for l in open(sys.argv[2]) if not l.startswith('#')}
diff = sorted(c for c in set(a) | set(b) if a.get(c) != b.get(c))
print(f'codes rebuilt {len(a)}, in key_v3.tsv {len(b)}, value differences {len(diff)}', diff[:20])
sys.exit(1 if diff else 0)
PY
