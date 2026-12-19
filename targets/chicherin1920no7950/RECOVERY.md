# Reproduce the provisional key and controls

Run the dependency-free replay with `python3 -IB replay.py`. The manuscript file has 523 slots. Insert masks in padded wire positions 56, 321 and 526, counting from one. Fill the 26 columns in the wire-block order given by the rank. Columns 0–5 contain 21 cells and columns 6–25 contain 20. Read across the rows. The inverse recovers the padded wire exactly, and removing its three model masks recovers the manuscript stream. The replay verifies both sets of physical rows, the two image corrections, the selected search row, the terminal layout alternatives and all 100 spans of the frozen reading. The stock adapter checks ten explicitly selected stable literal spans. It is a smoke test of the mapping and makes no claim about the document’s reading extent. [Candidate rank](key.json) · [Replay](replay.py) · [Position trace](evidence/position_trace.tsv)

## Rerun the original searches offline

Use Python with NumPy available in isolated mode, Apple Clang 21 with libc++ for exact seeded rows, and a local DB checkout containing the nineteen hashed reference files. Both Python 3.12.16 with NumPy 2.3.5 and Python 3.9.6 with NumPy 2.0.2 reproduced the model and results on arm64 macOS. Other C++ libraries can shuffle the same seeds differently. The model table is little-endian float32. The fitter uses the original random seeds, shuffle procedure and annealing budgets. The runner checks the training sources and model digest, recompiles the two fitters, reruns every preserved row and compares scores, ranks and projections after sorting. No downloaded model, plaintext of the target or local workspace path is required.

```sh
export GIT_NO_LAZY_FETCH=1
python3 -IB recovery/refit.py /path/to/cyphersolver /path/to/new/work-directory
```

| Stage | Rows | Strongest historical fit | Best shuffle | Meaning |
|---|---:|---:|---:|---|
| [First width screen](recovery/next6705.tsv) | 48 | 0.56679782 | 0.01335373 | First transcription at widths 11–34. Width 26 gives disconnected phrases. |
| [Early paired padding](recovery/edited.tsv) | 10 | 0.71929251 | −0.07822416 | First transcription with paired position hypotheses, using the no-gap fitter. |
| [Early gap search](recovery/follow2.tsv) | 32 | 0.81293923 | −0.07681270 | First transcription, with raw, single and paired short-group layouts and movable gaps. |
| [Corrected layout alternatives](recovery/rev.tsv) | 30 | 1.16341074 | −0.03543627 | Fifteen one- or two-group layouts on the visually corrected ink, one shuffle per layout. |
| [Selected model and controls](recovery/6705v.tsv) | 40 | **1.16341074** | **−0.01252059** | Observed selected layout and 39 matched shuffled refits, all at width 26. |

Each score is the sum of marginal four-gram log likelihood ratios divided by file length after padding. Shuffles reorder legible letters while preserving the mask positions in each input stream. The selected run uses 48,000 iterations per restart and 16 restarts per trial. The controls are retrospective and condition on settings selected from the dispatch. The confidence of individual letters does not follow from that comparison. [Exact variable-gap source](recovery/variable.cpp) · [Earlier fitter](recovery/fit.cpp) · [Model builder](recovery/model.py) · [Model input hashes](recovery/source-hashes.txt) · [Refit script](recovery/refit.py)

The corrected-scan jobs also used a larger search budget than the early layout tests. The strongest single-short-group trials scored 0.740226 for OQSE and 0.848416 for TVIN. The two closest paired alternatives score 1.16046 and 1.15545. The closest alternative gives `SHESTQ DEVIATQ ?DIN` for the first serial, `LIVVINOV` for Litvinov and `D?A` for the end of the second serial. Under the preferred rank a full sweep of 526 end-mask placements gives five leading zero-based offsets 525, 523, 524, 522 and 521. Their projected differences occur at 416, 442, 468, 494 and 520. Substituting the tentative stain reading RO without refitting yields `SK?REE` and `OODIN`, and scores 1.16029411. Both original masks are preserved. [Five tail variants](recovery/tail-near.tsv) · [Corrected layout runs](recovery/rev.tsv)

The packaged preparation reproduces the 6705-only part of the original `cross.py` in `replay.py`, using group coordinates to reconstruct all 15 corrected trial streams. The original `verify_new.py` inverse and offset checks are implemented here by the independent replay and refit. Only this dispatch’s rows are copied out of the shared multi-message logs. Each recovered row round-trips either the observed stream or a matched shuffled stream. Two clean local rebuilds produced 160 identical rows each, and the tail sweep was independently checked in both regenerated models.
