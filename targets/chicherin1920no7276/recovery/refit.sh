#!/bin/sh
# Rebuild the historical files in a new directory. Saved order across workers can vary.
set -eu
if [ "$#" -ne 2 ]; then
    printf '%s\n' 'Usage: sh recovery/refit.sh CYPHERSOLVER_TREE NEW_DIRECTORY' >&2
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
for job in partial library; do
    ./fit 5 marginal.bin < "$pkg/recovery/$job.jobs" > "$job.tsv"
    LC_ALL=C sort "$job.tsv" > "$job.sorted"
    LC_ALL=C sort "$pkg/recovery/$job.tsv" > "$job.expected"
    cmp "$job.sorted" "$job.expected"
    wc -l "$job.tsv"
done
"$python" -IB "$pkg/replay.py" --model marginal.bin
