# Rebuild the recorded 28-column search

The source fingerprints identify the inputs in a compatible Cyphersolver
tree. The archived reruns used NumPy 2.3.5 and Apple Clang with libc++.
The fixed-order edition replay uses Python alone. Stochastic trajectories
can differ across C++ standard libraries.

Start from the target directory and set `db` to the path to a matching
read-only repository. The model consumes the 17 listed historical
decipherments and the Stomoniakov Wikipedia fixture and tokenizer.
The stored weight-file SHA-256 is checked by the target verifier.
Run the C++ program from `evidence/search` so its `streams` path resolves.

```sh
db=/absolute/path/to/matching/cyphersolver
target=$PWD
work=$(mktemp -d)
(cd "$db" && shasum -a 256 -c "$target/evidence/search/corpus-hashes.txt")
python3 -IB evidence/search/model.py "$db" "$work/marginal.bin"
clang++ -O3 -std=c++17 -march=native evidence/search/fit.cpp -o "$work/fit"
(cd evidence/search && "$work/fit" 4 "$work/marginal.bin" < jobs.txt > "$work/fits.tsv")
python3 -B replay.py --fits "$work/fits.tsv" --model "$work/marginal.bin"
```

The archived initial, second, phase2 and final job sheets and filtered
score logs preserve the failed and intermediate tests on this dispatch.
The archived lower-budget jobs can be run in the same working
directory. The final verifier checks the winning trial and 19 shuffled
refits against the recorded numbers. These are retrospective search
diagnostics.
