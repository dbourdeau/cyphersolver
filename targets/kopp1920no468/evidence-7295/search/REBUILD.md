# Rebuild the search

```sh
export GIT_NO_LAZY_FETCH=1
python3 -IB replay.py
(cd search && shasum -a 256 -c INPUTS.sha256)
python3 -IB search/rebuild.py /path/to/pinned/cyphersolver /path/to/fresh/output
```

The rebuild uses the [19 hashed corpus inputs](sources-hashes.txt) in the specified read-only repository, NumPy available under Python isolated mode, and a C++17 compiler. The verified repository inputs came from pinned snapshots 1d0ed0dfa31a and 38aa14a56e51. Verification used Python 3.12, NumPy 2.3.5 and Apple Clang 21 with libc++. Seeded shuffles depend on the standard library. The script reconstructs the six historical search streams from the two frozen stocks and checks each hash. It builds the four-gram table using the unchanged Soviet radio recipe and normalizes the all-masked entry to zero before checking the archived table hash. Both model probabilities for four unknowns sum to one, giving an exact log ratio of zero.

The three job files reproduce **180 unaligned trials**, **108 trials after conditional group alignment**, and **40 retrospective trials at width 27**. A trial identity is input, width and shuffle index. Every archived score, permutation and projected letter string must match. The --workers option changes the number of threads. The packet contains the model recipe and C++ fitting source. The corpus comes from the pinned repository. [Unaligned jobs](../evidence/joint.jobs) · [Aligned jobs](../evidence/align.jobs) · [Fixed-width jobs](../evidence/river.jobs)
