# Rebuild the original fitting and shuffled controls

The parent replay checks the fixed order and archived rows using Python alone. The complete rebuild compiles the archived search source and verifies every newly generated row against the corresponding saved trial. Run this from the target directory with a read-only copy of the project repository and a fresh work directory outside that repository.

```sh
export GIT_NO_LAZY_FETCH=1
python3 -IB replay.py
python3 -IB search/rebuild.py /path/to/cyphersolver /path/to/new-work
```

Use a Python interpreter that can import NumPy under `-I`, such as an environment with NumPy installed in its own site-packages. The verified combinations used NumPy 2.0.2 and 2.3.5 on little-endian Apple Silicon. The fitting runs use Apple Clang 21 with libc++. The C++17 search uses the standard library’s seeded shuffle, whose exact sequence may differ under another standard library. The script verifies the score table before compiling and compares the complete results, so an incompatible environment fails visibly.

The score recipe is the unchanged [RAION 946 model source](model.py), from the Stomoniakov-based Soviet radio corpus and related telegram readings. The [19 model input hashes](sources-hashes.txt) identify the inputs within the DB repo. The fitted-order code is the exact [archived VIOLETT search source](fit.cpp). The wrapper keeps the model’s as-built binary for inspection. It writes the all-masked log ratio as exact zero before checking the [archived model hash](model-hashes.txt). Both probability tables sum to one, so the ratio for four masks is one. The archived table gives zero and some NumPy runs produce a value around 2.22 × 10⁻¹⁶ in that cell.

The two search streams are built in written row order from `first_fit` and `rechecked_fit` in the [source ledger](../evidence/source-groups.tsv). The [input hashes](stream-hashes.txt) identify `6820combined.txt` and `6820final.txt`. The archived job files specify the width ranges, shuffle counts, steps and restarts. The width screen `more` fits the original and one shuffle per width from 10 to 34. `fixed` fits the original and 19 shuffles at width 24. `long` fits the rechecked original and nine shuffles at width 24. The wrapper compares all 80 raw rows by stream, width and trial identity, since threads can write in different orders. It checks the printed scores, complete permutations and full projections. [Width screen](../evidence/more.jobs) · [Original fixed-width run](../evidence/fixed.jobs) · [Rechecked fixed-width run](../evidence/long.jobs)

These are reproducibility checks for retrospective fits on one probable joined witness. They do not provide a separate plaintext witness or validate use of the order on other traffic.
