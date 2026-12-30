# Willem Buys and Paulus Scheltus, Dutch embassy in Paris, 1714-1717: nine letters in the code book Fagel 1211

Status: read in part, each letter with its own status (table below; states left to the maintainers). The code book of the time was found. It opens seven letters to the griffier Fagel; for six of them the States General's own clear copy survives, so nothing unknown is read there, and with those clear copies all seven Fagel letters reach 100% (583 of 583 word numbers; 529 of 583, 0.907, by the code book alone; see "Recount of 30 December 2026"). Across all eight counted letters (the seven to Fagel plus 10 May 1715 to Heinsius), 589 of 590 word numbers count as read (0.998), 535 of 590 (0.907) by the code book alone. New are a postscript of 29 August 1715 (seven numbers) and, in part, a letter to Heinsius of 10 May 1715. A second letter to Heinsius, of 19 August 1715, is decoded, not read: none of its eight numbers fits as printed. **For both letters to Heinsius the match with the book is probable, not proven.**

| letter | word numbers | given by the key | mark missing on the sheet | wrong number | cut or damaged | status |
|---|---|---|---|---|---|---|
| 15 August 1714, Buys to Fagel | 68 | 64 (0.941) | 4 | 0 | 0 | already known in clear |
| 24 August 1714, Buys to Fagel | 32 | 31 (0.969) | 0 | 0 | 1 | already known in clear |
| 10 May 1715, Buys to Fagel, N. 196 and 197 | 76 | 67 (0.882) | 4 | 2 | 3 | already known in clear |
| 26 August 1715, Buys to Fagel | 22 | 19 (0.864) | 2 | 0 | 1 | already known in clear |
| 29 August 1715, Buys to Fagel, postscript | 7 | 7 | 0 | 0 | 0 | read with the period key; no earlier reading found |
| 6 September 1715, Buys to Fagel | 155 | 137 (0.884) | 12 | 2 | 4 | already known in clear |
| 28 May 1717, Scheltus to Fagel | 223 | 204 (0.915) | 14 | 2 | 3 | already known in clear |
| 10 May 1715, Buys to Heinsius | 7 | 6 as printed | 1 mark chosen by the sense | | | read in part |
| 19 August 1715, Buys to Heinsius | 8 | 0 as printed | 8 marks chosen by the sense | | | decoded, not read |

No share is given for the whole target, because the letters differ too much. A person has not checked any of this.

## What the letters without a clear copy say

- **29 August 1715, postscript.** "I cannot see that the King of Spain is mentioned in all this, by which (which would please me very much) my question of last Monday would
  fall away." The question of Monday 26 August is the letter of that day: what is Buys to do if the testament of Louis XIV calls the King of Spain to the regency?
