#!/bin/sh
# Rebuild the hashed model, rerun the two numerical searches and compare every row.
set -eu
if [ "$#" -ne 2 ]; then
    printf '%s\n' 'Usage: sh recovery/refit.sh CYPHERSOLVER_TREE NEW_WORK_DIRECTORY' >&2
    exit 2
fi
pkg=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
db=$(CDPATH= cd -- "$1" && pwd)
mkdir "$2"
work=$(CDPATH= cd -- "$2" && pwd)
python=${PYTHON:-python3}
cxx=${CXX:-clang++}

(cd "$db" && shasum -a 256 -c "$pkg/recovery/source-hashes.txt")
"$python" -IB "$pkg/recovery/model.py" "$db" "$work/marginal.bin"
"$cxx" -O3 -std=c++17 -march=native "$pkg/recovery/fit.cpp" -o "$work/fit"
"$python" -IB "$pkg/replay.py" --streams "$work/streams"

cd "$work"
shasum -a 256 -c "$pkg/recovery/model-hash.txt"
./fit 4 marginal.bin < "$pkg/recovery/screen-jobs.txt" > screen.tsv
./fit 4 marginal.bin < "$pkg/evidence/refit-job.txt" > refit.tsv

tab=$(printf '\t')
LC_ALL=C sort -t "$tab" -k1,1 -k2,2n -k3,3n screen.tsv > screen-sorted.tsv
LC_ALL=C sort refit.tsv > refit-sorted.tsv
cmp "$pkg/recovery/screen-expected.tsv" screen-sorted.tsv
cmp "$pkg/recovery/refit-expected.tsv" refit-sorted.tsv
"$python" -IB "$pkg/replay.py" --refit refit.tsv
