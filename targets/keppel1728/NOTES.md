# The States General to Baron van Keppel, Berlin, September and October 1728: two letters in one numbered code

Status: read. The key gives 257 of 263 cipher words (186 of 192 in the first letter, 71 of 71 in the second). **Both letters were
already deciphered at the time:** Keppel's secretary in Berlin wrote the decipherment beside each copy he received (Nationaal Archief
1.01.02 inv. 8727, "Ontcyffert"), and the States General's own drafts and secret register keep the clear text. Nothing unknown is read here.
What is new is the key: a period code book for the words, and a complete letter table rebuilt from the two letters and their clear texts.

**The letters.** Two secret letters to the Dutch minister at the court of Frederick William I of Prussia:

- **A, resolution of 9 September 1728** (529 groups; inv. 8727 scans 172-173, register copy inv. 4265 scans 154-155). Keppel is
  to find out, quietly, what Prussia means to do about its claim to the Jülich and Berg succession when the ailing Elector
  Palatine dies, and whether Prussian or other troops are being moved towards the Lower Rhine.
- **B, Griffier François Fagel, 8 October 1728** (240 groups; inv. 8727 scans 188-189, file copy inv. 4266 scan 13). The Prince
  of Bevern has come from Vienna to Berlin, presumably to negotiate about the disputes in the house of Wolfenbüttel; Keppel is to
  report what he can learn.

The background of letter A is in the resolution of the same days for the envoys in France (inv. 4265 scan 136, inv. 8732 scans 203-204, seen
in machine text only): it says that an order will go to Keppel to find out the King of Prussia's intention about Jülich and Berg.

## The key

**Words: a period code book.** The Fagel archive in the same repository keeps the code made in 1730 for the next Dutch envoy in Berlin, Van
Reede-Ginckel: 1.10.29 inv. 1227 (alphabetical word list, numbers 201 to 999 without a mark and then 1 to 100 with a caret) and inv. 1226
(names and titles, carets from 101). Keppel's letters use the same list two years earlier. The code book that carries Keppel's own name
(inv. 1223, 1727) does not fit: it has *buyten* at 349, *aancomste* at 224 and *alreede* at 285, where the letters need 380, *aengaende* and *aldaer*.

The test was written down first. The books were copied from the scans by an agent that had seen neither these letters nor any value for them.
Against the values that the clear texts of 1728 had given before the book was used (six numbers already known to agree, 378, 380 and 418 to 421, were left out):

| | plain numbers | caret numbers |
|---|---|---|
| numbers compared | 100 | 18 |
| same word by script (spelling folded) | 92 | 15 |
| same word, wording a little different (*van* for *van de*, *Maj:t* for *Majesteit*) | 7 | 3 |
| different word | 1 (492) | 0 |
| best score of the book moved by 3 to 60 places | 16 | 2 |

Moving the book by one or two places still gives up to 47 and 7, because frequent words stand on two to five neighbouring numbers. The limit of 20 per cent
set for the controls beforehand is therefore broken by the moves of one place, and reached by one move of two; every other move stays below it. One caret number in the script's "same" column, 19^, is
a different word on a closer look (*werken*, where the letter needs *werden*); it is counted as not read.

**Letters: numbers 1 to 168.** Forty-eight runs of three consecutive numbers have one letter each, and every one of the 24 letters
(i = j, u = v) has two runs. The other 24 numbers, in the gaps (19-21, 49-51, 70-75, 100-103, 116-118, 143-145, 167-168), are **switch
numbers**, one for each shift: a switch number moves every following letter on by its shift until the next one. The shift goes up by one from
each switch number to the next: 19 is 4, 20 is 5, 21 is 6, 49 is 7 ... 118 is 22, 143 is 23, 144 is 0, 145 is 1, 167 is 2, 168 is 3.

**How far one letter alone gives the table.** The rule was noticed on the two letters together. Taken alone, letter A and its clear text leave two possible tables
(the switch number is 164 or 167), and letter B leaves 66, because it never shows the runs for p (22-24), s (110-112) and g (128-130).
`derive_letters.py` adds three choices, stated at its head, and then gets one and the same table from either letter. Those choices were made
with the answer known, so they are not evidence. The words each letter gets from the code book and the *other* letter:

| letters taken from | A, of 192 | B, of 71 |
|---|---|---|
| only the numbers the other letter shows | 143 | 63 |
| the same with the rule, all possible tables agreeing | 164 | 70 |
| the same with the rule and the three choices, which is `key.tsv` | 186 | 71 |

**Controls.** With the letters of the table shuffled (1,000 tables, switch numbers kept) at most 2 of the 57 spelled words of letter A and 1 of the 24 of letter B
come out (the key gives 53 and 24). With the order of the shifts reversed, 2 and 1.

