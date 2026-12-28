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
| target | all | 148.14 | 6 of 6 | below the six listed |
| self | without BRZ | 127.32 | 1 or more | 36.35 |
| F43 | without F43 | 117.62 | 6 of 6 | below the six listed |
| F47 | without F47 | 145.78 | 6 of 6 | below the six listed |
| shuffled0-5 | all | -14.9, -12.3, -22.4, -9.0, -17.8, -17.3 | | |

These are the runs with the present book and 45 lines of known messages. With the first book (two September page labels swapped, 23 messages) the
same keys came out: target 135.23, self 104.78, F43 112.53 (next 60.40), F47 118.60 (next 71.52), shuffled -5.6 to -22.0.

The August 1920 key (`../../sovcode-aug1920`) was found with the same program; its runs are in that folder's NOTES.md.
