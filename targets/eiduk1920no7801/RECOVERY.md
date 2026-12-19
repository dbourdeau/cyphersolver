# Reproducing the SALAMBO 7801 trials

In this folder, `python3 -IB replay.py` checks both manuscript rolls, the width-26 permutation and inverse, all source positions, the offset summary and the editorial spans. From a Cyphersolver repository containing the target, `python3 -IB docs/_replay.py eiduk1920no7801 --check` reproduces the marked reading comparison. [Key](key.json) · [Position trace](evidence/position-trace.tsv) · [Stock replay](replay.json)

## Numerical replay

Use a local Cyphersolver tree containing the hashed training files and Python with NumPy available in isolated mode. With `db` that local tree and `work` a new writable directory, run:

```sh
sh recovery/refit.sh "$db" "$work"
```

The runner rebuilds the hashed model, compiles the two C++17 fitters and saves all three refit tables. It uses the original seed and stream label `6702ink` and the unaltered 526-letter ciphertext. For the insertion tests the C++ fitter places five implicit unknowns in the ranked wire and optimizes the rank and the selected group boundary together. Controls shuffle the observed letters while preserving their frequency counts. Apple Clang 21.0.0 with libc++ on arm64 macOS, Python 3.9.6 and NumPy 2.0.2 reproduce every row. Standard libraries may shuffle the same seed differently. [Unpadded fitter](recovery/fit.cpp) · [Insertion fitter](recovery/gap.cpp) · [Training code](recovery/model.py) · [Training hashes](recovery/source-hashes.txt) · [Model hash](recovery/model-hash.txt)

| Search | Settings | Real result |
| --- | --- | --- |
| Initial miss | Widths 11–34, real and one matched shuffle per width, 13 restarts of 44,000 proposals | Maximum **0.0991821** at width 26; fragmentary projection |
| Search with five unknowns at a group boundary | Widths 18–31, real and one matched shuffle per width, 20 restarts of 73,000 proposals | Maximum **0.978349** at width 26 and group boundary 260 |
| Selected-width controls with the same five-cell model | Width 26, real and 39 shuffle trials, same restarts and proposals | Real **0.978349**; strongest shuffle **−0.0453066** |

**Layouts tried before the 531 model.** One: the literal 526-letter stream, at widths 11–34 with one matched shuffle per width (48 rows in `recovery/next6702.tsv`). It missed. The 531 model was the second layout. Its boundary search let the five-cell insertion move to any group boundary at widths 18–31 (28 rows in `recovery/slide.tsv`), and the selected-width test then ran width 26 with 39 shuffles (40 rows). These are all 116 trial rows. Read the 39-shuffle comparison against that history: the width, the insertion length (from the indicator suffix 531) and the boundary were chosen on this message.

The runner compares all 116 rows with the historical tables after sorting. The selected-width test is conditional on the same-message width and layout search. `reproduce.py` recomputes the archived scores with the hashed weights and exhaustively slides the five unknowns across all 527 possible offsets using the unchanged rank. It emits the supplied offset TSV byte for byte. [Initial job](recovery/next6702.jobs) · [Initial table](recovery/next6702.tsv) · [Boundary search job](recovery/slide.jobs) · [Boundary search table](recovery/slide.tsv) · [Selected-width job](recovery/slidefull.jobs) · [Selected-width table](recovery/slidefull.tsv) · [Offset script](recovery/reproduce.py) · [Offset TSV](recovery/offset6702.tsv)

| Fixed rank | Score per cell | Effect |
| --- | ---: | --- |
| Unpadded 526 letters | −0.7602120 | Control using the 531-position rank |
| Insert after 260 | 0.9783494 | Highest among group boundaries and the frozen reading’s source |
| Insert after 258 | 0.9892016 | Highest over all offsets; changes four cells relative to 260 |

The top five offsets, in descending score order, are **258, 257, 260, 259 and 261**. They share **523 of 531 projected cells**. In the 258 variant two visible Es move from projected 356 and 382 to 486 and 512. The words corresponding to “dispatch” and “greatcoats” then have masks, while the last phrase begins `REALQNYE` and has `PRIEDULICRNO`. The last clause remains unresolved. The documentary clue is the indicator, and the image spacing leaves the putative loss location open.
