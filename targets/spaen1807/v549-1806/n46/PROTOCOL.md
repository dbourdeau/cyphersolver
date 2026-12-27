# Protocol 2: N° 46 of 13 December 1806 (NA 2.01.08 inv. 247, views 545-549), with its period clear copy

Written and hashed before transcription and before any measure on these images.

## Material and what had been seen
5,000 px images of views 545 to 549. Cipher, in order: 545 right, 546 left, 546 right, 547 left, 549 right. Clear copy, on loose leaves: 547 right, 548 left, 548 right, 549 left.
Seen beforehand by the operating agent: overviews of the five views (opening sentences of the clear copy readable), one block of four cipher lines of 545, the earlier 900 px test of this folder (not passed), about twenty rows of the 1807 table and the values quoted in its notes.
The text was known at the time. This is a key reconstruction, not a reading of an unread text.

## Transcriptions
One reader (the operating agent), one pass each. `cipher.txt`: one line per manuscript line, number + mark (o ring, : two dots, + cross, v v-mark, # crossed double stroke, _ none; ? unsure, ignored by the scripts). Catchwords are not counted twice.
`clear.txt`: the clear copy, struck words left out; where a marginal note says the cipher has another word, the word of the cipher side of the note is noted in a comment and the main text is kept unless the note is explicit.
Normalisation of the clear: lower case, accents removed, letters only.
Both files are frozen by SHA-256 before the run.

## Test 1: the 1807 table (93 codes of march/key.tsv), unchanged
Every group whose number and mark are in the table predicts its value (tag removed). A prediction can match where the value occurs in the clear starting within 4% of its length of the proportional position of the group. Matches must be in order and not overlap; the score is the largest total number of letters of such a chain.
Control: 1,000 tables with the values permuted among the 93 codes (seed 1806).
Bar: at least 8 predictions, 5 matches, 4 different matched values, score strictly above all 1,000 controls.

## Test 2: a table of this letter, one part held out
Training: the groups of 545 right, 546 left, 546 right. Held out: 547 left and 549 right.
`align.py`, unchanged after hashing: monotone segmentation of the clear into one segment of 0 to 14 letters per group, soft EM (25 passes), band of 350 letters around the proportional position, end of the training text free. The values of the 1807 table seed the first pass (5 pseudo-counts) whether or not test 1 passes. Final segmentation by Viterbi.
A value is "sure" if the code occurs at least twice in training and one same non-empty segment covers at least two thirds of its occurrences (and at least two).
Held out: sure values predict; the clear searched is what follows the end of the training alignment; position by linear interpolation; same window, chain and score as test 1.
Control: 1,000 permutations of the sure values among the sure codes (seed 1806).
Bar: at least 30 predictions, at least half of them matched in the chain, score strictly above all 1,000 controls.
One run of each test.

## Afterwards (not tested)
The same aligner on all groups gives `table-all.tsv`. It is an extension of the trained table, not covered by test 2. Its sure values are compared with the 1807 table.
