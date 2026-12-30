# Count with the interlinear decipherment, 30 December 2026

A word written over the cipher at the time counts as read (Daniel Bourdeau, issue #4889, 29 December 2026). A contemporary decipherment runs between the cipher lines of c. 50r. The signs, the key,
the reading and the copy of that decipherment (`gloss_c50r_firstread.txt`) are the work of lccompany (WAINUT). We only recounted, from the files; we did not open the image.

| | Words | Share |
|---|---|---|
| cipher words | 197 | |
| key alone (`python scripts/check_marks.py 50`) | 181 | 91.9 % |
| key or gloss | 189 | 95.9 % |
| bar (95 %) | 188 | |

- **Rule.** [RULE.txt](RULE.txt): the 16 open words and the criterion. SHA-256 `507ca1f3239ef06e4504061376fd7b4d172c06e5a52f5122afbea28940d82173`, kept locally before the word-by-word alignment.
  The count is not blind: the gloss and the folder's own table of differences had been read before the rule was written.
- **Decisions.** [holes.tsv](holes.tsv). Counted (8): *hauer, attenderui, piu, si, saria, haura, dirmi, rispetti*. Open (8): *fatta, possono, dare, se, le, la, in, dependente*.
- **Margin.** The count is one word over the bar. The two weakest are *si* (its right-hand neighbour is itself an open word) and *haura* (row 14 of the gloss copy is incomplete, though not at this
  place). Without one of them the text is just on the bar, 188; without both it is under it, 187.
- **The gloss has one reader.** Its copy is a first reading. A second, blind reading of the gloss at rows 01, 07, 10, 14, 16 and 18 would settle the eight words. It is still to be done.

**Control.** Twenty words read by the key, drawn at random where the gloss has text (method in RULE.txt): 18 have the same word in the gloss. The other two are *andati* (gloss *andar*) and *questa*
(gloss *quella*). The key was built from the gloss of rows 1-9, so this tests the alignment and the gloss copy, not the key.

**All words** ([words.tsv](words.tsv)). Of the 181 words given by the key, 149 stand in the gloss but for spelling, 16 differ and 16 are missing from the gloss copy. Where the two differ the signs stand,
as in the reading; no word was changed. So the gloss copy is not exact everywhere, mostly in rows 16-19. *dirmi* and *rispetti* are in those rows; there the settled signs fit the gloss word.

No person has checked this.
