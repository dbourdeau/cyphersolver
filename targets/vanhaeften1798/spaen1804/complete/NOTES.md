# N° 8, 40 and 54 of 1804 completed; the larger table tested on the last pages

Status: in progress. The four dispatches are now whole and stay **decoded, not read**: their text is the ministry's clear copy of the time. Made by Claude Opus 5.6 agents for Brice Dudout, 26 December 2026; no person has checked it.

**Result.** The 199 sure values that `../full/values_1804_full.tsv` adds to table v5 passed a test on four cipher pages that had no part in them: 44 of 51 occurrences are in place (0.863). The best of 200 permutations has 6.
Only 41 of the 199 codes occur on these pages; the other 158 are not tested here.

## The new pages

https://www.nationaalarchief.nl/onderzoeken/archief/2.01.08/invnr/245

| dispatch | page | groups | sure value in v5 | of these, in place | best of 200 permuted tables |
|---|---|---:|---:|---:|---:|
| N° 8, the end, signed | 0435 left and right | 314 | 217 | 194 (0.894) | 0.212 |
| N° 40, the end, signed | 0240 left | 210 | 142 | 133 (0.937) | 0.204 |
| N° 54, the beginning | 0092 right | 119 | 94 | 83 (0.883) | 0.255 |

0240 right is the first page of N° 39, in clear, and was not used.
The four dispatches have 2,395 groups in all: N° 8 has 811, N° 32 113, N° 40 685, N° 54 786. Each now runs from the first letter of its clear copy to the last. Table v5 gives a sure value to 1,587 groups (0.663), and 1,459 of these are in place (0.919).

## Tests

`PROTOCOL.md` and the tables were hashed on our machine before the copies (`FREEZE-1.txt`), the copies before the only run (`FREEZE-2.txt`); no third-party time stamp. Bar: 0.60, and above the 99th percentile of 200 permutations.

| values | codes met | occurrences in place | 99th percentile | best permutation | outcome |
|---|---:|---:|---:|---:|---|
| the 199 added sure values (main test) | 41 | 44 of 51 (0.863) | 0.118 | 0.118 | **passed** |
| the 57 first candidates | 9 | 8 of 10 (0.800) | 0.400 | 0.400 | **passed** |

- For added values of three letters or more it is 30 of 34, among them *alles*, *cabinet*, *deszelvs*, *doch* (three times), *gemeen*, *hier*, *ongeluk*, *rang*, *toestand*, *vrees*, *waar* (three times).
- **Not in place:** `234-` *eef* (twice), `308-` *g*, `454-` *re*, `485+` *hofte* (*te* here), `775` *uerwerpin*, and one of two places of `271` *n*.
- **The 57 candidates over both tests:** five more codes are met, `78°` *eld*, `251°` *de* and `873-` *indien* in place, `261"` *misba* (the clear has *mis*) and `326°` *zoud* (it has *zou*) not. In all 25 codes have been tested, 14 are misreadings to be dropped, and 18 have not been met.

## The table after the test

The same rule on the four whole dispatches changes 459 rows of v5: 256 become sure and 203 are probable (`values_1804_complete.tsv`). With them 2,030 of the 2,395 groups have a sure value (0.848), but that is a fit, not a test.
The rule does not always improve a cut: `278°` becomes *ealliantie* here, and *alliantie*, as tested, is the better value. For tested values use `../full/values_1804_full.tsv`. `../../key.tsv` is unchanged.

**Why "decoded, not read".** On the new pages, v5 with the added values gives a sure value to 504 of 643 groups (0.784). That is the fairest figure, since these pages had no part in the table. It counts groups, not words, and is under the 80 % of words asked for a partial reading.

## Copies

Two agents, each alone, without table, clear text or earlier copy: 643 groups, no difference. Three places are written over and both marked the same doubt (`doubts.txt`); `0092R.L05` fourth group may be 131 or 132. The operator compared seven more lines with the image: no difference. Both copyists are the same model, so a shared error is possible. The clear copy is `../full/clear.txt`, unchanged; it was copied once.
Images: the archive's public scans, not included. Their rights statement was not checked.

## Next step

Other ciphered dispatches of the volume with a clear copy, to test the values not met here.

## Files

`groups_new.txt`, `copy_a.txt`, `copy_b.txt`, `doubts.txt`, `decoded_new.txt` (literal output of v5 on the new pages), `alignment.tsv` (all 2,395 groups with their slice of the clear copy), `values_1804_complete.tsv`, `result_test.txt`, `result_extend.txt`.
`python3 test_new_pages.py test` or `extend` replays the runs (needs numpy; a few minutes on eight cores; `extend` will not overwrite its three output files).
