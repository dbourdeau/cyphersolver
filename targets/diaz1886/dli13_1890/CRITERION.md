# DLI.13.2480, 2488, 2491, 2494 (August 1890): criterion

Written 27/12/2026, before any group of these four telegrams was looked up in a key. Not blind: the reader had
seen the clear texts on the scans before typing the groups, and had seen the first 30 rows of `../KEY_FROZEN.tsv`
(syllables 150-195).

Inputs: `groups.tsv`, `clear_*.txt` (the clerk's clear text as read, uncertain words kept as read; 2480 is a pale
pencil gloss and its "dos" is a guess).

Test A, the 1886 table (`../KEY_FROZEN.tsv`, unchanged) on 2488 and 2494, each alone.
- Unit: a numeric code group the table holds. Verb indices (`cs`) and plural marks are not units.
- A group followed by a verb index is matched by its stem (value without final -ar, -er, -ir).
- Score: the largest number of units whose values occur in the clear text as non-overlapping substrings in the
  cipher order (letters only, accents dropped, n~ for ñ). Computed by `measure.py`.
- Controls: 200 keys with the values permuted among codes of the same kind (seed 1890).
- Holds for a telegram if at least 20 known units, score/known >= 0.90, and score above all 200 controls.

2480: same measure, reported only (the gloss is too pale to judge the table by it).

Test B, the table of DLI.13.2492.1 (branch `dudout/ceron-clave1890`, `key.tsv`) on the two-figure groups of 2491.
Holds if at least 20 known units, score/known >= 0.95, and score above all 200 controls.

The 61 entries of `../agp1p7_extension_1889_1909/new_keys.tsv` are not used in the score.
