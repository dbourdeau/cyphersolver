# Birago number code (13 November 1571, 8 January 1572): scripts

Python 3 with numpy and numba.

1. `python get_guicciardini.py`: Italian sample (Guicciardini, *Storia d'Italia*, vol. I, from Italian Wikisource).
2. Copy `targets/birago1571/lasry/report/readable.md` (George Lasry's April 1571 text) here as `april_readable.md`.
3. `python italian_model.py`: builds the 4-letter Italian model.
4. `python run_search.py 60000 4 1 --controls` and `python run_search.py 80000 36 100`: the two key searches
   (1 of 4 and 1 of 36 starts found the core key), on the transcriptions made before the key was known.
5. `python decode.py`: decodes both letters and tests the key against 300 scrambled keys.

| File | What it is |
|---|---|
| `scheme_search.py` | the search: any code of one or two figures per letter, simulated annealing |
| `run_search.py` | runs the search on the two letters and on synthetic controls |
| `decode.py` | the key, the split into letters, the scrambled-key test |
| `italian_model.py`, `get_guicciardini.py` | the language model and its sample |
| `*_first_draft.txt` | transcriptions before the key was known, used for the search |
| `november_cipher.txt`, `january_cipher.txt` | transcriptions as published in issue #3692 |

Changed from the scripts as first run: folder paths and file names, and three small runner files joined into
`run_search.py`. The search and the test are unchanged.
