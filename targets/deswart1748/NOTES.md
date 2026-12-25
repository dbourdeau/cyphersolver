# The States General to Marcellus de Swart, St Petersburg, 24 May 1748 and 6 July 1750: two resolutions in one numbered code

Status: decoded, not read. **Both letters were already known in clear.** The States General's own secret registers, in the same archive,
hold the full text of each. The clear text of 1748 is the source of the table given here; it was not broken from the cipher.

**Result.** The Dutch envoy in Russia was sent extracts from the secret resolutions, partly in numbers and partly in clear:

- **24 May 1748** (925 cipher groups). De Swart is to give the Empress Elizabeth copies of the preliminary articles of peace
  and of the armistice, after speaking with Lord Hyndford, and to ask her to press the court of Vienna to accede. The letter
  explains why the Republic signed: it feared for the Barrier towns, and had little hope of relieving Maastricht.
- **6 July 1750** (234 cipher groups). De Swart is to plead, with the ministers of Vienna and Great Britain, for the release of the Duke
  of Courland, whom Russia held.

The two letters use the same code. The table made from the 1748 letter was applied unchanged to the 1750 letter:

| 1750 letter, table of 1748 | groups |
|---|---|
| in cipher | 235: 234 and one switch sign |
| with a value in the table | 141 |
| **value agrees with the clear copy** | **140** |
| value does not agree | 1 (41 *en*, where the text needs *u*: a clerk's slip, below) |
| not in the table | 93 |

## The count

No value is counted on the letter it was learned from. The 1750 letter is counted with the table of 1748 (`key_1748.tsv`), and the 1748 letter
with the values that the 1750 letter gives (`key_1750.tsv`).

| | 1748, 474 words | 1750, 157 words |
|---|---|---|
| **words that the other letter's table gives** | **119 (0.251)** | **77 (0.490)** |
| groups with a value in it | 233 of 925 | 141 of 234 |
| words with 500 shuffled tables, best (mean) | 30 (7.67) | 11 (2.58) |

- So neither letter can be read from the code alone. In `1748_reading.md` and `1750_reading.md` the words that the other letter does not give
  stand in brackets, from the clear copy.
- A group that stands for a phrase (*haar hoog mogende*) counts as one word.
- With the values that each letter supplies for itself the whole text comes out. That is no test and is not counted.

## The test on the 1750 letter, and its limits

- The table was made from the 1748 letter and its clear copy only. By the file times it was hashed at 22:04 on 24 December 2026, the decoded 1750
  letter at 22:06:50, and the clear copy of 1750 (inv. 4707) was downloaded after that, at 22:06:54.
- **The freeze is a local record.** It has no outside time stamp and is not in the freeze registry. The scans of the 1750 letter had been
  downloaded before the table was hashed; that they had not been opened rests on the working notes.
- Ten of the 235 groups (the seven for *envoye aan het hof van haare majesteit de keyzerin* and the three before *Majesteit* in *Rus-Keyzerlyke Majesteit*)
  had been looked at earlier in machine-read text. Without them the result is 131 right, 1 wrong, 92 not in the table.
- A second AI reader read all 234 groups against the clear text one by one, with the same result.
- Shuffled inside each series and letter table, the values of 1748 gave at most 21 right in 200 trials.

## The code

- Numbers 1 to 999 in four series: no mark, a bar above (written `-` here), a circumflex (`^`) and a small ring (`o`). The mark makes a different group: 243 is
  not 243-.
- The words run alphabetically through the series: *aan* to *geen* without a mark, *geensints* to *plaatsen* with the bar, *profiteren* to
  *voorsz* with the circumflex, *voortaan* to *zeemogentheden* with the ring. Names, months, numerals and titles stand together
  high in the ring series (from about 553).
- **1 to 200 without a mark are letters and small syllables, with three tables.** 125, 154 and 25 are the signs for the first, second and
  third table (A, B and C in the key files). The 1748 letter uses all three in turn; the 1750 letter uses only the third.
- A small clear letter after a number is an ending: 852s *jaar-s*, 446e *zodanig-e*.
- The numerals take two numbers a step: 885o 4, 893o 8, 896o 9th, 910o 16th, 911o 17, 912o 17th, 921o 40, 933o hundred.

`key_1748.tsv` is the frozen table (sha256 94b86503b0a88c24d54f17106326f00545a96196fa4d093c24e290948d247bd3), 550 numbers and the three switch signs. It is left as it
was, so it still has the slips listed next. `key_1750.tsv` has 185 rows from the 1750 letter and its clear copy: 102 agree with the
1748 table, 82 are new, one is a slip. **The new values come from the 1750 clear copy and are never counted for the 1750 letter.**

### Clerk's slips and doubtful values

All of these numbers are plain on the images. What the clerk meant is inferred from the order of the tables.

- **Table B, 17** stands once for *en* and once where *f* is wanted. Its neighbours 16 and 18 are *en*, and *f* is 130 and 131. In
  *vereffenen* the clerk wrote 130, 17, 1, 18; most likely the "17, 1" is a miswritten 131. Then 17 is *en*, and the value *e* for 1 falls away.
- **Table C, 9** is *t* three times, like 8, and once stands for *a* in *accessie* (9, 2, 479). *A* is 12, 13 and 94; most likely the
  4 of 94 was left off.
- **915o** is *20* in the heading of 1748 ("den 4 en 20 Mey", the four-and-twentieth). By the step of the numerals 915o is 19 and 20 is 917o, so this is most likely
  a slip. The date is not in doubt: the clear register is dated 24 May, and that was a Friday (*Veneris*).
- **Table C, 41** is *en*. In *prudentie* (1750) it stands for *u*, which is 141 and 142; the last or first figure was probably left off.
- **Marks left off in 1748:** 243, 322, 392, 438, 575 and 739 stand once each without their mark. The rows are marked and not used.
  852 *jaar* is out of order without a mark and probably lacks its ring (854o is *maand*, 859o *April*).
- **Table A, 23** is *c* twice and *e* once (*barriere*).

## Source

Nationaal Archief, The Hague, archive 1.01.02 (States General), open scans on the archive's site.

| letter | cipher copy | clear copy |
|---|---|---|
| 24 May 1748 | inv. 4393, scans 208 right to 210 left | inv. 4703, scans 374 left to 376 left |
| 6 July 1750 | inv. 4415, scans 44 right and 45 left | inv. 4707, scans 219 left (foot) to 220 left |

**The addressee.** Both letters call him only *de Swart*. He is Marcellus de Swart, resident in Russia from 1733 and extraordinary envoy and minister
plenipotentiary from 1747 to 1760, according to the archive's
[inventory of the legation in Russia](https://www.nationaalarchief.nl/onderzoeken/archief/1.02.13) (1.02.13, section II). He is not the Johan Isaac de Swart
of `../deswart1782`, who was resident from 1773 to 1794.

## Who read it before

- The clerks of the States General wrote both texts in clear in the secret registers (inv. 4703 and 4707). These copies are transcribed in
  `1748_clear_copy.txt` and `1750_clear_copy.txt`. They fixed the word division and the meaning of every group.
- No printed edition was found in two short web searches. The printed resolutions and the literature on the peace of Aix-la-Chapelle and on
  Courland were not searched systematically.

## What was checked

- The 1163 groups of both letters, with every mark, were transcribed twice from the images by AI readers, the second without opening the first
  transcription: no difference in any number or mark. Four corrected or smudged groups that the first reader had marked doubtful were settled.
- The second reader compared the clear copies with the images. One word of the 1750 copy was corrected (*voorleeden*); it does not touch the count.
- `python targets/deswart1748/decode.py --check` reproduces the decryptions, and `count.py --check` confirms that the readings bracket
  exactly the words that the count leaves open. `python docs/_replay.py deswart1748`: 196 words exact, none unmarked; it sets aside the 435 open words,
  so its percentage is not the share read.
- No person has checked the transcription or the reading.

## Remaining gaps

- 435 words (355 of 1748, 80 of 1750) with a number whose value is known only from the letter itself - blocker: needs-physical-access; the clear copy gives the word but cannot confirm the value. De Swart's own papers have three volumes of ciphers of 1750-1751 (Nationaal Archief 1.02.13 inv. 66), not scanned. Whether this code is among them is not known; if it is, it settles every value
- The copies that De Swart received, perhaps with his own decipherment, in the annexes to his journals of 1748 and 1750 (1.02.13 inv. 23 and 25) - blocker: needs-physical-access; not scanned
- What the clerk meant at 17 (table B), 9 and 41 (table C), 915o and 23 (table A) - blocker: too-short; each stands on one or two places, and the same volumes would settle it
- The single dots over 998 and 781 in the 1750 letter - blocker: too-short; each occurs once, and both values fit the clear copy without a mark

## Escalation

- [x] siblings: the table of each letter was tried on the other. `../deswart1782` has a different code (below)
- [x] clear-pages: the clear copies of both letters found and transcribed
- [x] known-keys: the 1765 code book for Russia (DECODE R1038, in `../deswart1782`) compared: not this code
- [x] print: two web searches only; no edition found
- [x] key-rebuild: `key_1748.tsv` and `key_1750.tsv`
- [x] retry: every line of cipher transcribed a second time

## Transcription doubts

- 76 (4393-0209L line 10) - read: 76; checked: image, decode, transcription (ink strokes above the 7, a struck-out bar or a smudge; *a* in *la Ville*)
- 34 (4393-0209L line 13) - read: 34; checked: image, decode, transcription (the 3 written over another figure; *o* in *superioriteit*)
- 770o (4393-0209L line 25) - read: 770o; checked: image, decode, transcription (last figure corrected; *Groot Brittannien*)
- 19 (4393-0208R line 2) - read: 19; checked: image, decode, transcription (the 9 written over a 3; *e* in *Veneris*)
- 101 (4393-0209R line 10) - read: 101; checked: image, decode, transcription (small damage on the last two figures; *s* in *Rus*)
- 781 (4415-0044R line 8) - read: 781; checked: image, decode, transcription (the 1 written over a 2, with a dot; *eenen* in *Weenen*)

## Related

- `../deswart1782`: Johan Isaac de Swart's despatches from St Petersburg of 1782 and 1787, read there with the 1765 code book of the legation. The system is of the same
  kind (numbers up to 999 changed by a mark), but the book is another: 206 numbers have a value in both, and none has the same value.
