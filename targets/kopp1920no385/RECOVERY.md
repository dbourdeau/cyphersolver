# The 31-column candidate and its controls

The [typed transcription](ciphertext.txt) has 889 slots. The trial streams model `HIPM`, `TAP?` and `LIXN` with one extra mask each at the front, after two letters or after four letters. The original standalone terminal figure 3 is recorded in the ledger. The preferred middle-pad stream has 892 slots. A further block of 25 masks after offset 180 gives 917 cells. This offset counts cells after the three local normalizations. In the raw typescript the break is after position 179, between `WAXHM` and `LAPAI`. The 917-cell hypothesis is compatible with the suffix of the service number 30917. Its historical purpose remains open.

The key stores the zero-based transmitted block rank of each plaintext column. The first 18 plaintext columns have 30 cells, the remaining 13 have 29. Assigning transmitted cells in rank order and projecting row by row reproduces the [917-cell output](decryption.txt) from the [provisional order](key.json). The frozen ranking keeps the three modeled normalization slots and the 25-position omission separate from printed or illegible marks. [Rows and exact indices](evidence/frozen/typed/groups.tsv) · [Five literal replay anchors](evidence/anchors.tsv)

## Typed-only fits

The original width screen covered 19–34. The literal 889-cell stream reached **0.16367544** and the best screen without a contiguous insertion reached **0.24359563**. The variable-gap raw-stream fit, which allowed a wider 28-position insertion, reached **0.16697217** at offset 135. All three 892-cell padded variants recover the same 31-column rank and the gap after offset 180 when a 25-position block is allowed. Their per-cell scores are **1.03911066**, **1.06756801** and **1.04307528** in pad 0, 2 and 4 order. The separate 39-shuffle refit at the selected width and frame gives a maximum of **−0.14951813**. The archived summary’s **−0.196** is the shuffled mean rounded to three places, as reported in its ranking line. [Verified fit summary](evidence/transfer/fit-summary.tsv) · [Unpadded and fixed-length screen](recovery/wires.tsv) · [Variable-gap screen](recovery/wiresv.tsv) · [All 40 selected-setting fits](recovery/pair395.tsv)

## Fixed-order transfer from the manuscript

| Image reading | Strip as entered | Observed local score | Permutation maximum | Shift maximum |
| --- | --- | ---: | ---: | ---: |
| 22/25 tentative visual comparison after fitting | `VVE?B AI?PY OEMMT NAPRQ ?EOIS` | 123.17748741 | 74.85622545 | 42.71684450 |
| 23/25 conservative independent ink reading | `VVE?B AIH?Y OEMMT NAPRQ REOIS` | 134.08303312 | 80.48219010 | 41.14381208 |
| 25/25 unmasked first-pass alternative | `VVEGB AIHPY OEMMT NAPRQ REOIS` | 131.81041801 | 76.01903357 | 31.70384937 |

The original tentative comparison masked positions 4, 8 and 21. The independent ink review masks positions 4 and 9. The final row retains G/Q and P/F doubts from that ink review. These counts refer to filled cipher cells, with no implied word coverage. The 23-letter diagnostic was recomputed for this dossier using the same procedure. All three were compared with 9,999 seeded fixed-mask permutations and all 24 nonzero circular shifts. In each comparison zero controls reached the unshifted local score. The local baseline with 25 masks is 69.71445585. The local statistic sums the four overlapping four-gram windows for every projected strip position, counting each visit. The permutations preserve the strip’s visible-letter multiset and keep its masks fixed. Circular shifts move the entire strip, including masks. The width, framing and position were selected on the typescript, while the manuscript test is a retrospective comparison of the two copies of this message. These controls condition on those choices and measure language-model fit. They leave individual glyph disputes open. [Transfer summaries](evidence/transfer/transfer-summary.tsv) · [Conservative letter-by-letter trace](evidence/transfer/conservative23-trace.tsv) · [Image alternatives](evidence/frozen/ink/variants.tsv)

## Offline replay

From this target folder with Python 3.9 or newer, run:

```sh
python3 -IB replay.py
```

The script checks both literal witness streams, all three normalization layouts, the frozen projection and each separate strip projection and trace. `--write-evidence` regenerates the derived artifacts. The repository adapter uses five literal samples. The [reading ledger](evidence/frozen/reading/spans.frozen.tsv) records all 14 contiguous editorial spans across the projection, including repairs.

To rebuild the language model and all 296 archived trial rows, use a local cyphersolver checkout containing the [19 checked inputs](recovery/source-hashes.txt), Python with NumPy 2.0.2, and Clang C++17 with libc++ (tested with Apple Clang 21). The annealer seeds and tasks are in the shipped sources and job lists. Exact shuffle traces may depend on the C++ standard library.

```sh
python3 -IB recovery/refit.py /path/to/local/cyphersolver /path/to/new/workdir
python3 -IB recovery/controls.py /path/to/new/workdir/marginal.bin
```

The refit verifies the regenerated model hash and compares sorted rows against the archived trial sets. The controls independently invert and score those rows, regenerate all strip controls, and compare the archived and newly generated score tables. No images or model binary are required in this dossier.

## Rebuilding the archived ledgers

These optional steps use copies so that the frozen ledgers stay unchanged. From this dossier run the following commands with Python 3. The typed directory name preserves the original relative reference in the handwriting comparison. For the numerical refit above, NumPy must be importable by the interpreter in isolated mode.

```sh
scratch=$(mktemp -d)
cp -R evidence/frozen/typed "$scratch/solve_kopp_adjacent_2026-12-12"
cp -R evidence/frozen/ink "$scratch/ink"
cp -R evidence/frozen/reading "$scratch/reading"
(cd "$scratch/solve_kopp_adjacent_2026-12-12" && python3 -IB build.py.txt)
(cd "$scratch/ink" && python3 -IB compare.py.txt)
(cd "$scratch/reading" && python3 -IB freeze_spans.py.txt)
cmp "$scratch/solve_kopp_adjacent_2026-12-12/groups.tsv" evidence/frozen/typed/groups.tsv
cmp "$scratch/ink/alignment.tsv" evidence/frozen/ink/alignment.tsv
cmp "$scratch/reading/spans.frozen.tsv" evidence/frozen/reading/spans.frozen.tsv
```
