# Second transcription and refit

Changing G to Q at fitted wire cell 218 gives SHIF?OVALQSEIEY instead of SHIF?OVALGSEIEY. The glyph was selected on the typed page before comparing the scores. The Q trial scored 1.23883, against 0.0406362 for the best of 19 shuffled trials. Both reruns yielded the original 22-column order. This is a sensitivity check on a selected case. The word remains unresolved. The initial score of 1.21428 uses G.

From this directory, build the model in a temporary directory, then run the archived fit on the revised input under its original seed name. The saved trials used Apple Clang and libc++. Other libraries can produce different shuffle sequences.

```sh
db=$(git rev-parse --show-toplevel)
here=$PWD
work=$(mktemp -d)
mkdir "$work/streams"
cp q-input.txt "$work/streams/6897local.txt"
python3 -IB frozen/recovery/model.py "$db" "$work/marginal.bin"
clang++ -O3 -std=c++17 -march=native frozen/recovery/fit.cpp -o "$work/fit"
(cd "$work" && ./fit 4 marginal.bin < "$here/frozen/recovery/jobs.txt" > raw.tsv)
sort -k2,2n "$work/raw.tsv" > "$work/ordered.tsv"
tr -d '\r' < refit-q.tsv | cmp - "$work/ordered.tsv"
```
