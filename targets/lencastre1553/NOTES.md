# lencastre1553: Afonso de Lencastre, Rome, to João III, 1553 to 1555

Status: read in part, 224 of 249 cipher words (90.0%). Letters A and B are read; C is read in part (91 of 114, 79.8%). Blocked: the open words of C occur once.
Contributed by Dragynrain (issue #5579, December 2026). Catalogue 13155 (A and B); C is not in the catalogue.
Method: key recovered from ciphertext-only.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

[Reading](reading.md) · [English](translation.md) · [key](key.tsv) · [word by word](words.tsv) · [check](decode.py) · [replay](replay.py) · [page](../../docs/lencastre1553.html)

The letter of Diogo da Silva of 1552, sent in the same issue, has another key: `silva1552`.

## The letters

Printed in *Corpo Diplomatico Portuguez* VII (Lisbon, 1884). The editors wrote "Não percebemos esta cifra" and "Não entendemos esta cifra".

| letter | manuscript, Torre do Tombo | print | units | words | from the key | mended | open |
|---|---|---|---|---|---|---|---|
| A. 18 November 1553 | [CC/1/91/48](https://digitarq.arquivos.pt/documentDetails/a013cf7fa4a64e338d573fcac6809a1c) | [p. 277](https://archive.org/details/corpodiplomtic07acaduoft/page/n288/mode/1up) | 99 | 27 | 27 | 0 | 0 |
| B. 10 January 1554 | [CC/1/91/84](https://digitarq.arquivos.pt/documentDetails/cafad05c8ae94aaea5ca271b1bee3df7) | [p. 305](https://archive.org/details/corpodiplomtic07acaduoft/page/n316/mode/1up) | 414 | 108 | 106 | 2 | 0 |
| C. 18 June 1555 | [GAV/2/2/55](https://digitarq.arquivos.pt/documentDetails/495df7956e964893a646f55c6daffd82) | [p. 422](https://archive.org/details/corpodiplomtic07acaduoft/page/n433/mode/1up) | 559 | 114 | 91 | 18 | 5 |

C is printed again, as bare figures, in *As Gavetas da Torre do Tombo* I (1960), p. 331 (contributor).

## The key

One or two figures for a letter, run together inside a word: 174 can be 17-4 or 1-74. So the key alone does not cut the figures; the sense chooses.
3, 4, 6, 7, 8, 9, 10 are n, o, q, r, s, t, u, in alphabetical order.

## Evidence

- A clerk of the time deciphered other passages of letter B (images m0441 and m0442). The contributor found the sheet after reading the passages above.
- In the review 28 words of one of those passages (image m0435, "dizemdo segundo dizem que ...") were copied and compared with the clerk's words on m0441. The key gives all 28. The best of 2,000 keys with the same values mixed gives 3. The copy was made with the clerk's text in view, so the test is somewhat generous.
- 82, 28, 94 and 20 were settled from the clerk's sheet.

## What was checked

- All figures of A, B and C against the print (scans of pp. 277, 305 and 422, 31 December 2026). The only differences are the corrections the contributor lists from the manuscript.
- Manuscript images opened in the review: CC/1/91/84 m0432, m0434, m0435, m0441; GAV/2/2/55 m0008. The corrections 20 for 70, 768922 and 66 for "bb" are clear on them. Not every figure was compared with the manuscript.
- The statistical test (docs/_validate.py) passes.
- Not checked: the manuscript of A; the contributor's solver and its tests; Barroso's thesis (2022), Castro (1944-46) and Tavim (2015), which could hold an earlier reading.
- No person has checked the readings.

## Transcription doubts

- 1714201446 (B, after "em que") - read: 1714201446; checked: image, decode; the first figures are blotted, the print has 1914701446.
- 8112 (B, before "muito") - read: 8112; checked: image, decode; the print has 81212; the manuscript (m0432) has a blotted figure between 81 and 12.
- 143646 vd42 (C) - read: as in the print; checked: image, decode; the edition of 1960 has "rd42" (contributor).

## Remaining gaps

- C: 143646, 42, 17221482174, 3422138, 19123142846 - blocker: too-short
- C: 18 words with a letter left out or changed (slips or abbreviations) - blocker: too-short

## Escalation

- [x] siblings: eleven other letters of 1552-1555 looked at by the contributor, no cipher; CC/1/91/41 has cipher with a decipherment of the time, not tested.
- [x] clear-pages: the clerk's sheet with letter B.
- [x] known-keys: the key of `silva1552` is another one.
- [x] print: the edition of 1884 and that of 1960 have bare figures.
- [x] key-rebuild: done.
- [x] retry: the open words of C were tried with 23 = o and other cuts; no word came out.

## Credit

Dragynrain, with Claude Opus 5.6 (issue #5579).
