#!/bin/bash
# convert_h3.sh: H3 inputs for key v8 (rules H2-1, H2-5 and W1 of H3_INPUT_RULES_v1.0_4Dec2026.md). Run from the measure folder.
# Same as v8_H2/scripts/convert_h2.sh with the set name H3 and the 13 H3 numbers, plus W1 (CRLF to LF on Windows).
set -eu
PY="python -I -B -X utf8"
: > src/CUT_LOG.tsv
for n in 311 316 317 318 324 325 328 334 337 338 339 340 344; do
  $PY scripts/cut_clear.py src/CLEAR_No$n.txt src/CLEAR_cut_No$n.txt >> src/CUT_LOG.tsv
  $PY scripts/to_holdout.py H3 $n src/CIPHER_No$n.txt src/CLEAR_cut_No$n.txt .
done
# W1
c=0; for f in src/CUT_LOG.tsv src/CLEAR_cut_No*.txt holdout_H3_No*.txt reference_H3_No*.txt cipher_No*.txt clear_No*.txt CONVERSION_NOTES_H3_No*.txt; do
  a=$(md5sum < "$f"); sed -i 's/\r$//' "$f"; if [ "$a" != "$(md5sum < "$f")" ]; then c=$((c+1)); fi; done
echo "W1: CRLF changed to LF in $c files"
