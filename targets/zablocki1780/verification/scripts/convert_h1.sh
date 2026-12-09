#!/bin/bash
# convert_h1.sh: H1 inputs for key v7 (rules H1-1 and H1-5 of H1_INPUT_RULES_v1.0_4Dec2026.md). Run from h1/measure.
set -eu
: > src/CUT_LOG.tsv
for n in 240 241 312 123 178 183; do
  python3 -I scripts/cut_clear.py src/CLEAR_No$n.txt src/CLEAR_cut_No$n.txt >> src/CUT_LOG.tsv
  python3 -I scripts/to_holdout.py H1 $n src/CIPHER_No$n.txt src/CLEAR_cut_No$n.txt .
done
