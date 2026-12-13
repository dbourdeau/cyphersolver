# Reproduce the 467 order and competing layouts

Run `shasum -a 256 -c PACKAGE_SHA256.txt` and `python3 -IB replay.py` from this folder. It independently extracts the reviewed diplomatic stream, constructs the original fit input, reverses the projected reorder, and regenerates the collation choice and difference ledgers. The inline `[T]`, crossed-e and bracketed struck-group markings remain in the diplomatic rows. Only A–Z and question marks enter the continuous witness transcription. The profile reading statuses remain **decoded, not read**. [Key](wires/467-key.json) · [Primary output](wires/467-projection.txt)

Dispatch 468 on the same sheet has its own order and its own folder, [kopp1920no468](../kopp1920no468/RECOVERY.md). Until 13 December 2026 both wires shared one folder and one set of job files. The trial rows were divided by input tag; the fitter seeds each trial from the input label, width and trial number, so the division changes no row.

## Original fit and rival hypotheses

| Dispatch | Earlier body and competition | Preferred job and framing | Observed / best shuffled refit |
| --- | --- | --- | --- |
| 467 | The 1,003-position initial ink screen gave 0.284818 at width 25. The forced raw 999-cell search gave −0.0368291. The earlier 1,004-cell `6695g0` fit at width 25 scored 0.447164. | `fv`, label `6695g0to999`. Earlier local preprocessing prepended masks to short groups and shortened the fused eleven-letter spans and the overtyped group. The selected offset 295 omits the residual `X?SZX` from the 1,004-cell tape. | **0.89995680 / −0.27594653**, 39 refits at width 25 with the deletion fitted within the trial. |

At length 999, the first 24 natural columns carry 40 cells and the remaining one carries 39. The rank specifies wire-block order for natural columns. These tests concern the selected data and layouts and supply no independent confirmation of the historical key. [Original rank for 1,004 cells](evidence/fit/6695.key) · [Original projection](evidence/fit/6695.projection.txt) · [Length and offset competition](recovery/d.tsv) · [Preferred controls](recovery/fv.tsv) · [Older 1,004-cell controls](recovery/deep.tsv)

## Fixed-rank collation after the primary search

The later deterministic grid holds the preferred rank fixed and applies the reviewed ink values. Within each short span it enumerates possible mask positions. Within each long six- or eleven-letter span it enumerates individual omissions. The overtyped 467 span is excluded in this stage and the separate `IJCSZ` stays. The grid optimizes the same general language score on this input. Its placements are hypotheses. The winner for 467 ties an alternative that places a mask next to an existing mask in the same short span, producing the same fitted text.

| Dispatch | Candidate layouts | Best fixed-rank score | Common projection cells among top 60 | Differences from primary |
| --- | ---: | ---: | ---: | ---: |
| 467 | 378,125 | 1.18570953 | 982/999 | 52 |

The top 60 scores and literal projections are deposited. The archived grid digest identifies the entire float64 array. The replayed grid does not modify the primary projection or earlier language freeze. [Best](evidence/collation/467.best.txt) · [Alternatives](evidence/collation/467.variants.tsv) · [All changed positions](evidence/467-projection-changes.tsv)

## Offline recomputation

Use an offline DB tree with the 19 hashed model inputs, Python with NumPy, and a C++17 Clang compiler. Python 3.9.6 and NumPy 2.0.2 on little-endian arm64 macOS with Apple Clang 21.0.0 and libc++ reproduce the records. A different standard library can implement seeded shuffles differently.

```sh
export GIT_NO_LAZY_FETCH=1 PYTHONDONTWRITEBYTECODE=1
python3 -IB recovery/refit.py /path/to/cyphersolver /path/to/new-run
python3 -IB recovery/controls.py /path/to/new-run/marginal.bin
```

The refitter regenerates the float32 scoring model and **all 310 trial rows** for this wire (`fv` 40, `deep` 40, `b` 52, `bv` 42, `c` 66, `d` 70). The optional `--preferred-only` runs `fv` and the older comparison in `deep`. The verifier independently rescores, reverses and checks letter or mask inventories for all 310 rows. It also recomputes the full collation grid, comparing its digest and top 60 alternatives. `--grid-output /path/to/new-grid-directory` optionally saves the regenerated binary score grid outside the dossier. If NumPy is installed only for the user, `-I` hides it; run the two scripts with `-B` instead. The C++ code, jobs and input streams retain historical names for seed compatibility. The stock site adapter checks the 9 selected literal samples only. Those samples establish no prose-reading fraction. [Model input hashes](recovery/source-hashes.txt) · [Original fit source](recovery/fit.cpp) · [Variable framing source](recovery/variable.cpp) · [Independent quantitative check](recovery/controls.py) · [Grid digests](evidence/collation/grid-hashes.txt) · [Literal samples](evidence/anchors.tsv)

On 13 December 2026, after the split, `controls.py` rescored all 310 rows and reproduced the grid digest from this folder alone, and the `fv` and `deep` batches were rerun and matched row for row.
