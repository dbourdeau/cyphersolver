# Test of the frozen key on telegrams not yet opened

Written 23 December 2026, 12:40 CET, before any image of the test pages was opened. No score is known yet.

**Question.** Among the entries of the frozen key that occur in telegrams nobody had used to make it, how many have there the meaning that the glosses or clear texts of 1904 give?

**Frozen.** `key_frozen.tsv` (351 entries, the `key.tsv` of commit 5e0b1e229f2) and `score.py`. SHA-256 in `RULE.sha256`.

**Test pages.** JACAR C09020075500, C09020075600, C09020075700, C09020075800, C09020075900, C09020076000, and C09020076100 pages 42 to the end. All telegrams in code words on these pages, with their glosses or clear texts if they are in the same files. A page that cannot be read or reached is listed, not replaced.

**Burnt pages, never counted.** C09020076100 pages 1-41, C09020076200, C09020076300, C09020245700: the key was made there, or they were on screen when it was made. Of C09020075600 page 31, two pairs were quoted in a survey note before this rule (`argentine` = Argentina, `gevecht` = warship); neither is in the key. The survey (another agent) noted page numbers only for the rest.

**Order of work.** (1) Copy the code words, the glosses and the running clear texts from the image. (2) Write them to `words.tsv` and `clears.txt` and hash both. (3) Run `score.py` once. (4) Only then look at misses and extend the key. After (2) nothing in these two files changes; an error found later is told, not corrected in the score.

**Who copies.** The same agent that wrote this rule and has read the key. The copy is therefore not blind. A second copy by another agent and a third reader's ruling come later and do not change this score.

**Denominator (main figure).** Different key entries of class G or A that occur, spelled exactly as in the key after lower case and after corrections made on the form itself, in a telegram of the first book that has a gloss or a clear text. A telegram belongs to the first book if at least 2 of its code words, and at least 20 % of them, are in the key; this looks at the words only, never at the meanings. Entries of class G? and A? are given apart. Words that differ by a letter from a key word are not counted; they are listed after the score.

**Same meaning.** Decided by the program after one normalisation (old and new forms of characters, hiragana to katakana, voicing marks and punctuation dropped).
- With a gloss: gloss and key meaning are equal, or one contains the other, the shorter having at least 2 signs and two thirds of the length of the longer. Exact equality is also given.
- Without a gloss: the key meaning stands in the clear text, in the order of the telegram, without overlap, within a quarter of the text's length of its expected place.
- An entry that occurs several times counts as right if more than half of its occurrences are right.

**Controls.** 200 keys with the meanings shuffled among the entries; and 200 keys in which each entry takes the meaning of a neighbour 1 to 3 lines away (harder, since the book is in order).

**What the program can reach.** On the 21 telegrams already seen, with the glosses hidden, it finds 280 of 316 entries (88.6 %), because the clear texts are worded freely in places. Best shuffled key 27, best shifted key 30.

**Threshold.**
- Confirmed: at least 30 entries in the denominator, at least 75 % right, and more than the best of all 400 control keys.
- Not confirmed: under 50 %, or not above the controls.
- In between, or fewer than 30 entries: inconclusive.

**One run.** Whatever it gives is published.
