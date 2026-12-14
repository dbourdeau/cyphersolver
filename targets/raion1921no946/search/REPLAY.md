# Reproduce the fitted order and shuffled controls

Start in this directory. The parent replay checks the fixed reading. This separate search rebuilds the score using the pinned repository inputs, then fits both the real stream and shuffles of the known letters. It uses NumPy and a C++17 compiler. The archived runs used Apple Clang with libc++. Other standard libraries may shuffle the seed differently. Use a repository containing the files identified by the source hashes.

```sh
db=$(git rev-parse --show-toplevel)
here=$PWD
work=$(mktemp -d)
(cd "$db" && shasum -a 256 -c "$here/sources-hashes.txt")
python3 -IB model.py "$db" "$work/marginal.bin"
(cd "$work" && shasum -a 256 -c "$here/model-hashes.txt")
clang++ -O3 -std=c++17 -march=native fit.cpp -o "$work/fit"
"$work/fit" 4 "$work/marginal.bin" <jobs.txt >"$work/fits.tsv"
python3 -IB test.py . "$work/fits.tsv"
```

The score compares transliterated Russian four-letter sequences with independent letters, summing probabilities across unknowns. It draws on the Stomoniakov reference corpus and earlier Soviet telegram readings. The final widths and layout assumptions came from previous trials. These shuffles test only the selected search configuration. They do not measure how often a long exploratory search could find a plausible reading.
