# Reproduce both orders and competing layouts

Run `shasum -a 256 -c PACKAGE_SHA256.txt` and `python3 -IB replay.py` from this folder. It independently extracts both reviewed diplomatic streams, constructs the two original fit inputs, reverses both projected reorders, and regenerates the collation choice and difference ledgers. The inline `[T]`, crossed-e and bracketed struck-group markings remain in the diplomatic rows. Only A–Z and question marks enter the continuous witness transcriptions. The ten-letter fused span of 468 remains integral in the length accounting. All profile reading statuses remain **decoded, not read**. [467 key](wires/467-key.json) · [468 key](wires/468-key.json) · [Primary 467 output](wires/467-projection.txt) · [Primary 468 output](wires/468-projection.txt)

## Original fits and rival hypotheses

| Dispatch | Earlier body and competition | Preferred job and framing | Observed / best shuffled refit |
| --- | --- | --- | --- |
| 467 | The 1,003-position initial ink screen gave 0.284818 at width 25. The forced raw 999-cell search gave −0.0368291. The earlier 1,004-cell `6695g0` fit at width 25 scored 0.447164. | `fv`, label `6695g0to999`. Earlier local preprocessing prepended masks to short groups and shortened the fused eleven-letter spans and the overtyped group. The selected offset 295 omits the residual `X?SZX` from the 1,004-cell tape. | **0.89995680 / −0.27594653**, 39 refits at width 25 with the deletion fitted within the trial. |
| 468 | The 730-position initial ink screen gave −0.0176589 at width 27. An earlier forced 729-cell result reached 0.121757. A later 728-cell competitor scored **0.91462** after a one-cell deletion at 675, with offset measured on the `6696g4` tape. | `deep`, label `6696g4`, width 27. Short groups gain a terminal mask and longer six-letter groups lose their terminal letter, leaving the final short group unchanged. The resulting length agrees with the indicator suffix 729. | **0.91079648 / −0.16832186**, 39 refits at the selected width and frame. |

The preferred 468 uses the 729-cell frame despite the marginally higher 728-cell competitor. The suffix and the absence of independent evidence for an extra deletion motivate that decision. At 467 length 999, the first 24 natural columns carry 40 cells and the remaining one carries 39. At 468 length 729, all 27 columns carry 27 cells. The rank specifies wire-block order for natural columns. These tests concern the selected data and layouts and supply no independent confirmation of the historical key. [Original rank for 1,004 cells](evidence/fit/6695.key) · [Original projection](evidence/fit/6695.projection.txt) · [Length and offset competition](recovery/d.tsv) · [Preferred 467 controls](recovery/fv.tsv) · [Preferred 468 and older 467 controls](recovery/deep.tsv)

## Fixed-rank collation after the primary searches

The later deterministic grid holds each preferred rank fixed and applies the reviewed ink values. Within each short span it enumerates possible mask positions. Within each long six- or eleven-letter span it enumerates individual omissions. The overtyped 467 span is excluded in this stage and the separate `IJCSZ` stays. The grid optimizes the same general language score on this input. Its placements are hypotheses. The winner for 467 ties an alternative that places a mask next to an existing mask in the same short span, producing the same fitted text.

| Dispatch | Candidate layouts | Best fixed-rank score | Common projection cells among top 60 | Differences from primary |
| --- | ---: | ---: | ---: | ---: |
| 467 | 378,125 | 1.18570953 | 982/999 | 52 |
| 468 | 162,000 | 1.05235108 | 717/729 | 32 |

The top 60 scores and literal projections are deposited for each wire. The archived grid digests identify the entire float64 arrays. The replayed grid does not modify the primary projections or earlier language freeze. [467 best](evidence/collation/467.best.txt) · [468 best](evidence/collation/468.best.txt) · [467 alternatives](evidence/collation/467.variants.tsv) · [468 alternatives](evidence/collation/468.variants.tsv) · [All changed positions for 467](evidence/467-projection-changes.tsv) · [All changed positions for 468](evidence/468-projection-changes.tsv)

## Offline recomputation

Use an offline DB tree with the 19 hashed model inputs, Python with NumPy, and a C++17 Clang compiler. Python 3.9.6 and NumPy 2.0.2 on little-endian arm64 macOS with Apple Clang 21.0.0 and libc++ reproduce the records. A different standard library can implement seeded shuffles differently.

```sh
export GIT_NO_LAZY_FETCH=1 PYTHONDONTWRITEBYTECODE=1
python3 -IB recovery/refit.py /path/to/cyphersolver /path/to/new-run
python3 -IB recovery/controls.py /path/to/new-run/marginal.bin
```

The refitter regenerates the float32 scoring model and **all 528 trial rows** for these two wires. The optional `--preferred-only` runs the two deep batches, including the older 467 comparison. The verifier independently rescores, reverses and checks letter or mask inventories for all 528 rows. It also recomputes both full collation grids, comparing their digests and top 60 alternatives. `--grid-output /path/to/new-grid-directory` optionally saves the two regenerated binary score grids outside the dossier. The C++ code, jobs and input streams retain historical names for seed compatibility. The stock site adapter checks the 14 selected literal samples only. Those samples establish no prose-reading fraction. [Model input hashes](recovery/source-hashes.txt) · [Original fit source](recovery/fit.cpp) · [Variable framing source](recovery/variable.cpp) · [Independent quantitative check](recovery/controls.py) · [Grid digests](evidence/collation/grid-hashes.txt) · [Literal samples](evidence/anchors.tsv)
