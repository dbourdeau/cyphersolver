# spartak1920: three radiograms of the Soviet station ATH in the cipher "Spartak" no. 20, 27 January to 1 February 1920

Status: read in part. No. 56 is read (19 of 20 words), no. 65 in part (20 of 33, 60.6%), no. 59 is decoded, not read.
Deciphered by Lance Skarada, with Antigravity / Gemini (issue #4758, 28 December 2026), CC BY 4.0. Method: read after matching with key from external sources.
Catalogue 12231.

[Figures](transcription.txt) · [key](key.tsv) · [script](decode.py) · [key output](decryption.txt) · [word list](words.tsv) · [Russian](reading.md) · [English](translation.md)

## The telegrams

Central Military Archive (CAW-WBH), Warsaw, I.301.8.654 part 4. Polish stations took them down. The scans are linked, not copied.

| no. | date | sheet | words | given by the key | state |
|---|---|---|---|---|---|
| 56 | 27 January 1920 | [PDF p. 63](https://web.archive.org/web/20200703134450id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_654_4.pdf#page=63) | 20 | 19 (95.0%) | read |
| 65 | 1 February 1920 | [PDF p. 36](https://web.archive.org/web/20200703134450id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_654_4.pdf#page=36) | 33 (six of them estimated) | 20 (60.6%) | read in part |
| 59 | 29 January 1920 | PDF p. 63 | not counted | pieces | decoded, not read |

Nos. 57 and 58, on the same sheet as 56 and 59, are in a four-figure code with a Polish decipherment and are not part of this folder.

## What they say

No. 56: the chief of radio at 3IR must report at once where the "Two Seven radio code" is. No. 65 names the cipher itself: 3IR must return the cipher Spartak, which has been cancelled since 10 January 1920. No. 65 is signed by the chief of the cipher section of the staff of "eleven". The contributor takes this as the 11th Army at Astrakhan (ATH); the word "army" is not in the text.

## The key

A sheet of the Polish cipher section has the table: ["Spartak" no. 20](https://web.archive.org/web/20200704154922id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_631_5.pdf#page=16), signed Lieutenant Kowalewski, 1 January 1920 (I.301.8.631 part 5, PDF p. 16). The printed form is of July 1921, so the sheet is a later copy. It gives two to four syllables for most pairs of figures and does not say how to choose.

Lance Skarada found the rule: there are two tables. The first, third, fifth pair of a passage takes the first table, the others the second. After a clear word the count starts again. Zeros at the end only fill the last group.

`key.tsv` has both tables. Grades: S = on the sheet and used here; P = from the sense, not on the sheet; U = on the sheet, put into one of the two tables by the contributor without a use here that confirms it.

Values from the sense: 37 *му* (first table), 80 *им* (first), 17 *мы*, 34 *ны*, 52 *ма*, 84 *ф*, 95 *от* (all second). *от* stands in two different words and is counted as sure; words with one of the others are holes. The contributor also had 98 *х* as new; on the scan the sheet has *х* there.

## Test

Made by the contributor, not made again: the readable passages score better on a Russian letter model than 500 of 500 random tables and 500 of 500 random orders of the two tables.

## What was checked

- The review wrote its own script from the rule and the table: the same text.
- All figures compared with both scans by an AI agent: one difference. No. 65 has 78881, not 75881. This gives *января* in place of *енваря*.
- The Polish sheet was opened, and its cells compared with the contributor's list. Four cells were changed (07, 85, 98, 99); none of them changes a counted word.
- *перваго февраля* (65.2) comes out if the two tables change places after seven unread pairs, that is, if one pair was lost.
- No person has checked the figures or the reading.

## Transcription doubts

- 65.6, 78881 or 75881 - read: 78881; checked: image, decode (*января*)
- 56.1, 68272: a 2 written over the line - read: 68272; checked: image, decode (*не ме д*)
- 65.3 to 65.5, 1879 and 7, underlined with a wavy line - read: not used; checked: image, decode (a number of four figures and a single figure do not fit the pairs); uncertain already for the receiving station

## Remaining gaps

- no. 56: *почему* (*му* from the sense) - blocker: no-key-material
- no. 65: *означенныи, шифр* (second time), *им, штарма* (values from the sense) - blocker: no-key-material
- no. 65: *приказанию, военкома, вернуть* and five unread places - blocker: illegible (lost in reception)
- no. 59: most of it - blocker: illegible (the station noted strong interference)

## Escalation

- [x] siblings: nos. 57 and 58 are in another code. More Spartak traffic with Polish solutions is in I.301.8.660 part 8, PDF 55-78. The finder looked at all 24 pages (29 December 2026): traffic of January to March 1921 between Baku and Persia, in a later table in the order of the alphabet. No second copy of no. 65 was found there, in I.301.8.654 parts 1 and 4, or in I.301.8.631 parts 1 to 5; I.301.8.654 parts 2 and 3 are not checked
- [x] clear-pages: no clear copy of the three
- [x] known-keys: the sheet of 1920; the two tables in [I.301.8.660 part 8](https://web.archive.org/web/20200705014909id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_8.pdf#page=60), PDF pp. 60 and 72 (forms of November 1920), were opened in the review: another table in the order of the alphabet, without *му, ны, мы, им, от*, so they do not settle the open values
- [x] print: none found by the contributor
- [x] key-rebuild: the split into two tables; seven values added
- [x] retry: the damaged places were tried by the contributor with single slips of the Morse signs; the results are proposals and stand in brackets

## Credit

Lance Skarada, with Antigravity / Gemini (issue #4758, CC BY 4.0): the rule of the two tables, the transcription, the reading and the translation. The Polish cipher section (Kowalewski): the table. Files and counts: the review (AI agent).
