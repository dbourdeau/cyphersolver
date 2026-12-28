# Protocol, Wien 197 and 196/2 (late 1731), written 28 Dec 2026 before any number was copied

Question: do the two codes already published in this repository hold for these drafts, which carry no words above the numbers?

- Large French code: `keys/large-frozen.tsv`, the joined table of `moermann1733` (it contains the 691 lines of `moermann1735` unchanged). Nothing in it comes from 1731.
- Small German code: `keys/small-frozen.tsv`, table of `moermann1731` with the corrected values of PR #4504 (72 *ss*, 386 *Buol*, 558 *frau*). Part of it was used on Wien 196/1 (September 1731).

Order: image 63 of Wien 197 (with the rest of its letter) first. Its numbers are copied from the full-size image, the copy is hashed, then each program runs once. If neither key passes there, that part stops. The other pieces follow lot by lot: copied, hashed, then tested once per lot.

Not blind: one agent makes the only copy. It has read the notes of the older folders and knows some values (382 *de*, 1061 *que*, 1085 *re*, 953 *par*, 1794 *Hartmann*...). One copy, not two.

Tests:
1. Large code: `tools/test_large.py` (test 4 of `moermann1735`, unchanged): log-likelihood per letter, order 5, French corpus fe99b93e..., clear words kept, 2,000 keys with values shuffled inside each grade. Pass: at least 40 numbers with a value, rank 1 of 2,001 and z >= 3.
2. Small code: `tools/test_small.py` (test of `moermann1731`, unchanged): letter trigrams at the junctions, German corpus Gutenberg 55171, 200 shuffled keys and 200 shuffled within equal length. Pass: at least 40 pairs and the key above all 400. If the text proves to be French, the same test is run with the French corpus and said so.
3. Cross control: each key on the other code's passages is reported, not decisive.

Words: "sure" = every number has grade A or B (large) or "sure" (small) and the word is understood in its place; probable = a C, D or weak value, or a value from context; supplied; open. No value is invented; a new value is listed apart with its places. Best status: decoded, not read.
Corrections made after the key is known are listed one by one; test results stand on the copy as first hashed.
