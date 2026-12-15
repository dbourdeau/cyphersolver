# Reproducing the ciphertext-only search

The fixed transposition replay is self-contained and uses the standard Python library. The optional recovery experiment rebuilds the historical training table from previously published inputs already in Cyphersolver. It requires Python, NumPy and, with `--fit`, a C++17 compiler. The exact seeded refit was checked with Apple clang/libc++ on macOS, Python 3.12 and NumPy 2.3.5. C++ standard libraries can implement seeded shuffling differently. The byte-level table hash also assumes the original native float byte order.

From the repository root, give a separate writable output directory.

```sh
python -IB targets/kopp1920no551/frozen/recovery/reproduce.py . /path/to/qa-output --fit
```

This verifies the 19 training source hashes, rebuilds the model, and compares its hash. It scores all 372 five-mask insertion cuts using the order saved in the original cut-300 screen. With `--fit` it compiles the solver and repeats trial zero and 19 shuffled refits of the width-22 cut-305 stream. The check requires the exact published permutation and plaintext, an exact inverse, and the recorded scores within printed precision. The model, executable and output are written to the output directory. The historical archive image is unnecessary for replay.

The screen logs preserve nine layouts and widths 10–35, with one shuffle each. The screen jobs used 28,000 iterations and four restarts. The extended fit used 65,000 iterations and 16 restarts, with the 19 shuffles randomized only among named ink letters. Mask positions stay fixed. Raw scores sum the four-gram log likelihood ratios, including left padding with three masks. The solver prints the raw sum divided by cipher grid length.

[Training recipe](frozen/recovery/model.py) · [Training sources and byte hashes](frozen/recovery/sources.sha256) · [C++ recovery](frozen/recovery/fit.cpp) · [Executed recovery job](frozen/recovery/jobs.txt) · [Independent fixed replay](replay.py)

## Earlier fixed-order comparisons

The earlier, separate transfer test used the Stomoniakov Wikipedia model without the example-text mixture. To rebuild that model and verify the twelve negative comparisons against the published orders, run:

```sh
python -IB targets/kopp1920no551/frozen/recovery/prior_transfer.py . /path/to/qa-output
```

The script verifies the model hash and reproduces the saved observed scores, maximum control scores and empirical probabilities. Its seed draws continue from one earlier positive control and two other 18-column comparisons. These draws depend only on the number of shuffles and columns. [Prior model recipe](frozen/recovery/prior_model.py) · [Twelve archived comparisons](frozen/prior-key-transfers.tsv)
