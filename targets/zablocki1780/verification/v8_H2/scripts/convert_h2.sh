#!/bin/bash
# convert_h2.sh: H2 inputs for key v8 (rules H2-1 and H2-5 of H2_INPUT_RULES_v1.0_4Dec2026.md). Run from h2/measure.
# Same as h1/measure/scripts/convert_h1.sh with the set name H2 and the six H2 numbers.
set -eu
: > src/CUT_LOG.tsv
for n in 239 243 246 113 125 196; do
  python3 -I scripts/cut_clear.py src/CLEAR_No$n.txt src/CLEAR_cut_No$n.txt >> src/CUT_LOG.tsv
  python3 -I scripts/to_holdout.py H2 $n src/CIPHER_No$n.txt src/CLEAR_cut_No$n.txt .
done
