# The States General to Marselis and De Larrey in Paris, 6 October 1749: a wine tax held in reserve

Part of `larrey1748`; the code, the book and the 28 letters are in [`../NOTES.md`](../NOTES.md).

**The text was already known:** the States General kept a clear copy in their secret register. **With the values of the code book at hand, 173 of the 232 cipher words are read (0.746).**
Another 56 words wait for 46 numbers whose values in the book are not in this folder. In the last 3 the numbers, as written, give something else.

**The resolution.** Marselis and De Larrey were in Paris for the Dutch Republic, negotiating with France about renewing the commercial treaty and tariff of 1739. The resolution
tells them, in the part before the cipher, to ask the French court for a final answer. The part in cipher says what the Republic will do if their representations fail:

- French wine and brandy will pay a hundred guilders a cask, not the fifty of an earlier advice.
- Mixed wines count as French, and whoever says that his are not French must prove it.
- The Prince of Orange, as Admiral General, is asked to have the orders ready.
- The two envoys may use this only in the utmost necessity, with discretion.

| | where |
|---|---|
| cipher, 420 numbers and one table sign | Nationaal Archief, The Hague, 1.01.02 (States General), inv. 4410, scans 28 right and 29 left |
| clear copy | the same archive, inv. 4705 (secret register), scan 412, left from line 4 and right |

The cover of the cipher (scan 28 left) has a summary of the time, with the tax of 100 guilders on each cask of wine.

## The count with the code book

`resolution.py` uses the rules of `../count.py`. The values come from the book only: `../key.tsv` (Andrew Beling, #4221) and six more that `../NOTES.md` quotes from the book (`book_quoted.tsv`).

| | words |
|---|---|
| given by the book | 173 of 232 (0.746) |
| with at least one number still to be looked up | 56 |
| the book gives something else | 3 |
| best of 500 shuffled books | 8 |

- **What is missing is a look-up, not a reading.** 46 different numbers (60 places) occur in none of the 28 letters, so they are not in `../key.tsv`. The scans of the book were not opened for this folder.
  The numbers are marked "to look up" in `compare.tsv`: 28 stand for words (book scans 3 to 13, and 14, 15 and 23 to 25 for titles and countries), 18 for letters of table 673 (book scan 17 right).
- **What to expect.** #4221 compared all 283 values of the rebuilt key with the book and lists 13 that differ in substance. None of the 46 is among them. If that holds, the count becomes 229 of 232 (0.987).
  This figure is an expectation, not a measurement, and it is not used anywhere as the read share.
- **A partial check that needs no scan.** All 28 word numbers fall where the order of the book wants them: '106 *guldens* between '104 *grootste* and '107 *gunste*, 881 *extract* between 880 *expressie* and 883 *extraordinaris*.
  The 18 letters have no order, so nothing can be said about them this way.

**The three words that the numbers do not give:**

| line | numbers | the book gives | meant | |
|---|---|---|---|---|
| 28R.09 | 498 | *capaciteit* | *met* | the stroke was left out: '498 is *met* |
| 28R.10 | 49 47 169 67 100 65 | *gebande* | *gebrande* | no number for the *r* |
| 28R.17 | =22 22 142 | *wijnaa* | *wijnen* | 142 is *aa*; 122, one digit away, is *en* |

All three were looked at again on the image: no mark above 498, and 142 is plain.

## The rebuilt key against the book

Before the book was known to us, 283 numbers had been given a value from the cipher and the clear copy alone (`rebuilt_key/`, first sent as `larrey1749` in #4174). `compare.tsv` sets each beside the book:

| | numbers |
|---|---|
| the same, apart from capitals and y/ij | 204 |
| other spelling or ending (*worden*, book *werden*; *sulx*, *Sulks*) | 20 |
| different | 13 |
| to look up | 46 |

The 13 that differ:

| number | rebuilt | book | effect |
|---|---|---|---|
| 7 | *d* | *den* | with 177 it gives *prudentie*; the rebuilt key had *prudenie* and we had taken a letter as missing |
| 177 | *en* | *t* | the same word |
| 12 | *o* | *oo* | *oogmerk*, as in the clear copy |
| 35 | *e* | *ee* | *meenen*, as in the clear copy |
| 80 | *en* | *ende* | |
| 233 | *o* | *e* | *werd*, not *word* |
| 142 | *en* | *aa* | a slip in the cipher, see above; the rebuilt key had hidden it |
| 256 | *aan het* | *aen* | the clear copy has *aan het*; the *het* is not in this number |
| 498 | *met* | *capaciteit* | a slip in the cipher, see above; suspected then, because it broke the alphabet |
| '163 | *Heere* | *de Heer* | |
| ^491 | *tot* | *tot de* | *tot de prompte*, as in the clear copy |
| =310 | *Prince van Orange* | *Prins van Orange en Nassau* | the clear copy has the longer form |
| =314 | *Admiraal Generaal* | *als Admirael Generael* | the same |

=673, which had no value in the rebuilt key, is the sign for letter table 673. It stands before the first letter of the text, and all the letters follow that table.

## How the rebuilt key was tested

Lines 28.01 to 28.20 (276 numbers) were set against the clear copy and gave a first table (206 numbers). It was applied unchanged, once, to lines 28.21 to 29.05 (145 numbers):
60 of them had a value, and 144 of the 152 letters in these were right (0.947; best of 200 shuffled tables 0.614).

- The held-out clear text had been seen as a thumbnail before. The table uses only values from the first lines. The hashes in `rebuilt_key/verification/` are local, without an outside time stamp.
- The earlier count of 230 of 233 words was made with a key built from the same text. It showed only that the key was consistent. The count above replaces it.

## Transcription

The numbers were copied three times by AI readers working apart: twice from images 1100 pixels wide and once from images 5000 pixels wide. The third copy differed from the agreed text of the first two in six
places, and the large image was for the third copy each time. The clear copy was made twice, by two AI readers working apart; they differ in capitals, one accent and one word division.
No person has checked the numbers against the images.

The transcription uses the notation of `../decode.py`, with the mark before the number. The files in `rebuilt_key/` keep the notation in which they were made, with the mark after it (^ roof, - bar, ' stroke).

The doubtful numbers are in `../NOTES.md` under Transcription doubts.

## Who did what

- The clerks of the States General: the clear copy, 1749.
- Andrew Beling (#4221), with AI agents: found and copied the code book, and compared the rebuilt key with it.
- Brice Dudout (#4174), with Claude agents: found the resolution and its clear copy, transcription, rebuilt key, and the count with the book.

No image is included; the scans are open on the site of the Nationaal Archief. DECODE and printed editions were not searched for this resolution.

## Files

- `1749oct06_*`: transcription, decryption (unedited output), words, reading, translation, clear copy.
- `resolution.py` (`--check`), `book_quoted.tsv`, `compare.tsv`.
- `rebuilt_key/`: `key.tsv`, `key_frozen_before_test.tsv` (the first table), `words.tsv`, `transcription.txt`, `count.py` and `verification/` (protocol, hashes, the output of the one run, and `score.py`, which repeats it).
  In the hash lists `key_train.tsv` is `key_frozen_before_test.tsv`, byte for byte; the other names are working files that are not included.
