# affry1757b: d'Affry's code with the French army in Germany, ten letters, 1757-58 (The Hague, Nationaal Archief 1.10.29, inv. 5186-5187)

Status: read in part, open avenues. 1,136 of 1,307 cipher words (86.9%). Method: key recovered from external plaintext. Contributed by Jacob Houtrouw, with Claude, issue #5577, 30 December 2026, CC BY 4.0.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## The letters

Louis-Auguste-Augustin, comte d'Affry, French minister in The Hague, to the commanders of the French army in Germany: three letters to Marshal d'Estrées, six to Marshal de Richelieu, one to the comte de Clermont, 25 July 1757 to 28 April 1758. They stand in the registers of intercepted letters in the Fagel papers. Most of each letter is in clear; twelve passages are in numbers (1,994 numbers, 549 different). By the contributor nothing is written between the lines or in the margins: the Dutch had d'Affry's code with the court, but copied these passages as numbers.

It is not the code of [`affry1757`](../affry1757/NOTES.md) (letters to the ministers) and not that of [`affry1757c`](../affry1757c/NOTES.md) (R1071, to Vienna). We put this key on R1071: 279 of 761 numbers have a value, and there is no text.

| letter | passages | words read | share |
|---|---|---:|---:|
| d'Estrées, 25 July 1757 (No. 20) | 1 | 134 of 147 | 91.2% |
| d'Estrées, 1 August 1757 (No. 22) | 2 | 70 of 80 | 87.5% |
| Richelieu, 15 August 1757 (No. 1) | 3, 4 | 321 of 373 | 86.1% |
| Richelieu, 18-19 August 1757 | 5, 6 | 202 of 215 | 94.0% |
| Richelieu, 26 August 1757 (No. 4) | 7 | 55 of 64 | 85.9% |
| d'Estrées, 1 September 1757 | 8 | 98 of 114 | 86.0% |
| Richelieu, 13 September 1757 (No. 10) | 9 | 41 of 51 | 80.4% |
| Richelieu, 7 November 1757 (No. 18) | 10 | 24 of 26 | 92.3% |
| Richelieu, 5 December 1757 (No. 21) | 11 | 132 of 169 | 78.1% |
| Clermont, 28 April 1758 (No. 19) | 12 | 59 of 68 | 86.8% |

**How it is counted.** By script on `reading.md`, words divided at spaces (*l'ordre* is one word). Holes: guesses, slips put right, letters that the numbers leave out, numbers without a value, and words that rest on a number met once with nothing outside to support it (`°`). Endings, elisions and doubled letters completed by the reader (`‹ ›`) are not holes, because the code has one number for all forms of a word and spells by sound. The contributor counts 1,132 of 1,303 (his count of four words differs) and, with the `°` words, 1,195 of 1,303.

## The key

`key.tsv`: 549 numbers. 323 met twice or more, 66 met once with support from outside, 67 met once by the sense, 60 guesses, 9 stops or fillers, 24 without a value. The numbers are in no order. Common words have several (*de*: 61, 134, 234, 334, 530).

## How the key was found (by the contributor)

D'Affry wrote to the foreign minister, Bernis, on the same days and often in the same words. Those letters stand in clear in the same registers. The end of passage 1 is word for word in No. 211 to Bernis, 26 July 1757 (inv. 5186, scan 267R); passage 6 is in No. 222, 19 August (scan 290). The contributor counts 558 words in runs of three or more. No letter was held back, so there is no blind test.

## What was checked here (30 December 2026, an AI agent)

- `docs/_validate.py`: underdetermined. The reading scores far above 200 random keys (-2.17 a letter against -2.77 for the best), but
  a search on shuffled numbers scores the same (-2.16): with 465 different numbers the test cannot decide. The evidence is the clear letters.
- `decode.py`: the key gives the printed decryption for all 1,994 numbers. `docs/_replay.py`: every difference in the reading is marked.
- Scans (service.archief.nl): all numbers of passages 1, 2, 9, 10 and 12 compared; they agree with the copy (569 numbers).
- The clear letter to Bernis of 26 July 1757 was read on the scan (267R). It has the words that the contributor quotes, with *contre* where the sense wants *entre*.
- **Not checked:** passages 3-8 and 11 on the scans, the other clear letters, the archives in Fribourg and London. No person has checked the copy.

## Transcription doubts

- 531 (passage 9, lines 1 and 4) - read: 531; checked: image, decode, independent transcription (the contributor's second copy has 631); the figure looks like the 5 of other numbers, and 531 is *ennemis*
- 737 (passage 4, line 28) - read: struck out; checked: image (by the contributor, not in the review), decode; left out
- 827 for 817, 807 for 817, 347 for 342, 495 for 496, 336 for 338, 713 for 773, 262 for 362, 821 for 825 (eight places) - read: as written; checked: image (by the contributor, not in the review), decode; slips of the clerk or of d'Affry's office, the words are holes

## Remaining gaps

- 60 guessed values and 24 numbers without one - blocker: no-key-material
- 67 numbers met once and resting on the sense: d'Affry's drafts in Fribourg (Archives de l'État, Affry (de Boccard)) would settle them - blocker: needs-physical-access
- British Library, Egerton MS 3449-3451 (d'Affry's letters intercepted in London), not seen - blocker: needs-physical-access
- more clear letters of the same weeks in inv. 5186-5187, to be matched with passages 7, 9 and 11 - blocker: workable

## Escalation

- [x] siblings: affry1757 and affry1757c use other codes. By the contributor there is no other letter in this code in inv. 5177-5203. Catalogue 10952 (Clermont to d'Affry, 19 February 1758) and 10953 (Contades, 2 December 1758) may be in it; no images.
- [x] clear-pages: the clear letters of the same days gave the key.
- [x] known-keys: d'Affry's code with the court does not fit (1191 is *sieur* there, *ré* here).
- [x] print: De Leeuw (2000) and Bussemaker (1906) treat the letters to the ministers only (contributor).
- [ ] retry: the passages with most holes against all clear letters of the same week.

## Files

`transcription.txt`, `key.tsv`, `decode.py`, `decryption.txt`, `reading.md`, `translation_en.md`, `replay.py`, `validation.tsv`, `profile.json`.
