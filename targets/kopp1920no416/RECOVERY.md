# Reproducing the SALAMBO 416 trials

Run the fast replay from this folder. It needs only Python and the files in the target.

```sh
python3 -IB replay.py
python3 -IB replay.py --positions
python3 -IB replay.py --wire
```

The fast replay reconstructs the selected stream from the first-pass groups, applies the rank, inverts the result and traces each projected position to the ink or a layout pad. The position ledger covers the full grid. The repository adapter compares the editorial spans with that projection and excludes 13 service or delimiter spans. The adapter compares 48 editorial spans. Eighteen match exactly, 27 differ with marked repairs and three remain open. Both the span division and the key come from this projected text. [Repository replay summary](replay.json) · [Repository replay differences](replay.tsv) · [Editorial segmentation](evidence/segmentation.tsv)

## Complete numerical rerun

Use Python with NumPy available in isolated mode and a C++17 compiler. Set `db` to a local Cyphersolver tree containing the hashed sources. Supply a new, writable directory for the outputs.

```sh
sh recovery/refit.sh "$db" "$work"
```

The runner verifies the 19 named training files, rebuilds the model, compiles the fitter and constructs all five screen inputs from `ink-first.txt`. It reruns the 220-row width and layout screen and the 40-row selected refit, then compares every saved score, rank and projection. Python 3.9.6, NumPy 2.0.2 and Apple Clang 21.0.0 with libc++ on arm64 macOS reproduce the supplied files. Standard libraries can shuffle the same seed differently. The weights hash applies to a little-endian float32 table. [Training source hashes](recovery/source-hashes.txt) · [Model hash](recovery/model-hash.txt) · [Runner](recovery/refit.sh)

The fitter and trainer are copies of the corresponding source files supplied with the SALAMBO 671 package, `targets/kopp1920no671/recovery/fit.cpp` and `model.py`. The 416 package includes them so the numerical replay also works by itself. The model uses the Stomoniakov study's frozen Russian Wikipedia corpus and seeded transliteration, plus counts from the earlier readings named in the manifest. It scores each four-cell window by its log ratio to the independent-letter model and sums over unknown positions. The fitter searches permutations of ragged columns by simulated annealing. Shuffled ciphertext controls preserve both the masks and the multiset of observed letters. [Fitter](recovery/fit.cpp) · [Trainer](recovery/model.py) · [Stomoniakov study](https://cyphersolver.com/stomoniakov1921.html)

The initial jobs tried widths 11–32 for the literal stream and four layout hypotheses. Each width and stream had a real fit and one shuffled refit. The additional 40-row job refits the selected stream at width 26 on the historical input and 39 shuffles. It tests the chosen layout and width conditionally. The frozen-order rank comparison uses both fitted keys and supplies no independent test of either layout. [Screen jobs](recovery/screen-jobs.txt) · [Screen results](recovery/screen-expected.tsv) · [Selected refit job](evidence/refit-job.txt) · [Full refit results](recovery/refit-expected.tsv)

The dispatch 671 key snapshot is a byte-for-byte copy of `targets/kopp1920no671/key.json` from [the companion submission](https://github.com/dbourdeau/cyphersolver/pull/2120). To compare it with the companion copy directly, run `python3 -IB replay.py --sibling-key /path/to/kopp1920no671/key.json`. [Frozen companion key](evidence/no671-key.json) · [Catalogue 6757](https://cyphersolver.com/solve/6757.html)
