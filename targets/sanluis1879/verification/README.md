# Tests of the key

- `table_test.py`, `table_test.txt`: the 36 values against tables of three alphabetical rows; what the 17 repeated numbers fix.
- `table_search.py`, `table_search.txt`: a search for such a table on the 88 numbers alone, and on shuffled numbers.
- `sibling_test.py`, `sibling_test.txt`: this key on 13 other Mexican folders of 1871-1886.
- `transcription_second.txt`: the second transcription, with every shape the image allows. SHA-256 before comparison: f61a6eefe097cf7e4d07a47d9bb79e60bc21d3dfc4498aa67fb6a542576d1e05.
- `first_pass/`: the first files as frozen, a record of work. They contain errors corrected in NOTES.md.

The scripts that score letters need `lang/lm.py`, which builds its Spanish model on first use. All tests were run after the key was known.
