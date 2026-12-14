# Reproducing the 6953 layout and key trials

From this target, the fast replay needs Python and the text files provided here.

```sh
python3 -IB replay.py
python3 -IB replay.py --positions
python3 -IB replay.py --projections
```

The replay reconciles both original streams with their group ledgers, checks the exact omitted cells and inverses the width-23 permutation to the corresponding fitted inputs. The position trace uses one-based offsets into each original witness. The projection output includes the two 249-position manuscript models, the 249-position typed model, both full-length controls at the held rank, and the separate weaker refit. The saved stock adapter maps 36 editor-bounded primary spans back to manuscript positions. Its totals are mechanical. The primary frozen word count treats the exact suffix of a restored compound separately. [Key](key.json) · [Primary spans](evidence/primary-spans.tsv) · [Alternate spans](evidence/alternate-spans.tsv) · [Adapter differences](replay.tsv)

## Numerical recipe

Provide a local Cyphersolver tree containing the 19 hashed model sources, and a new writable directory. The runner requires Python with NumPy and a C++17 compiler. The two checks used Python 3.9.6, NumPy 2.0.2 and Apple Clang 21.0.0 with libc++ on arm64 macOS. Standard library and floating-point differences can change the numerical search trace on a different platform.

```sh
sh recovery/refit.sh "$db" "$work"
```

The runner verifies the model inputs, rebuilds the float32 model, checks its digest, compiles the fitter, reconstructs the three ciphertext inputs, and compares **all 205 historical and shuffled fit rows** to the saved records. Each row retains its stream, trial, width, score, rank and projection. It also independently scores all 250 possible ordered five-cell window removals, checks the exact archived 236 distinct results, and scores both full copies and the three fitted-length copies at the provisional rank. The model and the original fitting code are the same as in the SALAMBO 416 reconstruction. The Russian four-gram trainer uses the frozen Wikipedia corpus and transliteration from the Stomoniakov study, with additional counts from separately read traffic. The scorer integrates over masks. The permutation search uses simulated annealing on ragged columns and randomizes readable letters in its shuffled controls. [Trainer](recovery/model.py) · [Fitter](recovery/fit.cpp) · [Source manifest](recovery/source-hashes.txt) · [Model digest](recovery/model-hash.txt) · [Runner](recovery/refit.sh)

| Input and search | Widths | Trial-0 scores of interest | Same-width maximum shuffle |
| --- | --- | --- | --- |
| Full manuscript | 10–33 | 0.512366 highest raw, width 33. 0.321816 at width 24, largest gap over its shuffle. | 0.412388 at 33 and 0.114501 at 24, one each |
| Primary omission `ROCEI`, width screen | 11–29 | 1.148930 at width 23 | 0.213032 of 2 |
| Primary omission, same fitting settings | 23 | 1.148930 | 0.269646 of 19 |
| Primary omission, different restart schedule | 23 | 0.898601 | 0.293623 of 39 |
| Alternate omission at `OLQNT` after the deletion sweep | 23 | 1.548890 | 0.260673 of 39 |
| Typed edge omission, exact order transfer from the primary fit | 23 | 0.853710 | No shuffled refit for this copy |

Saved runs and exact parameters are in [full manuscript](recovery/ink6911.tsv), [width screen](recovery/oct.tsv), [fixed-width repeat](recovery/octfull.tsv), [weaker refit](recovery/deep6911.tsv), and [alternate refit](recovery/alt6911.tsv), with same-named `.jobs` files. The weaker run's projected text agrees at 165/249 with the primary. The strongest alternate was selected after trying every deletion at the fixed order. Its 39 shuffles condition on the already selected tape, so they give no selection-adjusted probability for that omission. The transfer uses two witnesses to the same message. [Complete fixed-order deletion sweep](evidence/sliding-deletions.tsv) · [Replay source](replay.py) · [Independent deletion and scoring check](recovery/deletions.py)

The primary width and the omission of ROCEI were also selected on this material. The fixed-width controls measure the fit on that chosen layout. They do not test the full process of choosing a layout. The three tied starts at positions 211–213 give identical inputs. Other nearby windows also preserve parts of the reading.