**A correction by the rule.** An earlier version of the table took 111 as o, from the word *trachten*. The rule gives s, so the cipher has *traghten*. The clear
copies spell *tragten*.

## The words not read (6 of 263, all in letter A)

Every figure below is clear on both cipher copies (inv. 8727 and inv. 4265), so no better image will change it.

| word | the key gives | meant | why |
|---|---|---|---|
| 49 | *n* | *in* | the clerk left out one letter |
| 84 | *oueslyden* | *overlyden* | 105 for a number of the run for r |
| 109 | *ingeualla* | *ingevalle* | 85 for a number of the run for e |
| 110 | *?at* | *dat* | 172 is outside the table (1-168); what it is remains open |
| 145 | *werken* | *werden* | 19^ for 14^ or 15^ |
| 179 | *en* | *van* | 492, probably 942 (*van*) with two figures changed round; the draft and the register have *van* (the Berlin decipherer wrote *aan*) |

The slips are inferred from the clear copies; only the figures are seen. *Exteren* (for *existeren*) is no slip of the cipher: every clear copy has it.

## The first test (before the code book was known)

The first table was built from letter B and groups 1-337 of letter A with their clear texts, and hashed (`key_frozen_before_test.tsv`,
sha256 `c312a683217ae198f8c0bd3bb542393f5ee072e9de1cf8d66fbd9b3b712c309d`) before the clear text of the last 192 groups of A was opened. Applied
unchanged it gave 150 right, 6 wrong and 36 without a value against the Berlin decipherment (200 shuffled tables: at most 18 right). Before
the freeze a decode of that passage by an earlier table had been displayed; that table alone scores 113 right and 5 wrong. The freeze is local
only: there is no outside time stamp. A second agent recounted it with the same result.

## The count

`count.py` checks `A_words.tsv` and `B_words.tsv` against the transcription and the key, and counts. A word is read when the key gives it as the
clear text has it; spelling, inflection (*eenige*, *eenigen*) and the wording of a title may differ. A number for a phrase is one word. Clerk's slips are
counted as not read. The word values come from the code book, not from these letters; the letter table rests on the clear texts of both letters (see the
table above for the counts without a letter's own clear text).

An independent AI agent, working from the transcription, the key and the scans before it opened this file, counted the same 186 of 192 and 71 of 71, with the same six words
unread. If any difference of wording or inflection counts as not read (*eenige* for *eenigen*, *de* for *den*, a title worded otherwise), it gets 179 (0.932) and 67
(0.944). It also found every word value of the key as the code books have it on the scans, and no wrong figure in the cipher. No person has checked the numbers yet.

## Same code

`goslinga1730` (Goslinga to Ginckel, 1730, another catalogue entry) uses the same word list; all sixteen numbers in both keys agree, apart from 942 (*van*, there *die van*) and small differences of spelling. Its
letters are other tables, numbered 156 to 159, which are also in inv. 1227. Nothing is changed in that target here.

All 2.4 million machine-read pages of the States General's archive (1.01.02) were searched by script for number passages that this letter table turns into Dutch. It found six of the
seven cipher pages of these two letters and their copies (the seventh, inv. 8727 scan 189, has two lines of cipher), and no other letter. Letters badly read by the machine could be missed.

## Transcription

Read from the images (inv. 8727 and the second copy of each letter, inv. 4265 and 4266), figure by figure on both copies. A
second agent transcribed letter A again from the images without opening the first transcription: of the 528 groups it read (one fewer than the 529 of the first), 508 agreed, and
every difference was settled on the image in favour of the first transcription. That clerk writes 80 as a tilted 8 with a small
round 0, which the second reader at first took for 88. The copies may differ
in one figure (B: 566 in 8727, perhaps 568 in 4266); the code book has 566 *heeft* and 568 *heeft gehad*, so 566 is right. Line ends of inv. 8727 scan 173 lost in the binding are read on inv. 4265 and marked [g].

## Who read it before

The clerks of the Griffie enciphered both texts from the drafts. In Berlin, Keppel's secretary deciphered both on the copies he
received. No later reading or edition was found; nothing on these letters is in this repository.

## Files

`A_transcription.txt`, `B_transcription.txt`; `key.tsv` (the key), `key_A.tsv` and `key_B.tsv` (what each letter and its clear text show),
`derive_letters.py`, `key_frozen_before_test.tsv` (the first test); `decode.py` (writes `A_decryption.txt`, `B_decryption.txt`), `A_words.tsv`, `B_words.tsv`,
`count.py`, `replay.py` (for `docs/_replay.py`); `A_clear_copy.txt`, `B_clear_copy.txt`; `A_reading.md`, `B_reading.md`; `A_translation.md`, `B_translation.md`.
No images are included; the scans are open on the site of the Nationaal Archief.
