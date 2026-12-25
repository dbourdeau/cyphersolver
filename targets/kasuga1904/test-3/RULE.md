# Third test, one more try: the frozen second key on denser telegrams of 1899-1900

Written 23 December 2026, 17:23 CET, before any image of the pages below was opened for this test. No score is known.

**This is one more try, not a replacement.** The second key was already tried on the telegram of 1899 (nothing to count), on the destroyers (8 of 9) and on the Shikishima papers of C11081497200 (23 of 33); both series of the second test were inconclusive (`../test-2/`). Those verdicts stand whatever comes out here, and the number of tries has to be kept in mind when this one is read.

**Frozen, all unchanged:** `key2_frozen.tsv` (421 entries), `key1_frozen.tsv` (893, used only to see which book a telegram is in), `proposed_frozen.tsv` (57 proposals), `score.py`. New: `run3.py`, which is `run2.py` of the second test with the changes listed below. SHA-256 in `RULE.sha256`.

**Telegrams, one single series.** Files of the battleships Asahi and Shikishima (JACAR), chosen from a survey of the volumes because their code texts are longer. The survey noted page, date, office and number of words; it gives no score. Fourteen units, fixed here:

| Id | File and pages in code | Clear text |
|---|---|---|
| A4-p25 | C11081504000 p. 25-29 | p. 21-24 |
| A4-p46 | C11081504000 p. 46-47 | p. 45 |
| S3-p04, S3-p10 | C11081497300 p. 4; p. 10 | on the form or a neighbouring page |
| A3-p04 | C11081503900 p. 4 | p. 3 |
| A3-p34, A3-p21, A3-p15 | C11081503900 p. 34; p. 21; p. 15 | on the form or a neighbouring page |
| A5-p08, A5-p16, A5-p20, A5-p23, A5-p26, A5-p36 | C11081504100 p. 8; 16; 20; 23; 26; 36 | same |

A unit that turns out to hold two telegrams is split (a, b). Two copies of one telegram count once: the more legible is taken. If the clear text is not on the form, it is looked for up to three pages before and after, by date, office and sender. A page that cannot be read or reached is listed, not replaced. None of these files is among the sources of either key, and none occurs in the repository.

**Who does what.** The writer of this rule has not opened the key files. It knows the meanings quoted in the notes and the misses of the second test. It opens no image and no copied clear text before the program has run.
1. A first agent takes the views and cuts them up. It sees whole pages, so it copies nothing that is used for the score. For the word copyists it covers **every** Japanese sign on the pages in code, before they see anything; clear texts go into separate images.
2. A second agent sees only the covered images and lists any Japanese sign still readable. What it lists is covered, and it looks again, until nothing is left. Only then are the word images passed on.
3. Two agents copy the code words, each blind to the other, to the clear texts, to the keys and to this folder. The second agent rules from the image where they differ, not knowing who wrote what. A word that stays undecided is left out.
4. Two other agents copy the clear texts, blind to each other, to the code words and to the keys. A third one rules where they differ. A sign that stays undecided is left out.

All copies are hashed before the program runs, and nothing in them changes afterwards.

**Kept.** A telegram counts if at least 2 of its words and at least 20 % of them are in the key, and it has a clear text (its glosses in order, if there is no running text). A word counts if it is spelled as in the key, or is a key word of 5 letters or more followed only by particles in plain letters.

**Right.** The meaning stands in the clear text in the order of the telegram, without overlap, within a quarter of the text's length of its expected place, in more than half of the entry's occurrences.

**Changed from the second test, in the program only.**
- Old character forms missing from `score.py` are folded into the new ones on both sides. 收, 彈 and 轉 were found missing in the second test; `run3.py` adds them with a table of other pairs of the same kind (EXTRA). Only the written form of a character changes, never its meaning.
- The same figures without the added table are printed for information. The verdict rests on the first ones.
- The figure for each volume is printed for information.

On the messages the key 1 was made from, the changed program gives 440 of 474 entries, as did the old one (with glosses shown).

**Main figure.** All G and A entries of key 2 met in the kept telegrams of the single series, on the settled clear text.

**Threshold, as in the second test.**
- Confirmed: at least 30 entries counted, at least 75 % right, more than the best of the 400 controls (200 keys with shuffled meanings, 200 with the meaning of a neighbour 1 to 3 lines away), and at least 75 % also on each single copy of the clear text.
- Not confirmed: at least 30 entries counted, and under 50 % right or not above the controls.
- Otherwise inconclusive.

**Proposals.** Those met are listed one by one, right or not. They are never part of the figures, and nothing is moved into the key because of a hit.

**One run.** Whatever it gives is reported.
