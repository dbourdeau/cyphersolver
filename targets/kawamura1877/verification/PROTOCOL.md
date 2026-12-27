# Protocol, written before we looked at the held-out telegram

Date: 26 December 2026. LEARNING = JACAR C09082622500 (Kawamura at Kagoshima to Iwakura, frames 0301-0303, and to Sanjo, frames 0304-0306).
HELD-OUT = JACAR C09081891200 (Kawamura to Torio, 12 March 1877).

## Known when this was written
- LEARNING: all six frames were read by the model that wrote this. The two versions give the same message. Frame 0306 and the last column of 0305 carry small kana of the time beside some groups. The grid below was found from those kana and from the words the Iwakura version has in clear.
- HELD-OUT: not opened in this session. An older note of ours (28 October 2026) says it is in "another system: plain kana with groups such as ネ四, ネ六, シ六", and that the JACAR record gives a text in kanji. The present writer has not seen that text or the image. The old note set the piece aside as unrelated to the 1876 naval code book.

## Rule under test (scripts/grid.py)
Labels タ レ ソ ツ ネ ナ ラ ム ウ ノ, each with a figure 1-9, make 90 cells in one running order.
From レ5 the cells hold アイウエオ カキクケコ ... ワヰウヱヲ (50), then ダヂヅデド ガギグゲゴ ザジズゼゾ バビブベボ パピプペポ ン (26), ending at ノ8.
The 13 cells タ1-レ4 and the cell ノ9 are unknown. Labels イ to ヨ with a figure are whole words, not covered by the rule. Kana with no figure are plain text.

## Test
1. The held-out sheet is copied by another model that is given neither this rule nor any decoding. Its copy is hashed before the rule is applied. Label ネ may be written 子.
2. One run of scripts/grid_test.py. Score T = mean add-0.25 bigram log-likelihood + mean add-0.5 unigram log-likelihood of the decoded text, over runs of plain kana and grid groups; a word group, an unknown cell or a kanji ends a run. Only bigrams that touch at least one grid group count, and only the unigrams of the grid groups. Corpus: the 14 files used for armykana1877. An unknown cell reached by a control scores as the rarest sign.
3. Controls: the 89 other rotations of the 90-cell order; 5,000 random permutations of the 90 cell values (seed 18770312).
4. Accepted if the rule is the best of the 90 rotations and p <= 0.01 against the permutations. Fewer than 8 grid groups: inconclusive, whatever the score.
5. Secondary, by hand, after the run: if the record has a period clear text, the groups that agree with it are counted.
6. A failure is reported as a failure. Later ideas go in an addendum before they are tried.

## Reading of C09082622500
A word is sure only if it is written in plain kana in one version, or is given by the grid with no sign changed, and the sense and neighbours support it; or, for a word group, if the other version has the word in clear at the same place. Word groups with no clear counterpart are not read. A guess is never counted.
