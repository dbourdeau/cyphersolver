# paets1674_jul: Adriaan Paets to Lieutenant-Admiral Tromp, Madrid, 10 July 1674

Status: read with known key (25 Dec 2026). 563 of 570 cipher words (0.988) come out letter for letter; the other seven carry one slip each of the writer and count as holes. Contributed by Jacob Houtrouw with Claude Opus 5.6 (issue #3703, CC BY 4.0).

## The letter

- Nationaal Archief, The Hague, Raadpensionaris Fagel, 3.01.18 inv. 385, scan 0099 (right page) to scan 0102; docket on scan 0103 (left page). Links: https://www.nationaalarchief.nl/onderzoeken/archief/3.01.18/invnr/%40385/file/NL-HaNA_3.01.18_385_0099 and the next three.
- The copy that Paets sent to Grand Pensionary Fagel. It opens "Edele &c." and names nobody; the covering letter of the same day (scans 0103R-0107L) and the register name Tromp.
- Seven pages, partly in cipher, no gloss: 2,846 numbers (2,802 for letters, 34 code numbers, one plain 300, nine changes of alphabet).

## Key

The key published here by minimumnz for Paets's letters (`../paets1674_oct/key.tsv` and the other Paets folders), with 378 from `../paets1673_1674` (Craig Vander Galien), applied unchanged. New: **265 = haer Ho: Mo: Armade ter Zee**, from the clerk's clear copy of the covering letter. `key.tsv` has the values used here.

## The clear copy

The States General's register of secret letters received (1.01.02 inv. 11672, scans 0349-0350) has the whole letter in clear. The contributor found it after the reading was finished, and reports the same text from beginning to end, with 48 of about 1,050 words different, nearly all in spelling. F.J.L. Krämer (1892), p. 176, sums the letter up in one sentence. So the content was known; no printed text is known.

## Checks

- `python decode.py --check`: all 2,846 numbers looked up again, the same text as in the issue.
- Review, 25 Dec 2026: parts of 19 lines on scans 0100 (left page) and 0102 (left page) compared with the scans. No difference; the slips *geboniungeert* (34 for 35) and *versecc* (45 left out) are in the manuscript.
- Not checked in the review: the other lines, the covering letter, the register, Krämer.

## Transcription doubts

The contributor left no sign open: two copies by the same AI model agree in all 2,846 numbers. The seven slips of the writer (holes in the count) and two supplied places:

- 34 for 35 (0100L, line 9) - read: gebonivngeert for geconiungeert; checked: image, decode; seen on the scan in the review, the writer's slip
- 34 for 35 (0100L, line 15) - read: exebvtabel for executabel; checked: image (contributor), decode
- 99 for 89 (0100R, line 16) - read: behaley for behalen; checked: image (contributor), decode
- 21,19 for 22,20 (0100R, line 21) - read: nl for om; checked: image (contributor), decode; the figures of alphabet 3, just after the change to 6
- 26 for 25 (0101R, line 8) - read: tovden for souden; checked: image (contributor), decode
- 45 left out (0102L, line 8) - read: versecc for versoeck; checked: image, decode; seen on the scan in the review, the writer's slip
- 16 for 17 (0102L, line 14) - read: get for het; checked: image (contributor), decode
- "van" missing between "wapenen" and "dese croon" (0100L, line 7) - read: [van]; checked: image, decode; the register has it (contributor)
- a nought missing from 3000 (0099R, line 21) - read: 300[0]; checked: image (contributor), decode; supplied from the sense

## Remaining gaps

None. The seven slips are the writer's.

## Escalation

- [x] siblings: the covering letter to Fagel (scans 0103R-0107L), same day and cipher, gives 265.
- [x] clear-pages: register copy found (1.01.02 inv. 11672).
- [x] known-keys: the Paets key, unchanged.
- [x] print: Krämer 1892, summary only.
- [x] key-rebuild: not needed.
- [x] retry: not needed.

## Credits

Jacob Houtrouw (writing as Jake Tschakka), with Claude Opus 5.6: transcription, reading, translation, 265. Key: minimumnz; 378: Craig Vander Galien.
