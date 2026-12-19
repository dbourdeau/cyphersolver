# Reproducing the width-21 recovery

Run these commands in the target folder. The fast commands need Python and the shipped text files.

```sh
python3 -IB replay.py
python3 -IB replay.py --positions
python3 -IB replay.py --projections
```

The position trace gives a one-based plain position, a fitted ciphertext position and a printed offset. An empty printed offset is one of the four supplied masks. The six excluded printed offsets are 237–241 and 251. The exact projection and the full runs use one physical image. The second, independently transcribed reading is another representation of that image.

To run the historical searches, provide a local Cyphersolver tree with the 19 hashed inputs and a new writable directory. The trainer uses the frozen Russian Wikipedia corpus and previously read diplomatic texts. No exact target plaintext is among the model sources. The scorer is a masked four-gram log-likelihood ratio against independent letters. The fitter uses a ragged-column permutation and simulates annealing for each full or shuffled tape.

```sh
sh recovery/refit.sh "$db" "$work"
```

The runner rebuilds and hashes the model, compiles the fitter, writes all seven input layouts, and compares all 344 rows against the archived search outputs after sorting. It then reconstructs and verifies all **3,750 fixed-order layouts**, and scores the fixed-order alternatives including the second reader's inputs. Use `python3 -IB replay.py --model "$work/marginal.bin"` to rerun that last check alone. `python3 -IB replay.py --streams "$new_directory"` generates the seven fitter inputs without compiling the solver. The numerical checks use little-endian float32, Python 3.12.16 with NumPy 2.3.5 and Apple Clang 21.0.0 with libc++ on arm64. Different standard libraries and rounding can change the stochastic traces. [Trainer and source hashes](recovery/source-hashes.txt) · [Model digest](recovery/model-hash.txt) · [Fitter](recovery/fit.cpp)

| Run | What it tests | Result |
| --- | --- | --- |
| `partial.tsv` | Six layouts, widths 11–32, one shuffle per case, 43,000 steps and 11 restarts | 264 rows. The literal 268 and 267 streams have no comparable connected result. The all-end `restore4` model gives 0.542604 at width 21. |
| `library-layouts.tsv` | Fixed rank, four inserted mask sites each with five options, and one omitted letter with six options | 3,750 rows including all misses. Preferred score 0.696155380, second 0.694965495. The change from `KRIO` to `KR?IO` at the measured pitch with the other selected edits scores 0.6934469 on the first reader's letters. |
| `library.tsv` on `restore4` | Width 21, 43,000 steps and 11 restarts | 0.542604 vs 0.174839 for the best of 39 shuffled refits. |
| `library.tsv` on `best` | Width 21, 62,000 steps and 21 restarts | 0.696155 vs 0.207636 for the best of 39 shuffled refits. |
| Fixed-order boundary checks | Unedited first reading, ending removed, and repeat-fold-only alternatives | −0.818129, −0.775320 and −0.616285. The preferred layout's score falls to 0.671032 with the final O masked and to 0.110665 when removed. The O maps to the second `STOP` on the fitted tape. |
| Fixed order on independently frozen ink | Second reader's unchanged input and 266-position edited versions | Literal 269/268/267 scores −0.695638/−0.716623/−0.723725. The transferred layout scores 0.822640 and agrees with the original preferred projection at 247/266. The version with the mask at the measured blank scores 0.819932 and agrees at 245/266. |

A shuffle permutes only the readable ciphertext letters. All mask positions and search settings for that job are held fixed. The two width-21 sets condition on their own input and optimizer budget. Rank discovery, widths and layout edits were selected on the target data. The shuffles do not measure an experiment that repeats those choices under the null. The second ink pass supplies a same-image robustness check with a frozen rank and no refit. It supplies no independent test of the original telegram length. [Fixed projections](evidence/fixed-controls.tsv) · [Second-reader projections](evidence/cold-transfer.tsv) · [Fit rows](recovery/library.tsv) · [Initial fit rows](recovery/partial.tsv)

The stock adapter measures only the 266 projected positions against the explicitly marked Latin spans. The four model masks take separate identities in the trace. A printed unknown stays unknown in the adapter. Six visible but excluded positions remain on the original witness and are outside its scores. Literal forms, supplied letters, unresolved names and X marks are distinguished in the [reading spans](evidence/reading-spans.tsv). The adapter ratios are conditional on this editorial segmentation and the reconstructed input.

The reproduced adapter counts 186 exact, 30 marked and 38 unread units among the 254 fitted positions carrying values. Twelve fitted masks are open units. Its 45 word entries include 12 exact under the adapter's normalization. The editorial ledger labels 11 spans exact. A single restored span uses two editorial words. These counts describe the fitted version, and the original printed denominator remains 268.
