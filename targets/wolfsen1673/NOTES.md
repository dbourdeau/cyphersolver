# Johan Wolfsen to Gaspar Fagel, Stockholm, 26 November / 6 December 1673

Nationaal Archief, NL-HaNA 3.01.18 (Fagel) inv. 365, scan 0062 (right page) and scan 0063 (left page). Wolfsen was secretary of the Dutch embassy in Sweden. The letter has seven stretches of numbers, 182 in all, with the decipherment of the time written above them.

**Already known in clear; no solution is claimed.** The decipherment is on the page, and the whole letter also stands in clear in the States General's register of incoming secret letters, 1.01.02 inv. 11671 scan 0699. This folder adds the key and the transcription.

**A third table, 43, from Van Haren (added 23 December 2026).** The ambassador Willem van Haren used the same system on 21/31 August 1672, also deciphered on the page at the time: see [haren1672/NOTES.md](haren1672/NOTES.md). Its values are the rows 43 of `key.tsv`.

**Table 44 again, from Vienna (added 23 December 2026).** The envoys Heemskerck and Hamel Bruyninx used table 44, with another number for *a* and under the number 76, in their report of the conference of 23 September 1673, also deciphered on the page at the time: see [conference1673/NOTES.md](conference1673/NOTES.md). It gives b, f, k, l, w and y, which Wolfsen's letter lacks, and five word codes: the rows 76 of `key.tsv`.

**Table 76 again, two years later (added 24 December 2026).** Hamel Bruyninx still used it on 7 April 1675, in a letter also deciphered on the page at the time: see [bruyninx1675/NOTES.md](bruyninx1675/NOTES.md). The table of 1673, unchanged, gives 209 of 212 letters; the letter adds three word codes.

