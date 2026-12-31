# Protocol, fixed before any copy, alignment or count (31 December 2026)

Pair: cipher letter EST,LEG,1415,43 (PARES 6688267) and its decipherment of the time EST,LEG,1415,38 (PARES 3644268, item "38-39").
Item 39, in the same PARES notice, is a second exemplar of the cipher; only its first page is in our images (its second page is missing).

Known before the protocol was written (declared): one of us looked at all the images and tried the first line, and saw that the
published table Cp.30 (Devos; Tomokiyo; targets/idiaquez1577; targets/genova1580) gives sense there. So the cipher is not new, and the person
who makes the alignment knows the published table. The alignment is therefore not blind to that table.

1. Copies. Two readers copy the 38 cipher lines of no. 43 (43r L01-L18, 43v L01-L20) by shape only (SIGNES.md), each without the other's
   copy, the clear text or any key. A third reader copies the first page of no. 39. An arbiter, also without clear text or key, settles every
   place where A and B differ, from the image. Two readers copy the decipherment, without the cipher. All copies are frozen by SHA-256.
2. Set aside: the last 12 of 38 lines, 43v L09-L20 (31.6 %). The table is built from 43r L01-43v L08 only.
3. Table: `pairs_train.tsv` gives each sign of the training lines and the letters of the decipherment that stand for it. build_table.py
   derives (a) a value for each whole sign (most frequent), (b) values for the parts: base, vowel mark, mark above (most frequent). A value
   that no training line shows is not entered, even if the published table has it.
4. Test, one run only: signs of the reserved lines are decoded by (a), else by (b); a sign with a part not in the table gives `?`.
   Reference: the decipherment from the word after the last training word to "a todo", abbreviations written out, frozen before the run.
   Both sides folded: lower case, no accents, v=u, j=y=i, ç=c, spaces and punctuation out.
   Agreement = 1 - Levenshtein distance / length of the longer text.
   Criterion: agreement >= 0.85 AND >= best control + 0.30.
   Controls: 200 tables with values shuffled inside each class (bases, vowel marks, marks above, word signs; whole signs are then
   recomposed from the shuffled parts), seed 15810801, same decoding and same count.
   Also given: strict (no folding of y/i/j, u/v), wide (`?` dropped, double letters made single), share of signs decoded, all failures.
5. After the test, descriptive only: the published tables (idiaquez1577/doria1577/key.tsv, genova1580/key.tsv, mendoza1581/key-additions.tsv)
   on all 38 lines against the whole decipherment; and the comparison of our table with them: same, new, contradictory. No gap is filled by rule.
6. If the criterion is missed, that is what is published. No second run.
