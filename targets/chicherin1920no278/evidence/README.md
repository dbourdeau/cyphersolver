# Dispatch 278 replay and control record

The exact received tape appears in [the image transcript](image/tape.txt) and [the group table](../transcription.tsv). The first noted interruption is / war przeskadza /. Compare the [first tape input](first/raw.txt) and [corrected input](refit/corrected.txt) for the two readings of group 21. The 115-cell allocation and all five group edits are in [the key file](../key.json). Row and column coordinates start at one. The key uses zero-based indices into blocks of 40 received cells and into each anomalous group. The image and printed volume are cited in [the source digest table](source-digests.tsv).

## Standalone text replay

Run from the target directory with Python 3. These checks reproduce the fitted grid, the bracketed word table, the exact count, and the grammar and structural tests. Python's standard library suffices. The first solver and refit are scored differently. The scores in the first command come from the deposited exploratory logs.

```sh
python3 -IB replay.py
python3 -IB replay.py --edition | cmp - reading.tsv
python3 -IB evidence/reading/check_columns.py | cmp - evidence/reading/COLUMN_TEST.txt
python3 -IB evidence/reading/check_boundary.py | cmp - evidence/reading/BOUNDARY_CHECK.txt
python3 -IB evidence/reading/replay_warsaw.py | cmp - evidence/reading/REPLAY.txt
```

The edition uses the full-grid alignment of the independent reader, with four strict words downgraded where word boundaries or competing interpretations were uncertain. The unmarked edition words are literal grid matches. Brackets around letters mark substitutions or supplied cells. `[…]` retains an unaligned stretch. The remaining twelve `STOP` and `X` proposals serve as formatting in the word count. The exact model predictions and excluded ink stay in the cell ledger. The independent reader’s original proposal and the other reader’s [row analysis](reading/reading.tsv) remain available for comparison. [Exclusions for counting](../count-adjudication.tsv) · [Published word-count precedent](https://cyphersolver.com/rossia1920.html)

## Optional statistical search and print tests

The archived width sweep is under [placement](placement/6216-trial.log). Its workspace prefix has been shortened here. [First coordinated search](first/PLAN.md) and [later refit](refit/PLAN.md) preserve their own parameters, input tapes and all 19 controls each. The early broad search and the first coordinated search missed their stated reading criteria. The later refit used the inherited 840-cell layout and starting width, jointly fitted the block order and group edits, and scored across unknown cells. Its shuffles preserve letter frequencies and received group lengths. The subsequent anchor tests use words proposed from this fitted text. The test and freeze records are local research files.

The optional solver reruns need a C++17 compiler, NumPy, and held files from the cited DB project. The early solver uses a model generated with `first/build_model.py STOMONIAKOV_TARGET_DIRECTORY OUTPUT_BIN`, where the Stomoniakov target is `targets/stomoniakov1921` in the pinned DB tree. Save the output as `../solve_caw_alphabetic_2026-12-12/llr.bin` relative to the scratch directory in which you run the first solver. Compile `fit.cpp` and pass it `raw.txt` on standard input. Use argument 0 for the original or 1–19 for its archived controls. Compile and run `shift.cpp` the same way with argument 0 for the exploratory column phase check. The supplied `shift.py` regenerates `warsaw/shift.cpp` from a scratch parent containing `warsaw/fit.cpp`. [First fitter](first/fit.cpp) · [Shift evidence](first/shift.log) · [Stomoniakov corpus and method](https://cyphersolver.com/stomoniakov1921.html)

For the refit, place `train.py`, `marginal.cpp` and `corrected.txt` in a scratch `warsaw/` directory. Put the pinned DB tree at `check/` alongside `warsaw/`, or use a symlink to that read-only tree. Training reads the Stomoniakov corpus and eligible text-only fixtures from the DB target folders. The training list actually consumed is [train.log](refit/train.log). The later fit was replayed from the project’s preserved manuscript comparison tree at `dbedf27e02e`, which matched the held training output. Use arguments 1–19 for its refitted shuffles. The C++ shuffle may differ between standard-library implementations. [Marginal scoring fitter](refit/marginal.cpp)

```sh
python3 -IB warsaw/train.py
clang++ -std=c++17 -O3 warsaw/marginal.cpp -o warsaw/marginal
warsaw/marginal 0 < warsaw/corrected.txt
```

For the DVP comparison, install `pypdf` and run the commands from the target folder after placing the referenced volume outside it. The script hashes the held PDF and repeats the fixed stem checks on both fitted orders. The print served as a comparison after fitting. [1958 volume, pp. 370–371](https://dvp.sssr.su/II.pdf#page=370) · [Print witness note](first/PUBLISHED_WITNESS.md)

```sh
python3 -IB evidence/compare_print.py first /path/to/dvp-ussr-v2.pdf | cmp - evidence/first/DVP_COMPARISON.txt
python3 -IB evidence/compare_print.py refit /path/to/dvp-ussr-v2.pdf | cmp - evidence/refit/DVP_COMPARISON.txt
```
