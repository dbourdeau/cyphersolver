# Vallière to Praslin, 30 December 1767: recount of 30 December 2026

**1,439 of 1,627 cipher words (88.4%), 188 holes**; on 21 December, 1,302 of 1,629 (79.9%). Joshua Farrow (issue #5523) showed that many
words had been held back only because `key.tsv` stores shortened values: a mark under a group takes letters off the end (`,` one,
`''` two, `/n` n). With the full value and the mark, the groups often give the word letter for letter. This folder applies that with a script of
our own and a strict rule. The word list and the counts of 21 December (`../texts/words.tsv`) are not changed.

## The rule

- A word counts only if its groups give it letter for letter (u = v, i = j, no accents). One letter too many or too few is a hole.
- Every value must be settled: given by a decipherment of the time, sure in `targets/sartine1775`, sure in `../key.tsv`, or fixed by at least two
  different words, or by at least three places, in two letters (`values.tsv`, column grade).
- A comma may also be punctuation. A group with a comma is tried with and without the cut, so a comma alone proves nothing.
- A word counted on 21 December stays counted only if it passes the letter test: 53 do not, and are holes now.

| | words |
|---|---|
| counted on 21 December and now | 1,249 |
| new | 190 |
| holes: read, but the letters differ | 118 |
| holes: a value that is only probable | 48 |
| holes: a group without a value | 16 |
| holes: a digit in doubt | 5 |
| holes: *mandat* (486 = *mande* is known from this word only) | 1 |

About 100 of the counted words use a value known only from this letter. Without them the share is still above 80%.

## Values that changed or are new here

**542 = nos**, not *chaque*: *nos intérêts*, *nos bâtiments*, *nos congés* here, *dans nos ports* (May 1758), *nos capitaines* (June 1775). *Chaque* had been
counted as sure three times. Mr Farrow's table still has *chaque*. New with support in two letters: 422 *long*, 392 *amie*, 442 *jo*, 568 *at*, 565 *sçavoir*,
572 *fo*, 350 *ja*, 317 *vo*, 359 *irs*, 44 *cri*, 377 *navigation*, 88 *méditerranée*, 177 *ceux*. Corrected words: *n'ay* (f. 119v.02),
*j'ose* (f. 119v.09), *amical* (f. 119v.17), *laissera* (f. 121v.05), *en effet* (f. 121v.10), *laissé* (f. 125v.08), *n'ayant* (f. 127r.13), *l'article* (f. 128v.14),
*Maroc* (f. 134v.16), *ayent* (f. 134v.15).

Proposed in the issue and **not counted**: 452 *cependant* (*toutefois* or *néanmoins* fit as well), 120 *protege*, 677 *etabl* and 501 *raison* (one word
only), 241 *touch-* and 632 *vouloir* (this letter only), 97 *difficulté*.

## A check of the key from outside

The values that come from decipherments of the time (1756, 1762, 1765, 1774, 14 August 1775) cover 2,442 of the 2,837 groups. Scored by letter groups that cross from one
code group into the next, on a model made from the French word list in `lang/lexicons`, they beat 500 of 500 keys with the same values shuffled (z 7.8).
Mr Farrow reports the same coverage and 1,000 of 1,000 with his own score. The value table was known before the test, so it is a control, not a registered test.

## Files

- `recount.py`: rebuilds `words_recount.tsv` and `reading_fr.md` and prints the counts (`--write` writes them)
- `values.tsv`: every value used, with its grade; `words_recount.tsv`: every word, its groups, the decode, and why it is not counted
- `reading_fr.md`, `reading_en.md`: French text with its holes marked, and an English translation

The letter's images are private and were not opened for this recount. An AI agent made it and read the text; no person has checked it.
Credits: Joshua Farrow, warrofua (issue #5523, CC BY 4.0), with Claude: the use of the cuts and most new values. Transcription, first key and first reading: Brice Dudout.
Key: Andrew Beling and Craig Vander Galien (`targets/sartine1775`).
