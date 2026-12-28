# suriname1743, report of 1768: blind shape test of 8, $, q, g and 9 (fixed before any sign was cut or sorted)

**Why.** The word table of 1768 lists holes where one sign, read as a neighbour in shape, would give a word: 8 for $ (i for h), q for g (p for l), g for 9 (l for g), 9 for q (g for p).
Before this protocol was written, its author had seen lines 1-14 of 0143R and thought that the signs of L05 and L12 look like $, not 8. The author knows the key and the words, so he does not sort.

1. **Test signs.** Every hole of `1768_words.tsv` (status gap) whose note names a one-sign change inside {8, $, H, q, g, 9}: found by script from the notes (8 read as H; q read as g; g read as 9; 9 read as q), first sign concerned by the note's own wording.
   Nothing else is tested. H and $ have the same value (h) on the key sheet.
2. **Held-back signs.** 14 signs of each class 8, $, q, g, 9 (all, if fewer) drawn at random (seed 2712) from words of status read or read-merged, any page of 1768, not in a test word.
3. **Items.** A crop of the line around the word, and the word's codes with the asked sign written "?" and every other sign of the five classes written "*". No value, no Dutch, no key, no transcription of the asked sign, no hint of which items are tests. Items shuffled.
4. **References.** Two or three examples per class, taken from other read words, shown on one plate. They are not used as held-back signs.
5. **Two sorters** (Claude Opus, separate, blind to each other) give each item one of 8, $, q, g, 9, other, or undecided. They are told not to decipher.
6. **Decision.** A sign is decided only if both give the same class. The test passes for a pair of classes if, on held-back signs of these two classes, at least 95 % of the decided ones equal the transcription, at least 85 % in each class, with at least 10 decided in each class.
7. **Use.** A test word becomes read ("read-shape") only if its pair passed, the sign is decided for the class that the note asks, and the key then gives a word the folder's own rule accepts (the word named in the note; joined words only if every part is a word). If both sorters confirm the transcription, the word stays a hole and is reported.
8. **Losses.** If a held-back sign is decided against the transcription, that word is looked at again by a third blind sorter; if he also decides against it, the transcription is corrected and the word recounted, even if it becomes a hole.
9. The bar is 0.95 of all five documents: 4,378 of 4,608. Whatever the figure, it is published as it comes.
