#!/bin/bash
# Rerun every figure of record from the shipped files. Run from the target folder: bash scripts/run_all.sh
# Rule: python3 -I scripts/scorer_B.py <key> <tx> <out> --controls ; key = key/key_B_v3.tsv
set -e
K=key/key_B_v3.tsv
for i in 1 2 3 4 5; do python3 -I scripts/scorer_B.py $K tests/pairs_1792/tx/pair$i.txt results/pair$i --controls > /dev/null & done
python3 -I scripts/scorer_B.py $K tests/No12/TX_No12_test.txt results/No12 --controls > /dev/null &
for p in s132R s036L s024L s216R; do python3 -I scripts/scorer_B.py $K tests/heldout_history/$p.txt results/trainingfit_$p --controls > /dev/null & done
wait
python3 -I scripts/summarise.py
