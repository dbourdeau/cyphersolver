# Protocol: values from the clear copy of No 5, checked on No 38

Written on 26 Dec 2026 before any count or check on No 38 with these values.

## What is known already, so this is not a blind test

- The table of 201 groups in `alignment_N05.tsv` (minimumnz, issue #4111) and the published reading of No 38 were read before this was written.
- 25 of the values were already proposed in the key of 25 Dec (grade D or T). Some of them were proposed from No 38 itself.
- The check says whether the values of one letter also make words in another letter. It does not say that No 38 is read.

## Values

`values.tsv` lists every entry set or changed. Grade C = fixed by the clear copy of No 5. An entry that rests on a new cut of a sibling, or whose place in the
alphabetical blocks speaks against it, stays D. Nothing in `verification/` changes, and letter No 9 is not measured again.

## The rule for counting words does not change

- A word is **sure** if every number in it has a value from a decipherment of the time on **another** letter, and the word fits.
- So a grade C value can make a word of No 38 sure. It cannot make a word of No 5 sure. Words of No 5 that need the copy are counted apart, as **copy**.
- A word of No 38 changes state only if it holds a grade C number, all its numbers are then A, B, N09 or C, and it fits. Words already doubtful with A and B values alone do not change.
- Padding that the copy shows at both ends of No 5 is no longer counted as words.

## Check on No 38 (`check_N38.py`, one run)

- Words of `words_N38_before.tsv` with at least one grade C number and all other numbers A, B or N09.
- A word fits if its letters, with an elided article or pronoun taken off and an ending added where the long dash stands, are a word of the sibling clear texts
  or of the treaty. The clear copy of No 5 is not in that list.
- Control: the grade C values are dealt out at random among the grade C numbers, 2,000 times, seed 20261226.
- Met if at least 0.80 of the words fit and the share is at least 0.30 above the best shuffle. A failure is said first.
- The cut of the words comes from the earlier reading, which helps the true values. This is a known weakness.
