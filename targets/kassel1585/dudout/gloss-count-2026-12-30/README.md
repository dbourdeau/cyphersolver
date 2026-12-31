# kassel1585: the count, and what the reading above *colofonie* would add (30 December 2026)

**The count stays at 57 of 61 cipher words (93.4%), under the 95% bar.** One more word would count if a look at the scan of f. 83v confirms the reading written above it.

Tarruck Wheeler's transcription (issue #4646) records a reading of the time above 54 of the 61 cipher words. Under the rule of issue #4889, a word given by a clear text of the time counts when it stands above the cipher. This is what the rule does to the four open words:

| Place | Key gives | Reading above, as transcribed | Would count | Why |
|---|---|---|---|---|
| f. 83v | c n l n f n n i e | colofonie | yes, if the scan confirms it | a known word, nine letters over nine signs; six agree, and each of the other three has the sign for n where the word has o |
| f. 75r | f l u m i n | fludmin | no | seven letters over six signs; the word is not explained |
| f. 87r | n ? e x e n | ne xen | no | five letters over six signs, one of them not in the key; not explained |
| f. 88v | m a g n g s i a | nothing | no | no reading above it |

| Count | Words | Share |
|---|---|---|
| Key alone | 57 of 61 | 93.4% |
| With *colofonie* above it (a blind reading of the scan gives *colofanie*, sixth letter a or o) | 58 of 61 | 95.1% |

**What to check on f. 83v.** That *colofonie* stands above this word and not above a neighbour, and that it is spelled so. We later had a low-definition capture of the page, read blind twice (below): it places a note above the word, and reads it *colofanie* (sixth letter a, with o as second choice), so neither the place nor the spelling is settled. The bar needs 58 words: there is no margin, and all of it hangs on this one reading. The floor for short texts does not apply, as it is for fewer than 40 cipher words.

**Limits.** The counting rule was written down and hashed before the script ran, but the published count and the open words were already known. If every reading above a word counted, *fludmin* and *ne xen* would count too (60 of 61); they are left out because nobody has explained them. The work is by one AI agent; no person has checked it. No existing file is changed.

`python count_glosses.py` prints the counts from `transcription.txt` and `key.tsv`.

## Blind readings of the scan (30 Dec 2026, added)

Two series, each read once by a new model reader that saw only cropped images, criterion hashed before. The images (a low-definition capture of f. 83v, about 100 x 20 px for the target) are private and not in the repository.
- **The cipher signs** of the target word (9 signs): series valid (witness cipher word 4/4, five plain words at one error at most); the target was read 9 of 9 as transcribed, the four signs for n mirrored as expected. Confirmed, with the reader's confidence "low".
- **The note above the word**: series valid (four witnesses read without error); the note was read *colofanie*: eight letters as in "colofonie" and the sixth read a, with o as second choice ("very smeared, stained or retouched"). By the rule fixed beforehand this is "confirmed to one letter", which does not establish the spelling. Three of the four witnesses were running text, not glosses.
These readings do not settle 57 or 58 of 61; there is still no margin (58 of 61 = 95.08%).
