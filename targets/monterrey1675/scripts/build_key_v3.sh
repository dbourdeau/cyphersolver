#!/bin/sh
# Build key v3 as keys v1 and v2 were built (scripts/build_key.sh): monotone EM, 40 iterations, segments up to 4
# letters, null prior 0.2, seeded with key_build/seed.json; each code's value = its majority Viterbi segment.
# Run from the target folder: sh scripts/build_key_v3.sh OUTDIR
set -e
O=$1; mkdir -p "$O"
python3 -I scripts/build_pairs_v3.py "$O"
SEED=key_build/seed.json LMAX=4 P0=0.2 python3 -I scripts/em_align2.py "$O/pairs_v3.json" "$O/em_v3" 40 2> "$O/em_v3.log"
python3 -I scripts/key_from_viterbi.py "$O/em_v3_viterbi.tsv" "$O/key_v3_table.tsv"
python3 -I -c "import sys; [print(l.split('\t')[0] + '\t' + l.split('\t')[2]) for l in list(open(sys.argv[1]))[1:]]" "$O/key_v3_table.tsv" > "$O/key_v3.tsv"
wc -l "$O/key_v3.tsv"
