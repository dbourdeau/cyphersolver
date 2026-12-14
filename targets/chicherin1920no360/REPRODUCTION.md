# Tested numerical replay for SALAMBO 360

Use this target folder as `pkg` and a read-only DB snapshot at `1d0ed0dfa31a` as `db`. Set `shared` to the directory containing the four SALAMBO 671 recovery files from PR #2120 head `38e6614ddc72bdfd9758035924a1f9b5e5ed151d`. The captured PR blob IDs match the files used in this review. Set `work` to a fresh writable folder and `python` to a Python 3 executable with NumPy. Both rebuilds used Apple Clang 21.0.0, libc++ on arm64, Python with NumPy 2.3.5 and little-endian float32. [Shared recipe at the captured head](https://github.com/ajbeling/cyphersolver/blob/38e6614ddc72bdfd9758035924a1f9b5e5ed151d/targets/kopp1920no671/RECOVERY.md) · [Shared files attestation](shared-source-attestation.tsv)

```sh
set -eu
export GIT_NO_LAZY_FETCH=1
mkdir -p "$work/streams"
(cd "$db" && shasum -a 256 -c "$shared/source-hashes.txt")
"$python" -IB "$shared/model.py" "$db" "$work/marginal.bin"
(cd "$work" && shasum -a 256 -c "$shared/model-hash.txt")
clang++ -std=c++17 -O3 -pthread "$shared/fit.cpp" -o "$work/fit"
"$python" -IB "$pkg/replay.py" --wire 12 > "$work/streams/6908gap.txt"
"$python" -IB "$pkg/replay.py" --wire end > "$work/streams/6908end.txt"
cat "$pkg/evidence/gap-job.txt" "$pkg/evidence/end-job.txt" > "$work/jobs.txt"
(cd "$work" && ./fit 6 marginal.bin < jobs.txt > trials.unsorted.tsv)
tab=$(printf '\t')
for name in gap end; do
    awk -v family="6908$name" '$1 == family' "$work/trials.unsorted.tsv" \
        | LC_ALL=C sort -t "$tab" -k2,2n > "$work/$name.tsv"
done
"$python" -IB "$pkg/replay.py" --model "$work/marginal.bin" \
    --gap-refits "$work/gap.tsv" --end-refits "$work/end.tsv"
```

The 40 offset-12 rows include one target fit and 39 fixed-mask shuffles. The 20 end rows include one target fit and 19 fixed-mask shuffles. Row order varies with threads. The trial IDs determine the numerical order for comparison. Alternate standard libraries can change results through `std::shuffle` and the acceptance RNG. The exact fit hashes below apply to the recorded environment. The package replay verifies the six-column target row and the first five columns of each shuffled row. For an exact output test, compare the SHA-256 hashes of the two sorted six-column files to the values below.

| File after trial-number sort | SHA-256 |
| --- | --- |
| `gap.tsv` | `264cedb15ba4351116355d5b42ebdd62864a27ab99566b1e59439f21f4711e73` |
| `end.tsv` | `7fe379e70ddfd317cf1e461877421485df46c592bc12601f384ed7b6258beda7` |