- **10 May 1715, to Heinsius.** Buys hopes to have relieved Heinsius for now of a deliberation on a defensive alliance with this crown (France), which would worry him and which he has so far avoided.
- **19 August 1715, to Heinsius (decoded, not read).** If the marks are as supposed, the book would give: the King of England and his German ministers were not for war, but the present English ministry and the Whigs were. The speaker is
  Baron von Imhoff (the editor's identification).

## The key

**Words.** Nationaal Archief, The Hague, 1.10.29 (Fagel), inv. 1211: a code book for France, begun in 1713. It is an alphabetical Dutch list numbered from 201, and then the same numbers again with
marks: first figure struck, middle figure struck, last figure struck, two dots, bar above. `key.tsv` has 841 entries, copied from the scans: those needed here and others on the same pages. The book has more.

A later hand changed entries in the book. The key has the words of the first hand. The changes met in these letters: 662 *gedelibereert* (struck, *deliberatie* above),
|984 (struck, *Vorst* above), /145 and /146 *hebben* (*wij* and *zij* added), -227 *Sijne Con: Ht*. Under |984 the struck word can be *vrage* or *vraagt*; the clear copy has *Vraage*.
All entries used in the nine letters were looked at again on the scans for such changes.

**Letters.** An underlined number (30, 70 or 90) names a table, and the numbers after it are letters. The book has four letter tables (50, 60, 70, 80; scans 3, 4, 7 and 8), but
**they do not fit these letters**: they agree with the tables rebuilt here no better than chance. So the tables used are rebuilt from clear copies, and `key.tsv` says for each value which one supports it: two other letters in this code
(inv. 4213 and 4214, clear copies in inv. 4638), the resolution of 30 August 1715 with its period decipherment (inv. 8674 scan 872), or this very letter of 1717. Of 167 letter signs, 155 have a value, and 95 have it from another document. The
other 60 rest on the letter's own clear copy; they show that the table holds together, not more.

## The count

`count.py` counts each word number that `key.tsv` gives as it stands on the sheet. `corrections.tsv` has every other one:

- **mark**: the encipherer left out or misplaced a stroke, dot or bar. The number with the right mark is in the book and gives the word of the clear copy.
- **wrong**: another number stands on the sheet. |524, |714, |139 and \283 are clear on the image. In |525 the middle figure is thick (2 or 3), and in /907 the first figure is blotted (1, 3 or 9).
- **cut**: lost in the binding, or not to be divided; the word is from the clear copy.

None of these counts as read by the key alone. The seven letters to Fagel together: 529 of 583 word numbers by the key alone, and 583 of 583 with the secret-register clear copies of the same letters (recount below).

## Recount of 30 December 2026

Daniel Bourdeau decided in PR #4889 that a word spoilt by the cipher clerk or damaged on the sheet counts as read when it stands in a clear copy of the same message. Each of the six clear-copied letters to Fagel has its own States General secret-register clear copy (`*_clear_copy.txt`, Nationaal Archief 1.01.02 inv. 11726, 11727 and 11729), running beside the cipher passage word for word. All 54 word numbers listed in `corrections.tsv` for those six letters (36 missing marks, 6 wrong numbers, 12 cut in the binding) stand in their respective clear copies ([clear_words_2026-12-30.tsv](clear_words_2026-12-30.tsv)).

| Letter | Word numbers | By the code book alone | With the clear copy of the same letter |
|---|---:|---:|---:|
| 15 August 1714, Buys to Fagel | 68 | 64 (0.941) | **68 (1.000)** |
| 24 August 1714, Buys to Fagel | 32 | 31 (0.969) | **32 (1.000)** |
| 10 May 1715, Buys to Fagel | 76 | 67 (0.882) | **76 (1.000)** |
| 26 August 1715, Buys to Fagel | 22 | 19 (0.864) | **22 (1.000)** |
| 29 August 1715, Buys to Fagel (postscript) | 7 | 7 (1.000) | **7 (1.000)** (no clear copy) |
| 6 September 1715, Buys to Fagel | 155 | 137 (0.884) | **155 (1.000)** |
| 28 May 1717, Scheltus to Fagel | 223 | 204 (0.915) | **223 (1.000)** |
| 10 May 1715, Buys to Heinsius | 7 | 6 (0.857) | 6 (0.857, no clear copy; 1 hole) |
| **Eight counted letters** | **590** | **535 (0.907)** | **589 (0.998)** |

19 August 1715 to Heinsius (0 of 8 as printed, no clear copy) stays `decoded, not read` and outside the denominator. No image was opened for this recount; every word is checked against `corrections.tsv` and `*_clear_copy.txt` by `python3 targets/buys1715/recount.py --check`. `decode.py --check`, `count.py`, and `docs/_replay.py buys1715 --check` stay unchanged and pass. The states and `reading_review` entries are left as they were. No person has checked this recount.

**The clear copies differ from the cipher** here and there. In 1717 the cipher spells *etrees* where the copy has *d'Uxelles*. On 29 August 1715 the register copy leaves out the passage in numbers without saying so.

**A clerk at work.** On inv. 8674 scan 226 (15 August 1714) the last lines stand in clear, and somebody wrote the cipher numbers above the words. `1714-08-15_glossed.tsv` has the 38 pairs: 32 agree with the key, 2 do not, 4 have no copied entry. Not in the count.

## The two letters to Heinsius: how strong is it?

Nationaal Archief 3.01.19 inv. 1894 is not scanned. The numbers come from the print (Briefwisseling Heinsius 17 no. 22, p. 15, and no. 334, p. 256); the page images were read, and the print has no stroke, dot or bar anywhere.

- **As printed**, 6 of 7 numbers fit on 10 May (663 860 315 685 610 397 822; not 860) and 0 of 8 on 19 August.
- **With a mark chosen by the sense**, among the three or four entries under each number, the seventh number of 10 May fits too, and so do all eight of 19 August. `heinsius_marks.tsv` has every entry, so the choice can be repeated.
- **Test** (`heinsius_controls.tsv`): from this book the two AI judges, who were not told which set was which, filled all 7 places of 10 May and all 8 of 19 August (one judge 7 of 8, if a doubled *het* counts against it). From the same book moved by 7 or 23 places, or from two other books, they filled none in either letter, except that one judge filled 2 places in one moved set (its record does not say in which letter).
- **From outside**: the editor of the correspondence guessed *defensieve alliantie* for 315 from the context (note to no. 22). The book has exactly that. Heinsius's answer of 15 May 1715 (no. 33) fits.

The test shows that the book has fitting words and wrong books do not. It does not show which marks stood in the letters, and for 19 August everything depends on them. An image of inv. 1894 would settle it.

## Transcription

Read from the scans. Two AI transcriptions were made of each letter to Fagel. The first was decoded before the differences between the two were settled; they were then settled on the image by the second reader without the key, so that
is a second look and not a third reader. Some letter values were noticed while copying. The key was extended after decoding, always from the page of the book, for numbers met in the letters.

Two blind copies came later, by agents that had not seen the others. The first covers 24 August 1714, 10, 26 and 29 August 1715 and the beginnings of 6 September 1715 and 28 May 1717: about 255 of 272 signs the same, and of ten real differences nine were settled on the image for the text
here. The tenth, |13 of 6 September, was read there with its stroke; here it counts as missing. The second covers the rest of the two long letters: 118 of 122 and 303 of 304 signs the same, with every letter sign the same.

Doubtful places are marked `?` and `=` in the transcriptions. /344 (6 September) has an altered first figure; a blind copy read /244.
The clear copies were read on the page images as well as in the archive's machine text.

## Who read it before

- **Six letters to Fagel:** the clerks of the States General, in the secret registers 1.01.02 inv. 11726, 11727 and 11729 (`*_clear_copy.txt`).
- **29 August 1715:** nobody, as far as found.
- **The letters to Heinsius:** nobody, as far as found. The editor says that the numbers are not solved, and made the guess about 315 above.
- **`buys1714`:** four other letters from Buys to Heinsius, in another cipher, solved in part by Tarruck Wheeler (issue #3541). That target listed the numbers of 10 May and 19 August 1715 as open.

## Same code

Buys to Fagel, 31 October 1715 (1.01.02 inv. 4213 scans 211-213) and 5 November 1715 (inv. 4214 scan 25), both with clear copies in inv. 4638. They support the letter tables and are not included here.

## Check by Team CIARA (28 to 30 December 2026, issue #5291)

Claude Code (Anthropic), for Team CIARA, copied every number of the seven letters to Fagel from the scans, and typed the entries of the code book for them, before opening our files. No person took part. Then it compared the two and looked at every difference on the images, no longer blind.

- First pass against ours: 700 of 784 pairs have the same figures. By letter: 359 of 375 in the letter of 1717, 341 of 409 in the others with the glossed rows.
- At the 142 places that differ, the image shows our reading at 96, and at 16 more, not settled, a clear word supports ours. At one (the number over *waardig*, below) the clear word is against us. The rest are not settled, hidden in the binding, or no real difference.
- At 49 places its own decoding gives another word. At 47 of these the clerk's clear copy has our entry; the other two are not decided against us.
- The letter tables 30, 70 and 90 agree with those of the book no better than chance, as said above.

We looked at eight entries of the book on the scans and changed the column `as_in_book` in `key.tsv`: *beeter, maaken, Marchalk, tractaaten, geloven, genegen, Steevenswaart*, and *Sijn Furstelijke Dt:* written out. The check says that the last has no t. On scan 12 a raised t is plain. No word of a letter changes.

One number is corrected. Over *waardig* (15 August 1714, second page, line 12) we had \198, which is not in the key. The last figure is an upright oval with a stroke through it, so 0, and \190 is *waardig* in the book. This stands in the glossed rows and is not in the count.

The check did not cover the letters to Heinsius, the entries with a bar above, or `corrections.tsv`. Our counts stay as they are.

## Transcription doubts

- \190 (15 August 1714, glossed row over *waardig*) - read: 190, last figure struck; checked: image, decode, transcription (second copy, Team CIARA); first copied as 198
- |525 (10 May 1715 to Fagel) - read: |525; checked: image, decode, transcription (clear copy, two AI copies); the middle figure is thick, 2 or 3; a hole in the count
- /907 (letters to Fagel) - read: /907; checked: image, decode, transcription (clear copy); the first figure is blotted, 1, 3 or 9; a hole in the count
- /344 (6 September 1715) - read: /344; checked: image, decode, transcription (clear copy, blind copies); altered first figure, one blind copy read /244
- |13 (6 September 1715) - read: 13 without the stroke; checked: image, decode, transcription (blind copy, which read the stroke); counts as a missing mark
- signs marked ? or = in the transcriptions, and numbers cut by the binding [g] - read: as marked; checked: image, decode, transcription (clear copies); the cut ones are holes (corrections.tsv)

## Remaining gaps

- The marks in the letters to Heinsius, one on 10 May and all eight on 19 August: 3.01.19 inv. 1894 is not scanned (blocker: needs-physical-access). An image of the two letters would settle them.
- 12 letter signs without a value in the tables 30, 70 and 90 (blocker: no-key-material). The tables used have not been found; the words are known from the clear copies.

Not gaps in the word count: the 54 word numbers of the six Fagel letters with a missing mark (36), wrong number (6), or binding cut (12), whose words stand in the States General secret-register clear copies (`clear_words_2026-12-30.tsv`). A wider opening of inv. 8674 and 8701 would still show the 12 cut numbers on the originals.

## Escalation

- [x] siblings: 1.01.02 inv. 4213 (31 October 1715) and 4214 (5 November 1715) are in the same code, both with clear copies; they gave letter values
- [x] clear-pages: clear copies of six letters in the secret registers inv. 11726, 11727 and 11729; the register leaves out the passage of 29 August 1715
- [x] known-keys: code book inv. 1211 fits; the same book moved by 7 or 23 places and two other books of the office do not
- [x] print: Briefwisseling Heinsius 17 nos. 22, 33 and 334 read on the page images; the numbers are printed there as not solved
- [x] key-rebuild: the letter tables 30, 70 and 90 rebuilt from clear copies, 155 of 167 signs have a value
- [x] retry: every number that the key does not give was looked at again (corrections.tsv); blind copies of five letters compared

## Files

For each letter: `*_transcription.txt`, `*_decryption.txt` (unedited output of `decode.py`), `*_reading.md`, `*_translation.md`, and `*_clear_copy.txt` where there is one. `key.tsv`, `corrections.tsv`, `count.py`, `decode.py`, `replay.py` (for `docs/_replay.py`);
`heinsius_marks.tsv`, `heinsius_controls.tsv`, `1714-08-15_glossed.tsv`, `clear_words_2026-12-30.tsv`, `recount.py`. AI agents did the work (model not named). No images are included; the scans of 1.01.02 and 1.10.29 are open on the site of the Nationaal Archief.
