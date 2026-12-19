#!/bin/sh
# Rebuild both fitters and the hashed model, then reproduce the original trial tables.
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
for compiler_input in fit gap; do
    "$cxx" -O3 -std=c++17 -march=native "$pkg/recovery/$compiler_input.cpp" -o "$work/$compiler_input"
done

cd "$work"
shasum -a 256 -c "$pkg/recovery/model-hash.txt"
mkdir streams
cp "$pkg/ciphertext.txt" streams/6702ink.txt
./fit 4 marginal.bin < "$pkg/recovery/next6702.jobs" > next6702.tsv
./gap 4 marginal.bin < "$pkg/recovery/slide.jobs" > slide.tsv
./gap 4 marginal.bin < "$pkg/recovery/slidefull.jobs" > slidefull.tsv

for stage in next6702 slide slidefull; do
    LC_ALL=C sort "$stage.tsv" > "$stage-sorted.tsv"
    LC_ALL=C sort "$pkg/recovery/$stage.tsv" > "$stage-expected.tsv"
    cmp "$stage-expected.tsv" "$stage-sorted.tsv"
    printf '%s: %s trial rows reproduced\n' "$stage" "$(wc -l < "$stage.tsv" | tr -d ' ')"
done

"$python" -IB "$pkg/recovery/reproduce.py" "$work/marginal.bin" "$work/offset6702.tsv"
