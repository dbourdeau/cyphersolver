# PREREG-SP04c (26 December 2026), written before the last pages are copied or decoded

Question: do the values added in `../full/values_1804_full.tsv` hold on cipher pages that had no part in them?

Seen before writing: the three views whole, at 1,800 pixels; the clear copies of all four dispatches; every result of `../full/`.
No group of the new pages was looked up.

## New pages (inv. 245)
| dispatch | new cipher pages | clear text they should match |
|---|---|---|
| N° 8 | 0435 left and right (the end) | from letter 1,810 of 2,901, where 0434 right stops |
| N° 40 | 0240 left (the end) | from letter 1,698 of 2,374, where 0239 right stops |
| N° 54 | 0092 right (the beginning) | up to letter 407 of 2,583, where 0093 left starts |

0240 right is the first page of N° 39, in clear, and is not used. The bounds come from the alignment of `../full/`; 20 letters are added on the inner side, since a bound may be off by a word.

## Copies
As in `../full/PROTOCOL.md`: two agents, each alone; differences settled on the image before any decoding; the merged file hashed before the run. The clear copy is `../full/clear.txt`, unchanged.

## Tests, on these pages only, with the aligner of `hae.py`; 200 permutations each, seed 1804
1. Pages in the right place: share of the sure values of v5 on an exact match. Holds, page set by page set, at 0.80 or more and above all 200.
2. **Main test.** The values that are sure in `values_1804_full.tsv` and not in v5, with the sure and null values of v5: share of their
   occurrences in place, all pieces together. Passed at 0.60 or more and above the 99th percentile. One run.
3. The 57 candidates of `../values_1804.tsv`, same count, same bar. The codes met here for the first time are listed.
Also given, without a bar: values of three letters or more, and the fate of each code.

## After the tests
`hae.extend` on the four whole dispatches from v5, written to a new file. `../../key.tsv` stays as it is. Files of `../full/` are not changed, except a note that sends here.
