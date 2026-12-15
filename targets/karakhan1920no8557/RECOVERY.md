# Replay and rebuild dispatch 8557

From this directory, run `python3 -IB replay.py`. The standard-library script verifies the frozen file hashes, both 283-slot transcriptions, both projections, all disputed or masked positions, the two recorded winners and the bilingual text extracts. Use `python3 -IB replay.py --trace` for all 283 one-based mappings from projection to manuscript row, group and letter.

The rank assigns a zero-based wire block to each of 19 plaintext columns. For a grid of 283 cells, columns 0–16 have 15 cells each and columns 17–18 have 14. Fill those columns in rank order, top to bottom, then read across rows. The mask `?` occupies its original slot. Each tape round-trips with no shifts, added cells or substituted letters. [Rank](key.json) · [Fitted tape](ciphertext.txt) · [Cold tape](evidence/8557.txt) · [Replay](replay.py)

The adapter counts non-service editorial spans. It compares only the 12 exact spans and leaves 27 conjectural or unresolved spans open. It keeps masks as unvalued cells. The editorial ledger counts the damaged `RABOTF?` clause unit together, preserving the trailing mask associated with the uncertain preposition. The longer 23-span frozen interpretation groups words into context for the Russian and English texts. [Count ledger](evidence/token-ledger.tsv) · [Interpretation ledger](evidence/spans.frozen.tsv)

## Repeat the search

Use a local repository tree with the 19 hashed inputs, Python with NumPy available in isolated mode, and Clang with C++17. Python 3.9.6 with NumPy 2.0.2 and Python 3.12.16 with NumPy 2.3.5 both reproduce the model and all rows on arm64 macOS with Apple Clang 21.0.0 and libc++. The table digest expects little-endian float32. Compiler and standard-library differences can change a seeded annealing run.

```sh
export GIT_NO_LAZY_FETCH=1
python3 -IB recovery/refit.py /path/to/local/cyphersolver /path/to/new/work-directory
```

The runner checks input hashes, rebuilds the exact four-gram table used by the recovery, checks its digest and compiles the original fitter. The score uses log likelihood relative to independent letters, marginalizing over masks. The original fit invocation names the table and executable that were used. Both searches run 45,000 iterations per restart, with 12 restarts per trial. Trial zero uses the original `ciphertext.txt` byte for byte. Other trials shuffle the nonmasked letters and keep the same wire-mask locations. The runner compares each saved rank, score and projection after sorting the parallel output, then recomputes scores and checks the inverses. [Model inputs](recovery/source-hashes.txt) · [Model digest](recovery/model-hash.txt) · [Model](recovery/model.py) · [Historical invocation](recovery/fit-invocation.txt) · [Fitter](recovery/fit.cpp) · [Runner](recovery/refit.py)

| Run | Rows | Best observed per slot | Highest shuffle per slot |
| --- | ---: | ---: | ---: |
| Widths 12–35, one observed and two shuffles each | 72 | 0.618562066, width 19 | 0.439384619, width 34 trial 2 of 48 shuffled fits |
| Width 19, one observed and 39 shuffles | 40 | 0.618562066 | 0.100742431, trial 1 of 39 shuffled fits |

The 39-shuffle comparison is conditional on the selected width. The screen uses two shuffles at each width. The reading and historical checks followed the fit. The second ink transcription checks the same witness at a fixed rank. The evidence establishes a candidate order for this dispatch, with reuse on another message still open. [Screen jobs](recovery/55.jobs) · [All screen results](recovery/55.tsv) · [Selected-width jobs](recovery/55controls.jobs) · [All selected-width results](recovery/55controls.tsv)

## Expanded width comparison

A later check repeated the full search at all 24 widths with 39 shuffles per width. The best shuffled score rose to 0.589175 at width 35, compared with 0.618562 for the observed width-19 reading. The trial seeds depend on width, so this comparison uses 936 shuffled fits and does not assign a probability to the reading. The expanded run includes the earlier trials. The run has 960 rows, including 24 unshuffled fits. The replay and refit commands above include this extension. [Expanded job](recovery/55all.jobs) · [Scores, ranks and projections](recovery/55all.tsv)
