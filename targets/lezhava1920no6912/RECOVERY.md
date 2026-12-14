# Reproduce the two layouts

Run `python3 -IB replay.py` from this target. It checks the manuscript rows and both forward and inverse projections, the rotated rank vectors, the edited quotations, and the visible cells of `KAS`. The repository replay adapter checks the exact spans shared by the two selected projections. The position of the mask and the rendered semantic conjectures remain provisional.

| Job input and exact seed name | Wire evidence | Width-13 rank | Projection |
| --- | --- | --- | --- |
| `streams/6910ink.txt` | [127 visible letters](ciphertext.txt), with `LLTS` and `IIQ` intact | [Original-layout order](evidence/literal-key.json) | [Original-layout output](evidence/literal-projection.txt) |
| `streams/6910norm.txt` | [128 positions](evidence/normalized-wire.txt), with `LL?TS` and `IIQ` | [Normalized order](key.json) | [Normalized output](decryption.txt) |

Each key gives the zero-based wire-block rank for each plaintext column. At 127 letters the first ten plaintext columns have ten positions, with nine in each remaining column. At 128 positions the first eleven have ten, with nine in each remaining column. Place each wire block into its corresponding plaintext column and read by rows. The inverse visits those columns in wire order. The selected normalized order rotates the literal order right by one position.

The 128 possible insertions hold the **normalized key fixed**. Column two of the [saved table](recovery/6910offset.tsv) is the zero-based insertion offset. Its leading entry is offset 47, or wire position 48, projecting to cell 92. The runner-up is offset 48, or wire position 49, projecting to cell 105. Their scores are **1.532854** and **1.476619**. The runner-up places the unknown after T and leaves the first letter of `TRI` masked. The ranking depends on the normalized fit. The image shows `LLTS` and gives no separate glyph for this inserted place.

## Regenerate the score and trial rows

Use a DB tree with the [19 frozen model inputs](recovery/source-hashes.txt), Python with NumPy, and Apple Clang with libc++. Other C++ standard libraries may give different seeded shuffles. Run from this target folder and give a new working folder outside the checkout.

```sh
export GIT_NO_LAZY_FETCH=1 PYTHONDONTWRITEBYTECODE=1
python3 -B recovery/refit.py /path/to/cyphersolver /path/to/new/work-folder
```

The script checks the [fitting inputs and sources](recovery/fit-input-hashes.txt), rebuilds and hashes the model, compiles the exact [fit source](recovery/fit.cpp), and reruns the [width screen](recovery/short.jobs) and the [selected-width tests](recovery/shortlist.jobs). It compares all 140 rows by content after sorting, then reproduces the entire insertion table. In the [model builder](recovery/model.py), the all-masked log ratio is fixed at zero to match the archived model digest. Both distributions sum to one at that entry.

Both jobs assign seeds by `13107 + unsigned(stoi(name))*37 + width*85 + trial*20031`. Both exact seed names begin with `6910`. At width 13 the resulting seed is `269882 + trial*20031`. The input letters and presence of the mask differ between the streams. The two control sets reuse the seed sequence and should be interpreted separately. Widths 11–30 were screened with one original and one shuffled trial per width. The shortlisted reruns use **48,000 steps and 16 restarts** per trial, as does the width screen.

| Input | Top original across widths | Top shuffled control across widths | Selected-width shuffles | Selected-width max |
| --- | --- | --- | ---: | --- |
| `6910ink` | **1.255820**, width 13 | **0.939789**, width 30 | 19 | **0.293288** |
| `6910norm` | **1.532854**, width 13 | **1.056493**, width 28 | 39 | **0.329512** |

The selected-width runs assess the fitted comparison after choosing the width. The offset ranking and both fitted inputs use the same surviving message. [Width results](recovery/short.tsv) · [Selected-width results](recovery/shortlist.tsv)
