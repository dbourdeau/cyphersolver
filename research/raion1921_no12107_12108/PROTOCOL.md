# Catalogue 12107 and 12108 (RAION, 1 and 6 July 1921): protocol, written before any search

Date: 27 December 2026. Inputs, unchanged: `research/hunt_2026-12-22/wbh_a/transcripts/r24.passA.txt`,
`r24.passB.txt` (12107), `r26.passA.txt`, `r26.passB.txt` (12108), from main at 479f60b66f.
Model, unchanged: `targets/swet1921/dvp.u32.gz` (Russian 4-grams, external to both messages), with the
Latin-to-Cyrillic mapping of `targets/raion1921no410/control.py`.

## Hypothesis
One irregular columnar transposition of Russian in Latin letters, as in 12104, 12110 and 12111.

## Search
1. Simulated annealing over the column order for every width 5 to 30, on pass A and on pass B of each message,
   score = mean log 4-gram.
2. If step 1 gives nothing, the same with the two places where a group does not have five letters corrected
   (a letter dropped from a six-letter group, an unknown letter added to a four-letter group), and with one
   letter lost or added at any place. This is declared as a second look and gets its own controls.
3. Positive control: the same program on 12111 and 12104 (known orders) must find them.

## Controls
The same search, same effort, all widths, on 20 shufflings of each ciphertext. The best score over all widths
is compared with the best over all widths of each shuffling.

## Decision
- An order is kept only if (a) its score is above all 20 controls, and (b) the unedited output holds at least
  five Russian words of five letters or more that stand letter for letter and form connected phrases.
- If (a) or (b) fails: no reading, reported as a negative result with the widths covered.
- Count: only sure words, that is words that stand whole in the output of the key, divided by all words of
  the message. Words restored from the sense are shown in brackets and do not count.
- "Read" needs 95 percent of the words, or the rule of the repository for short texts; otherwise "read in part".
- `reading_review` and any grade are left to the reviewers.
