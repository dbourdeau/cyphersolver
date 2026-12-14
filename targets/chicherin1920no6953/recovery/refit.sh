#!/bin/sh
# Rebuild the model and reproduce the five saved searches.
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
for run in ink6911 oct octfull deep6911 alt6911; do
    ./fit 5 marginal.bin < "$pkg/recovery/$run.jobs" > "$run.tsv"
    LC_ALL=C sort "$run.tsv" > "$run.sorted"
    LC_ALL=C sort "$pkg/recovery/$run.tsv" > "$run.expected"
    cmp "$run.sorted" "$run.expected"
    wc -l "$run.tsv"
done
"$python" -IB "$pkg/recovery/deletions.py" "$work/marginal.bin"
