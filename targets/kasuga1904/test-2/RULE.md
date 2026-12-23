# Second test of the two frozen keys, on telegrams nobody used to make them

Written 23 December 2026, 15:10 CET, before any image of the test pages was opened. No score is known.

**Question.** Do the entries of the two keys have the same meaning in telegrams that had no part in making them? For the first book this is above all a question about the 542 entries added after the first test, which were never tested.

**Frozen.** `key1_frozen.tsv` (893 entries) and `key2_frozen.tsv` (421), both the files of commit e701eead263; `proposed_frozen.tsv` (57 proposed meanings: 16 in book 1, 41 in book 2); `score.py` (unchanged from the first test), `run2.py`, `sample.py`, `sample.tsv`. SHA-256 in `RULE.sha256`.

**Not used before.** The item numbers below occur nowhere among the sources of either key. The files that made them are C09020075600 to 076300 and C09020245700; C11081493800 served the test of 1899 and is left out here.

**Three series, in this order, one run of the program each.**
1. Destroyers, JACAR C11081493000 (1898-1900). A survey counted 53 telegrams in code words with their clear text: 50 with Portuguese-looking words, 3 with Latin-looking words (C11081493500 p.53-54, C11081494600 p.52, C11081494700 p.27-28), taken for another book and left out. Of the 50, 20 are drawn by `sample.py` (`sample.tsv`). Sampled because copying all of them is too much work for one sitting. Key 2.
2. Battleship Shikishima, JACAR C11081497200 (1899-1900), every telegram on the pages listed by the survey: 4, 6, 10, 21-22, 44, 47-49, 57-58, 60, 62, 64, 66, 70, 72. Key 2.
3. Secret telegrams, JACAR C09050512500 (Chefoo and Shanghai, August-September 1904), p. 3-6, 9-11, 14-15. Key 1.
The book was guessed by the survey from the look of the words. The program counts the words of both keys in every telegram, so a wrong guess shows. A page that cannot be read or reached is listed, not replaced.

**Known beforehand.** The agent that wrote this rule has not opened the columns of meanings in the keys. It has seen about thirty meanings quoted in `NOTES.md` and `test-1899/`. It copies nothing.

**Who copies.** (1) Code words: one agent that has seen neither key, folder nor clear text; Japanese notes written on the forms are masked first. (2) Clear texts of the time: two agents, each blind to the other and to the keys. If a telegram has no running clear text, its glosses are written one after another as its clear text. (3) A third agent rules from the image where the two clear texts differ, blind to who wrote what and to the keys. All files are hashed before the program runs; nothing in them changes afterwards.

**Counted.** Different entries of class G or A found in telegrams that are kept. A telegram is kept if at least 2 of its words and at least 20 % of them are in the key, and it has a clear text. A word counts if it is spelled as in the key, or is a key word of 5 letters or more followed only by particles in plain letters. Words that differ by a letter are not counted.

**Right.** The meaning stands in the clear text in the order of the telegram, without overlap, within a quarter of the text's length of its expected place, in more than half of the entry's occurrences (functions of `score.py`).

**Ceiling.** With the glosses hidden, the program found 280 of 316 entries (88.6 %) on the messages the key was made from, since clear texts are worded freely.

**Controls.** 200 keys with the meanings shuffled, 200 keys in which each entry takes the meaning of a neighbour 1 to 3 lines away.

**Main figure.** Series 1 and 2: all G and A entries of key 2, on the settled clear text. Series 3: G and A entries of key 1 added after the first test; all entries are given as a second figure.

**Threshold, each series on its own.**
- Confirmed: at least 30 entries counted, at least 75 % right, more than the best of the 400 controls, and at least 75 % also on each single copy of the clear text.
- Not confirmed: at least 30 entries counted, and under 50 % right or not above the controls.
- Otherwise inconclusive.

**Proposals.** Those met are listed one by one, with the place found or not. They are never part of the figures and nothing is moved into the key because of a hit.

**One run per series.** Whatever it gives is reported.
