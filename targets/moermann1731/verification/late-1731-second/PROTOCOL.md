# Protocol 2, Wien 196/2 and 197 (late 1731), the views not looked at before; written 28 Dec 2026 before any number was copied

**Known before this was written.** All other views were first looked at on small images (1,167 pixels wide, sheets of nine). On them the agent saw which pages have numbers, and could read some: the line 462 371 or 372 945 1794 at the head of copied papers, and scattered numbers on images 66 of Wien 196/2 and 106 and 168 of Wien 197. No key was applied to a copy, except that these four docket numbers were looked up. The agent knows the notes, the readings and many values of both keys. Not blind.

**No page with words of the time above numbers of these two codes was seen in the two volumes.** New values can therefore not be learnt from glosses here. Instead the values proposed from the context on the pages of PR #4622 (`keys/proposed-frozen.tsv`) are held fixed and tested on the new pages, which are the pages kept apart.

Keys: `keys/large-frozen.tsv`, `keys/small-frozen.tsv` (the tables now on main), `keys/proposed-frozen.tsv`.

Order: numbers copied from full-size images; the copy of a lot hashed; each program run once per lot.

Lots (pages may drop out if the large image shows no cipher):
- F1: Wien 196/2, images 66 and 67 (French, large code), continuing image 65.
- F2: Wien 197, image 168, notes in the margin (French, large code).
- F3: the short French pieces together: Wien 196/2 image 26 left, 30, 41; Wien 197 image 106 margin and the dockets.
- G1: Wien 196/2, images 4, 17, 56, 57 (German, small code).
- X: Wien 197, image 165 right, a letter in French with a few numbers, sender not yet known: both keys applied, result reported, no pass mark.

Tests:
1. Large code: `tools/test_large.py`, 2,000 keys shuffled inside each grade. Pass: at least 40 numbers with a value, rank 1 of 2,001 and z >= 3, all grades. The rank with grades A and B alone is reported.
2. Small code: `tools/test_small.py`. Pass: at least 40 pairs and the key above all 400 shuffled keys.
3. Proposed values, once, on F1 + F2 + F3 together: `tools/test_added.py`. Pass: at least 10 places and rank 20 or better of 2,001. A pass supports the set, not each value.

Blind copy: a second agent copies at least two of these pages from the images without key, reading or first copy.
Words: sure, probable, supplied, open as in the first protocol. A word that needs a proposed value counts as probable, never as sure. Best status: decoded, not read. Corrections made after the key is applied are listed; the tests stand on the copies as hashed.
