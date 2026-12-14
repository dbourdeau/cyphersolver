# Reproduce the transcription, provisional order and search

Run `python3 -IB replay.py` in this folder. It verifies the two image ledgers, all 175 written groups and both preserved pages. The key gives each plaintext column’s zero-based wire-block rank. At length 874, columns 0–15 have 34 positions and columns 16–25 have 33. Assign blocks in rank order and read the plaintext rows. The inverse returns the exact input. The glyph mask at wire 773 projects to position 858. The stock adapter checks ten selected literal examples in the recorded projection. The remaining text lies outside that spot check, which supplies no share of the document read. [Key](key.json) · [Both row ledgers](evidence/first-rows.tsv) · [Recheck](evidence/rechecked-rows.tsv) · [Spot checks](evidence/adapter-spans.tsv)

## Repeat the fitted searches

Use a Cyphersolver tree with the 19 hashed language-model inputs, Python with NumPy in isolated mode, and Apple Clang with libc++ on little-endian macOS. NumPy versions 2.0.2 and 2.3.5 reproduced the archived score table. A different C++ standard library may shuffle a fixed seed differently.

```sh
export GIT_NO_LAZY_FETCH=1 PYTHONDONTWRITEBYTECODE=1
python3 -IB recovery/refit.py /path/to/cyphersolver /path/to/new/work-directory
```

The runner reconstructs the general four-gram table, verifies its digest, compiles the fitter and runs both jobs with the historical label **6700ink**. It compares the sorted trial records, independently sums their printed projections’ scores, and checks that every projected control inverts to the same letter counts and preserves the single mask at wire position 773. The 1959 printing supplies none of the inputs. The score is an average per slot of a four-gram log likelihood ratio against independent letter frequencies. [Training inputs](recovery/source-hashes.txt) · [Model digest](recovery/model-hash.txt) · [Fitting source](recovery/fit.cpp) · [Runner](recovery/refit.py)

| Search | Settings | Result per slot |
| --- | --- | --- |
| Width screen | Widths 11–34, one observed stream and one shuffled refit at each width, 44,000 proposals and 13 restarts | Width 26 gives **1.33443531**. Its same-width shuffle gives **−0.270370**. The strongest shuffle is **−0.18400088** at width 34. |
| Selected width | Width 26, one observed stream and 39 shuffled refits, same proposals and restarts | Width 26 gives the same result. Trial 4 gives the strongest shuffle at **−0.23668786**. |

The runner reproduces all **48** width-screen and **40** selected-width rows, including alternative widths and their projections. The selected-width controls condition on the width chosen on this message. The printed circular is later documentary corroboration, with no formal held-out test in this package. [Screen job](recovery/screen.jobs) · [Screen rows](recovery/screen.tsv) · [Selected-width job](recovery/deep.jobs) · [Selected-width rows](recovery/deep.tsv) · [Original score check](recovery/recorded-control.tsv)
