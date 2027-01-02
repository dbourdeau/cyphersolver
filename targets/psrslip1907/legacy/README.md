# psrslip1907: scripts and outputs of the tests of 1-2 January 2027

Added 2 January 2027 after the maintainers asked (PR #6119) for the scripts or
their output of the tests that were not in the target folder.

| file | what it does | output |
|---|---|---|
| `sweep_keys.py` | the slip against the corrected pages p. 10 and p. 80 of Znanie XIII, the two Morozov p. 10 copies, the notebook key pages `../psrnotebook1907/key-*.tsv` and the officers' key page: every start, line/letter and letter/line, reversed line order, letters from the end, with and without group 1 | `sweep_output.txt` |
| `try_keyword_eliz.py`, `try_mod9.py`, `try_sum.py` | the keyword cipher of 11850 (`ЕЛИЗАВЕТА`): numerator or denominator as the keyword row, cyclic and linear alphabet, numerator mod 9, and the two halves as alphabet offsets (alphabets 33-37, sum/difference, cyclic and linear) | `keyword_output.txt` |
| `anneal.py` | simulated annealing on the free-keyword design: each numerator 2-35 is a row of an unknown keyword, the denominator a forward step; alphabets 28 and 35 letters, linear and cyclic | `anneal_output.txt` |
| `anneal_control.py` | a real 37-letter Russian sentence enciphered in the same design with a random keyword (seed 42), given to the same solver | `anneal_control_output.txt` |

What the outputs say:

- No row of the sweep is Russian text. The trigram score only ranks the rows; it
  does not tell text from noise, and no ranking on this score is a reading.
- The keyword tests of 11850 give no words.
- The annealing reaches scores near those of Russian prose, but it does not
  recover the control sentence either (it gives another string of the same
  score). The design is therefore not identifiable at 38 groups, and the
  annealing results are not a reading.

The scripts were written for the contributor's working folder
(`ref/` held copied key tables, paths began with `cyphersolver/`). For this
folder the paths are relative to the script (`../psrnotebook1907/key-*.tsv`,
`../psrofficers1907/key.tsv`, `../psrfinland1907/reading.md`), so they run
from any directory:

```
python sweep_keys.py > sweep_output.txt
python anneal.py > anneal_output.txt
python anneal_control.py > anneal_control_output.txt
```

`try_keyword_eliz.py`, `try_mod9.py` and `try_sum.py` stand on their own and
print to the screen. The outputs here were made again on 2 January 2027 with
the repository copies of the key pages; the pictures they print can differ
from the first runs, which read the working copies, in the same way for all
of them (no text in either).