**A letter without a decipherment, read with table 43 (added 25 December 2026).** Van Haren wrote to Johan de Witt on 20/30 January 1672 with table 43. No decipherment of the time is known; Jacob Houtrouw read it (issue #3864), 21 of 23 cipher words, and found b, g and q of the table: see [haren1672_jan/NOTES.md](haren1672_jan/NOTES.md). The same issue completes table 44 from three deciphered letters of Van Haren.

Everything below is about Wolfsen's letter.

## System

One number per letter, 9 to 32. The first number of a passage names the table: **36** on scan 0062, line 5; **44** on scan 0062, line 19, and again on scan 0063, line 14. The table holds until the next indicator. Two three-digit numbers are words. Words are not divided.

| | a | b | c | d | e | g | h | i | k | l | m | n | o | p | r | s | t | u/v | y |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 36 | 18 | 29 | 17 | 16 | 15 | 14 | 12 | 11 | 10 | 9 | 32 | 31 | 20 | 21 | 23 | 24 | 25 | 26 | 29 |
| 44 | 10 | | 11 | 12 | 13 | 15 | 16 | 17 | | | 20 | 21 | 22 | 23 | 25 | 26 | 27 | 28 | |

Table 44 runs up through the alphabet. Table 36 runs down from a to n, passing from 9 to 32, and up from o to y. Letters that do not occur (f, q, w, x, z, and the blanks) are left open in `key.tsv`; we did not fill them in from the pattern.

The gloss often stands a line higher than its numbers: *Keyserlycke armee* is written above the line that ends in 10 15 29 24, and the word runs on at the start of the next line. Reader 2 noted no gloss there; the numbers spell it out.

In table 36 the number 29 stands for both b (*Blom*, *Ratisbon*) and y (*keyserlycke*). It is written 29 all four times. 19 is not used and may have been meant for b; that is a guess.

## How well it fits

179 numbers after the three indicators, 177 letters and 2 words. Each number keeps one value throughout, except 29. This is a fit to a known text: no part was held out. With the same letters in random order (2000 times), at least 68 of the 116 numbers of table 36, and 34 of the 63 of table 44, go against the main value of their number; in the true order it is 2 and 2, that is 29 and the pair u/v (`verification/align_output.txt`).

## Two words that are not settled

| number | above the line, Fagel's copy | register, inv. 11671 |
|---|---|---|
| 401 | *armee* (army) | *neerlage* |
| 366 | *secours* (aid) or *faveurs* (favour) | *clachten* |

"The march of the imperial army to the aid (or in favour) of their High Mightinesses" makes sense. The register's "neerlage tot clachten" does not. `key.tsv` follows the page and says so in its notes.

The word above 366 is hard to read. Reader 1 had *faveur*, reader 2 *secours* with a doubt. A third reader, shown only the image and not told of either, first leaned to *secours* and then, on a sharper crop, called it undecidable between *secours* and *faveurs*. Both fit the sense. On 24 December 2026 two more agents, shown only an enlarged crop of the 5000 px image, both gave *faveur* first, at 40 and 45%, the end of the word unclear to both. That leans to *faveur*, but we still leave it open.

## The other two cipher letters in inv. 365

Scans 0068 and 0080 use another table, indicator 33, with no decipherment on the page. Gustav Fagerlind solved it from the numbers alone and published key and text in issue #3243 on 22 December 2026. It is filed as [wolfsen1674](../wolfsen1674/NOTES.md). We had read the issue before we worked on this letter, so nothing here is an independent test of it.

Both letters are also in clear in the register of 1674, inv. 11672:

| cipher letter | clear copy | date |
|---|---|---|
| scan 0068 | scans 0006-0007 | 10/20 December 1673; received 8 January 1674 |
| scan 0080 | scans 0045-0046 | 31 December 1673 / 10 January 1674; received 30 January |

What the register adds to the issue:

- It confirms the reading. *hebben* and *evenwel*, both in brackets in the issue, are right. The numbers give *evenswel*, with one 14 too many: 21 15 21 26 14 16 21 28.
- The cut-off words on scan 0068 are "den Heere Rijcx Cancelier".
- Both dates in the issue come from the docket of the letter before, on the left page. Wolfsen signed the letter of scan 0068 on 10/20 December 1673 (scan 0069; the issue has 13 December) and that of scan 0080 on 31 December 1673 / 10 January 1674 (scan 0081; the issue has 24 December / 3 January).

## Prior art, 23 December 2026

- This repository: no target, catalogue entry or lead for these scans. `research/leads.json` mentions inv. 346-370 as "partly in cipher". The harvest of 11 November 2026 has the inventory line of inv. 365 as a raw hit (`research/sweep_2026-11-11_dutch_oai/na_hits.jsonl`, line 4068). `research/nationaal_archief/` has only a later letter of Wolfsen from Lisbon (1694).
- Issue #3243 is the first to say that scans 62-63 are deciphered on the page and use another table. It dates them 25 November and 6 December; they are one letter, 26 November / 6 December. It gives no key for them.
- DECODE: searched on 23 December 2026 with a signed-in account (see #3357): no record. The HCPortal AI register has no record for Wolfsen. Printed editions: not searched.

## Not checked

- The numbers were first copied by one reader, who knew the text. On 24 December 2026 two more Claude agents, without key or notes, copied those of scan 0062 from strips of the 5000 px image: 153 of 153 groups the same in both (best of 200 shuffled orders 0.29). The brown decipherment was visible above the numbers. The 29 numbers of scan 0063 have no second copy. Files: `../heemskerck1675/verification/blind_2026-12-24/`. No person has checked them.
- The gloss and the register entry were copied twice, by two Claude agents. Reader 2 read the register before the gloss, so the second copy of the gloss is not blind to the text. The two differ on one word, the one above 366. All readers are Claude models.
- The gloss is small, and some endings are supplied from the numbers (`gloss.txt`).

## Remaining gaps

- Letters f, q, w, x and z in table 36, and q and z in table 44: not used in the letters seen (b, f, k, l, w, x, y of table 44 were added on 25 December 2026 from issue #3864).
- The rest of the word code: only 401 and 366 are seen here.
- A paragraph in clear of ten lines on scan 0063 is not transcribed.

No image is copied here.
