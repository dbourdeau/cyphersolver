#!/bin/sh
# Rebuild the hashed model and rerun both searches for the original seed label.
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

cd "$work"
shasum -a 256 -c "$pkg/recovery/model-hash.txt"
mkdir streams
cp "$pkg/ciphertext.txt" streams/6703ink.txt
for stage in short shortlist; do
    ./fit 4 marginal.bin < "$pkg/recovery/$stage.jobs" > "$stage.tsv"
    LC_ALL=C sort "$stage.tsv" > "$stage-sorted.tsv"
    cmp "$pkg/recovery/$stage.tsv" "$stage-sorted.tsv"
    printf '%s: %s trial rows reproduced\n' "$stage" "$(wc -l < "$stage.tsv" | tr -d ' ')"
done
