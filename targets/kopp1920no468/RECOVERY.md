# Reproduce the 468 order and competing layouts

Run `shasum -a 256 -c PACKAGE_SHA256.txt` and `python3 -IB replay.py` from this folder. It independently extracts the reviewed diplomatic stream, constructs the original fit input, reverses the projected reorder, and regenerates the collation choice and difference ledgers. Only A–Z and question marks enter the continuous witness transcription. The ten-letter fused span remains integral in the length accounting. The profile reading status remains **decoded, not read**. [Key](wires/468-key.json) · [Primary output](wires/468-projection.txt)

Dispatch 467 on the same sheet has its own order and its own folder, [kopp1920no467](../kopp1920no467/RECOVERY.md). Until 13 December 2026 both wires shared one folder and one set of job files. The trial rows were divided by input tag; the fitter seeds each trial from the input label, width and trial number, so the division changes no row.

## Original fit and rival hypotheses

| Dispatch | Earlier body and competition | Preferred job and framing | Observed / best shuffled refit |
| --- | --- | --- | --- |
| 468 | The 730-position initial ink screen gave −0.0176589 at width 27. An earlier forced 729-cell result reached 0.121757. A later 728-cell competitor scored **0.91462** after a one-cell deletion at 675, with offset measured on the `6696g4` tape. | `deep`, label `6696g4`, width 27. Short groups gain a terminal mask and longer six-letter groups lose their terminal letter, leaving the final short group unchanged. The resulting length agrees with the indicator suffix 729. | **0.91079648 / −0.16832186**, 39 refits at the selected width and frame. |

The preferred fit uses the 729-cell frame despite the marginally higher 728-cell competitor. The suffix and the absence of independent evidence for an extra deletion motivate that decision. At length 729 all 27 columns carry 27 cells. The rank specifies wire-block order for natural columns. These tests concern the selected data and layouts and supply no independent confirmation of the historical key. [Length and offset competition](recovery/d.tsv) · [Preferred controls](recovery/deep.tsv)

## Fixed-rank collation after the primary search

The later deterministic grid holds the preferred rank fixed and applies the reviewed ink values. Within each short span it enumerates possible mask positions. Within each long span it enumerates individual omissions. The grid optimizes the same general language score on this input. Its placements are hypotheses.

| Dispatch | Candidate layouts | Best fixed-rank score | Common projection cells among top 60 | Differences from primary |
| --- | ---: | ---: | ---: | ---: |
| 468 | 162,000 | 1.05235108 | 717/729 | 32 |

The top 60 scores and literal projections are deposited. The archived grid digest identifies the entire float64 array. The replayed grid does not modify the primary projection or earlier language freeze. [Best](evidence/collation/468.best.txt) · [Alternatives](evidence/collation/468.variants.tsv) · [All changed positions](evidence/468-projection-changes.tsv)

## Offline recomputation

Use an offline DB tree with the 19 hashed model inputs, Python with NumPy, and a C++17 Clang compiler. Python 3.9.6 and NumPy 2.0.2 on little-endian arm64 macOS with Apple Clang 21.0.0 and libc++ reproduce the records. A different standard library can implement seeded shuffles differently.

```sh
export GIT_NO_LAZY_FETCH=1 PYTHONDONTWRITEBYTECODE=1
python3 -IB recovery/refit.py /path/to/cyphersolver /path/to/new-run
python3 -IB recovery/controls.py /path/to/new-run/marginal.bin
```

The refitter regenerates the float32 scoring model and **all 218 trial rows** for this wire (`deep` 40, `a` 52, `av` 42, `c` 72, `d` 12). The optional `--preferred-only` runs the `deep` batch. The verifier independently rescores, reverses and checks letter or mask inventories for all 218 rows. It also recomputes the full collation grid, comparing its digest and top 60 alternatives. `--grid-output /path/to/new-grid-directory` optionally saves the regenerated binary score grid outside the dossier. If NumPy is installed only for the user, `-I` hides it; run the two scripts with `-B` instead. The C++ code, jobs and input streams retain historical names for seed compatibility. The stock site adapter checks the 5 selected literal samples only. Those samples establish no prose-reading fraction. [Model input hashes](recovery/source-hashes.txt) · [Original fit source](recovery/fit.cpp) · [Variable framing source](recovery/variable.cpp) · [Independent quantitative check](recovery/controls.py) · [Grid digests](evidence/collation/grid-hashes.txt) · [Literal samples](evidence/anchors.tsv)

On 13 December 2026, after the split, `controls.py` rescored all 218 rows and reproduced the grid digest from this folder alone, and the `deep` batch was rerun and matched row for row.
