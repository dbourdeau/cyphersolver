#!/bin/sh
# Rebuild key v1 and key v2 from the settled training texts and compare each code's value with the frozen keys
# (verification/key_v1.tsv, verification/key_v2.tsv = key.tsv). Run from the target folder: sh scripts/build_key.sh [OUTDIR]
# 1. pairs from the settled files (scripts/build_pairs.py); 2. monotone EM alignment, 40 iterations, segments up to
# 4 letters, null prior 0.2, seeded with key_build/seed.json; 3. each code's majority Viterbi segment; 4. compare.
set -e
O=${1:-/tmp/$(basename "$PWD")_key}
mkdir -p "$O"
python3 -I scripts/build_pairs.py "$O"
for v in v1 v2; do
  SEED=key_build/seed.json LMAX=4 P0=0.2 python3 -I scripts/em_align2.py "$O/pairs_$v.json" "$O/em_$v" 40 2> "$O/em_$v.log"
  python3 -I scripts/key_from_viterbi.py "$O/em_${v}_viterbi.tsv" "$O/key_${v}_rebuilt.tsv"
  python3 -I - "$O/key_${v}_rebuilt.tsv" "verification/key_$v.tsv" <<'PY'
import sys
a = {l.split('\t')[0]: l.split('\t')[2] for l in list(open(sys.argv[1]))[1:]}
b = {l.rstrip('\n').split('\t')[0]: (l.rstrip('\n').split('\t') + [''])[1] for l in open(sys.argv[2]) if not l.startswith('#')}
diff = sorted(c for c in set(a) | set(b) if a.get(c) != b.get(c))
print(f'{sys.argv[2]}: codes rebuilt {len(a)}, frozen {len(b)}, value differences {len(diff)}', diff[:20])
sys.exit(1 if diff else 0)
PY
done
