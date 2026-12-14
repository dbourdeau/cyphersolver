# Reproducing the SALAMBO 7796 recovery

Run `python3 -IB replay.py` in this folder. The script verifies both frozen 155-letter transcriptions, projects and inverts the rank, and checks the position trace and all editorial span boundaries. In a repository checkout, `python3 -IB docs/_replay.py lezhava1920no7796 --check` regenerates the saved key replay. The adapter treats `X` and the three STOP-like forms as punctuation. It brackets the editorial office name and marks the open surname. [Key](key.json) · [Position trace](evidence/position-trace.tsv) · [Repository count](replay.json)

## Rebuild the numerical search

Use a local Cyphersolver tree with all hashed training inputs, Python with NumPy available in isolated mode, and a C++17 compiler. Run from the target folder with `db` pointing to that tree and `work` to a new writable directory.

```sh
sh recovery/refit.sh "$db" "$work"
```

The runner verifies the training files and resulting weights by SHA-256. It compiles the fitter and runs the original jobs with the untouched input label **`6703ink`**. The label is part of the fitter’s seed expression through its integer prefix, and identifies the stream and result rows. The full label is fixed in the archived jobs for exact replay. Ragged columns and shuffle controls use the same score, a log ratio of a smoothed Russian transliteration four-gram model against independent letter frequencies. Training uses the frozen Stomoniakov transliteration corpus and the earlier Soviet readings named in the manifest. The runner compares all 80 generated score, order and projection rows with the saved files after sorting. Apple Clang 21.0.0 with libc++ on arm64 macOS, Python 3.9.6 and NumPy 2.0.2 reproduce the files. Other C++ libraries may shuffle the same seed differently. [Fitter](recovery/fit.cpp) · [Model trainer](recovery/model.py) · [Training hashes](recovery/source-hashes.txt) · [Weights hash](recovery/model-hash.txt) · [Runner](recovery/refit.sh)

| Test | Original settings | Result |
| --- | --- | --- |
| Initial search | Widths 11–30, one real and one shuffled fit at each width, 16 restarts of 48,000 proposals per fit | Real width 15 at **1.64226**, matching shuffle **0.107528**. Real width 30 at **1.60658** has a disrupted ordering. |
| Selected-width comparison | Width 15, real input and 39 shuffled inputs, same number of restarts and proposals | Same real projection at **1.64226**. Strongest shuffle **0.201282**, trial 19. |

The extended comparison conditions on the chosen width. The second image pass confirms the wire used in the search. Both photograph readings come from a single witness. [Initial jobs](recovery/short.jobs) · [Initial scores and projections](recovery/short.tsv) · [Selected-width jobs](recovery/shortlist.jobs) · [Selected-width scores and projections](recovery/shortlist.tsv)
