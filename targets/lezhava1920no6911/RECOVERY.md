# Reproduce the key and the witness comparison

Run `python3 -IB replay.py` in the target folder. The [key](key.json) gives each plaintext column’s zero-based wire-block rank. At length 309, plaintext columns 0–22 have 12 positions and columns 23–25 have 11. Arrange the blocks in their assigned columns and read by rows. The inverse visits the same columns in wire order. The replay checks both directions, the group ledgers, typed alignment, 309- and 310-position outputs, frozen reading spans and commodity cell map. The displayed Russian and English quotations must agree with the frozen reader’s text. That comparison preserves the editorial reading without grading its conjectures.

The fit uses the 309 visible letters in [ciphertext.txt](ciphertext.txt). The typed witness contributes a genuine parallel suffix that covers wire cells 136–309 on the chosen grid. The [sparse projection](evidence/typescript-projection.txt) uses `.` for cells outside that witness and `?` for three typed uncertainties. Applying the same order to the manuscript prefix and typed suffix gives the 309-position [hybrid projection](evidence/hybrid-projection-309.txt). If the final dot is an unknown before `XIRQ`, the manuscript-only [310-position replay](evidence/manuscript-projection-310.txt) and the [310-position hybrid](evidence/hybrid-projection-310.txt) preserve it. The latter uses the other typed variants as well. The 309-position manuscript scores **0.715514**, the 309-position hybrid **0.567512**, the manuscript with the dot **0.340170**, and the hybrid with the dot **0.185796**. All scores use the same model. These are fixed-order sensitivity tests.

## Rerun the search

Use a DB tree containing the exact [source files](recovery/source-hashes.txt), NumPy and Apple Clang with libc++. The original search used Apple Clang and libc++. Other standard libraries may give different seeded shuffles. Run from the target directory, giving a new working folder outside the checkout.

```sh
export GIT_NO_LAZY_FETCH=1 PYTHONDONTWRITEBYTECODE=1
python3 -B recovery/refit.py /path/to/cyphersolver /path/to/new/work-folder
```

The script hashes all 19 reference inputs, rebuilds the four-gram table, verifies its [digest](recovery/model-hash.txt), compiles the exact [fitting source](recovery/fit.cpp), and runs both job files. The model makes the all-masked log likelihood ratio exactly zero because each distribution sums to one. This canonical value reproduces the archived digest across the observed numerical environments. Both searches use the same complete manuscript stream. Row order can differ because the trials run in parallel. Trial identities, column orders, scores and projections are compared after sorting.

- The [width screen](recovery/screen.tsv) covers widths **10–33**, one original and one shuffled refit per width. Width 26 gives the leading original score **0.715514**. The highest shuffled fit across widths is **0.263270** at width 32. The job fixes 42,000 steps and 11 restarts. [Screen job](recovery/screen.jobs)
- The [selected-width run](recovery/deep.tsv) includes the original and **39** equally budgeted known-letter shuffles at width 26. The original again gives **0.715514**, with best shuffled fit **0.281066**. The job fixes 62,000 steps and 21 restarts. [Selected-width job](recovery/deep.jobs)

The shuffle comparison conditions on width selection from this telegram. The second archival witness is a copy of the same body, and the key was applied to its suffix unchanged. The tests leave the intended terminal-dot layout and reuse of the permutation on other traffic open.
