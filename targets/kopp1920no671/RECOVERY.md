# Reproducing the recovery

The fast replay needs only Python and the files in this folder.

```sh
python3 -IB replay.py
```

It checks both 265-cell projections, both inverse mappings, every source-position trace, the conservative word count and the negative 275-cell comparison. The replay leaves the two scan transcriptions and two fitted-input versions intact. The archive PDF is identified by checksum in [sources.tsv](sources.tsv).

## Objective and search

The solver compares four-gram probabilities in Latin-script Russian with a product of single-letter frequencies. The training mixture uses a frozen Russian Wikipedia corpus transliterated with seed 1921 and threefold counts from cited Soviet radiogram readings. The model adds 15 to each single-letter marginal count and smooths the four-grams by independent 13% letter resampling on each axis, then a 7% independent-letter mixture. It sums over the missing axes for a window containing `?`. The printed score averages the natural log ratios across all grid cells, with three leading mask symbols. The fully masked log ratio is exactly zero. [Trainer](recovery/model.py) · [Training source hashes](recovery/source-hashes.txt) · [Model hash](recovery/model-hash.txt)

The C++ fitter tries permutations of ragged columns with simulated annealing, using swaps, reversals and rotations. It derives each pseudorandom seed from the serial, width and trial number. Trial zero keeps the original positions and letters. Each control shuffles only known letters and refits the order with the same settings as trial zero for that layout. The screen covered widths 8 through 34 with one shuffle per width for each layout. The reduced stream used 38,000 proposals per restart and 9 restarts. The full stream used 26,000 and 6. The width-26 extended reduced fit used 66,000 proposals per restart and 25 restarts for each of 20 trials. [Fitter](recovery/fit.cpp) · [Screen jobs](recovery/screen-jobs.txt) · [Screen scores](recovery/screen.tsv) · [Extended jobs](recovery/jobs.txt) · [Extended scores and projections](recovery/scores.tsv)

The extended real fit scores **0.663487** per cell. All nineteen shuffled refits fall below it. The highest is **0.314569** in trial 6. The screen selected the layout and width, so this is a conditional control. The matched word anchors and the documentary signs of overstrike supply distinct checks. [Selection and limits](NOTES.md)

| Fixed-order comparison | Score per cell | Role |
| --- | ---: | --- |
| Fitted 265-cell projection | 0.663487 | Selected ciphertext fit |
| Recollated 265-cell projection | 0.743669 | Later image readings under the frozen order |
| Literal 275-cell projection | −0.725936 | Negative replay at the same order |

The width-26 fit of the full 275-cell stream in the original, smaller screen scored 0.160957 with its own order. The full-stream screen's highest score was 0.402250 at width 33. These are separate fits. The negative replay in the table applies the selected 26-column order unchanged.

## Optional numerical replay

Use a local Cyphersolver tree containing the hashed training sources. In the commands below, `pkg` is the absolute path to this target, `db` is the comparison tree, and `work` is a separate writable directory with an empty `streams` subdirectory. The search requires NumPy and a C++17 compiler.

```sh
(cd "$db" && shasum -a 256 -c "$pkg/recovery/source-hashes.txt")
PYTHONDONTWRITEBYTECODE=1 python3 -B "$pkg/recovery/model.py" "$db" "$work/marginal.bin"
(cd "$work" && shasum -a 256 -c "$pkg/recovery/model-hash.txt")
cp "$pkg/frozen/fit-input.txt" "$work/streams/6757drop.txt"
clang++ -O3 -std=c++17 -march=native "$pkg/recovery/fit.cpp" -o "$work/fit"
(cd "$work" && ./fit 4 marginal.bin < "$pkg/recovery/jobs.txt" > refit.tsv)
python3 -IB "$pkg/recovery/score.py" "$work/marginal.bin" --refit "$work/refit.tsv"
```

Omit `--refit` to check every saved screen and extension score without refitting. Standard libraries can implement random shuffling differently. The exact model hash assumes native little-endian float32 and the source hashes above. The recipe explicitly sets the fully masked entry to its mathematical value of zero so variation in summation roundoff does not change that entry.

For the six anchor checks using earlier published SALAMBO orders, run `python3 -IB "$pkg/recovery/prior_transfer.py" "$db"` and compare the output with [the saved comparisons](recovery/prior-transfer.tsv).
