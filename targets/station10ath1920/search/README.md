# Solver and controls

    python make_tests.py OUT                    # writes the texts, prints the true keys of the controls
    python prep.py ru_50k.txt all.tab           # tables; add a message id (F43, F47, BRZ) to leave it out
    g++ -O3 -std=c++20 -o ann ann.cpp
    ./ann all.tab OUT/target.txt 01,18,29,32,40,53,64,76,85,97 24 300000 4 1

Arguments of `ann`: tables, text, the ten middle pairs, restarts, steps per restart, threads, seed. It prints the six best keys as three
strings: book position of block label 0..9, of the pairs in the order given, of column label 0..9. About 30 seconds.

Frequency list: `content/2018/ru/ru_50k.txt` of https://github.com/hermitdave/FrequencyWords (not included).

Runs of 28 December 2026 (24 restarts, 300,000 steps):

| Text | Tables | Best | Restarts among the six best with that key | Next different key |
|---|---|---|---|---|
| target | all | 135.23 | 6 of 6 | below the six listed |
| self | without BRZ | 104.78 | 1 of 6 | 38.43 |
| F43 | without F43 | 112.53 | 3 of 6 | 60.40 |
| F47 | without F47 | 118.60 | 3 of 6 | 71.52 |
| shuffled0 | all | -14.40 | 1 of 6 | -20.63 |
| shuffled1 | all | -5.56 | 1 of 6 | -11.94 |
| shuffled2 | all | -18.21 | 1 of 6 | -18.76 |
| shuffled3 | all | -11.23 | 1 of 6 | -15.32 |
| shuffled4 | all | -7.53 | 1 of 6 | -13.34 |
| shuffled5 | all | -22.01 | 1 of 6 | -23.28 |

The book had one entry fewer (773) in these runs than it has now.
