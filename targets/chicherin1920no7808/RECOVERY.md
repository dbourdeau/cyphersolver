# Reproduce the order, reading ledger and candidate search

Run `python3 -IB replay.py` from this folder. The [rank](key.json) gives the zero-based wire-block rank for each plaintext column. At length 538, plaintext columns 0–12 have 22 letters each, and columns 13–24 have 21. Fill the columns in wire-block order and read by rows. The script checks the inverse, all 108 manuscript groups, both job winners, the 74 lexical spans, the 18 mapped substitutions and both bilingual texts against their freeze. The adapter brackets all 12 lexical repairs and excludes 14 service or separator spans. The stock repository comparator folds `U` and `V`, so it reports 63 normalized matches and 11 marked differences. The strict count is 62 exact and 12 repaired because it counts `SOUET` → `SOVET` as a repair. [Wire](ciphertext.txt) · [Projection](decryption.txt) · [Reading ledger](evidence/frozen-spans.tsv)

## Repeat the search

Use Python with NumPy available in isolated mode, a C++17 compiler, and a local DB tree holding the hashed reference files. Python 3.9.6, NumPy 2.0.2 and Apple Clang 21.0.0 with libc++ on arm64 macOS match the archived rows. Different standard libraries may shuffle the same seed differently. The model digest expects a little-endian float32 table.

```sh
export GIT_NO_LAZY_FETCH=1 PYTHONDONTWRITEBYTECODE=1
python3 -IB recovery/refit.py /path/to/cyphersolver /path/to/new/work-directory
```

The runner checks all 19 model inputs, regenerates the four-gram weights, checks their digest and compiles the original fitting source. The model represents completely masked windows by their exact log ratio of zero. The C++ process receives the reconstructed language table, the job settings and the cipher stream bytes. The script then compares every saved rank, score and projection, sorting the records to accommodate parallel execution order. The two searches use the same full observed cipher stream. The chronicle was consulted after both the fit and the language freeze. [Source hashes](recovery/source-hashes.txt) · [Model hash](recovery/model-hash.txt) · [Model](recovery/model.py) · [Fitter](recovery/fit.cpp) · [Runner](recovery/refit.py)

- The screen has **48 rows**, widths 11–34 with one historical and one shuffled input per width. The observed winner is width 25 at 1.57832254 per cell. The best screen shuffle across widths is 0.018187 at width 34. Each job uses 44,000 annealing iterations per restart and 13 restarts. [Screen job](recovery/screen.jobs) · [All screen rows](recovery/screen.tsv)
- The selected-width search contains the observed text and **39 shuffled refits** at width 25. The observed score remains **1.578322541** and the best shuffled score is **−0.094491392**. This run uses the same iterations and restarts. Its comparison conditions on the width selected for this dispatch. [Refit job](recovery/deep.jobs) · [All refit rows](recovery/deep.tsv)
