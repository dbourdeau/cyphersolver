# Reproduce the order, reading ledger and column search

From this folder, run `python3 -IB replay.py`. The script checks the frozen input hashes, all 197 handwritten groups across 36 rows, all 984 position-to-ink references, both observed search winners and the Russian and English extracts. At width 33, plaintext columns 0–26 have 30 letters and columns 27–32 have 29. The key records each natural plaintext column’s zero-based rank in the written wire. Fill in rank order, then read left to right by rows. The inverse recovers every literal received letter, including all letters in the three irregular physical groups. [Key](key.json) · [Wire](ciphertext.txt) · [Projection](decryption.txt) · [Positional trace](evidence/trace.tsv)

The adapter uses one input label per frozen non-marker span and supplies each literal’s wire position. It treats the 59 spans flagged for repair and the 5 unresolved spans as holes. The 22 marker spans stay in the trace. The 79 exact spans are exact under the first reader’s transliteration and segmentation conventions. The bilingual edition keeps the proposed readings separate from the mechanically scored values. [Span ledger](evidence/frozen-spans.tsv) · [Frozen first reading](evidence/frozen-reading.md)

## Repeat the search offline

Use Python with NumPy available in isolated mode, a C++17 compiler and a local cyphersolver tree holding the 19 hashed corpus files. Python 3.9.6, NumPy 2.0.2 and Apple Clang 21.0.0 with libc++ on arm64 macOS match the saved records. The language table is little-endian float32. The same seeded shuffle can vary between standard libraries.

```sh
export GIT_NO_LAZY_FETCH=1 PYTHONDONTWRITEBYTECODE=1
python3 -IB recovery/refit.py /path/to/cyphersolver /path/to/new/work-directory
```

The runner verifies the 19 training input hashes, rebuilds the language table with the pinned recipe, checks its digest, compiles the original fitting source and reruns the two recorded jobs. It compares each trial’s score, key and projection, sorting rows to accommodate parallel execution order. It also checks that all trial inverses have the correct letter multiset, that every historical trial inverts to the observed stream and that the saved score agrees with the model’s objective. [Source hashes](recovery/source-hashes.txt) · [Model](recovery/model.py) · [Model hash](recovery/model-hash.txt) · [Fitter](recovery/fit.cpp) · [Offline runner](recovery/refit.py)

- **Width screen** spans widths 11–34. Each width has one observed and one shuffled input for 48 rows. The observed winner scores 1.007418981 per position at width 33. The highest shuffled score across the screen is −0.199212966, also at width 33. [Job](recovery/next6699.jobs) · [Rows](recovery/next6699.tsv)
- **Fixed-width run** has the observed input and 39 shuffled refits at width 33. The highest shuffle is trial 32 at −0.163248878. The historical winner retains the same order and score. Both jobs use 44,000 annealing iterations per restart and 13 restarts. [Job](recovery/large.jobs) · [Rows](recovery/large.tsv) · [Original fixed-width control summary](recovery/controls.tsv)

The model was trained on shared repository texts from other cases. Neither the July article nor this dispatch’s editorial reading entered the fit. These comparisons are conditional on the dispatch used to choose its width and order. The full inverse and saved trials establish reproducibility. A separate transmission would be needed to test portability. [Prior sources and print comparison](PRIOR_ART.md)
