# Computer search for the key of the Limoges signs

These are the programs behind the checks reported in issue #4987.
Licence: MIT. Credit: chikchikchak. The programs were written by Claude Code (Claude Opus 5.6) for chikchikchak.

The key itself was found by reasoning from the shape of the signs. The search is a control: it starts from random keys,
knows only the signs and a French word list, and asks whether it ends at the same key.

## Files

- `signs.py`: the 59 signs, each written as `upper part / lower part [/ closing part]`, and the proposed key. It prints the text and the
  counts of the parts. (The part names are the author's own; `../key.tsv` uses the project's names.)
- `control.py`: search from random keys. Simulated annealing over the 27 values, scored by cutting each run into
  French words by sound (Lexique 3.83, word frequency). With `shuffle` the same signs are put in random order first.
- `polish.py`: continues one run of `control.py` (seed 24) from its own final key, which is written into the file. After 42 seconds it
  adds *Tulle* and *Limoges* to the word list and lets *-sion*, *-tion* be said without the i.
- `weak.py`: tries every other value for each part of the key, and reads Charel with only the values fixed by the two other entries.
- `results/`: the output of each command below, run again on 29 Dec 2026.

## Running

Word list: Lexique 3.83, <https://www.lexique.org/databases/Lexique383/Lexique383.tsv> (25,850,780 bytes, sha256
`637ba37a767a66679c48371d673ece50cbf541b49a4e40e598963d4f3fbce52b`). It is not committed. Python 3, standard library only.

```
python signs.py                                  # results/signs.txt
python control.py Lexique383.tsv 0 5             # results/control_0_5.txt      (seed 0 also scores the proposed key and 3,000 random keys)
python control.py Lexique383.tsv 24 55           # results/control_24_55.txt
python control.py Lexique383.tsv 1 55 shuffle    # results/control_shuffled_seed1.txt
RS=4 python polish.py Lexique383.tsv 0 0.01      # results/polish_RS4.txt
RS=1 python polish.py Lexique383.tsv 0 0.01      # results/polish_RS1.txt
python weak.py Lexique383.tsv 0 1                # results/weak.txt
```

The searches stop on a clock, so a faster or slower computer will not end at exactly the same score.
In the output the sounds are written as in Lexique, with small changes: `@` an, `5` in, `§` on, `y` u, `E` è, `°` silent or weak e, `S` ch, `Z` j.

## Results

| Run | score | values equal to the proposed key |
|---|---|---|
| proposed key, plain word list | -321.2 | 27 / 27 |
| best of 3,000 random keys (median -700.0) | -561.2 | |
| blind search, seed 24 | -329.5 | 12 / 27 |
| blind search on shuffled signs, seed 1 | -339.3 | 2 / 27 |
| seed 24 continued, `RS=4`, extended list | **-294.7** (proposed key on that list: -302.4) | **25 / 27** |
| seed 24 continued, `RS=1`, extended list | -322.2 | 13 / 27 |

The two values that differ at the end of `RS=4` are those of *b* and *br*, which occur once each.

`weak.py`: no other value scores better for any part except *b*, *br* and *tr*. The two short entries (Charles, Charraing) fix 19 of the
43 signs of Charel.

## Limits

- The plain blind search does not find the key: the best run stops at 12 of 27, close in score to a run on shuffled signs. Score alone
  does not separate the true key from a wrong one on so short a text.
- The names of the two dioceses were added to the list after the reading was known. The 25 of 27 is therefore a check that
  the reading is a natural end point, not an independent proof.
- Most continued runs get stuck, as `RS=1` does.
- `polish.py` counts agreements with the proposed key only for printing; the key is not used to steer the search.
