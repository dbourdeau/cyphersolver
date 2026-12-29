# figaro1892geo: The notices of Géo in Le Figaro, 1892-1894 (page-and-word dictionary code)

Status: **read in part, open avenues** (481 of 555 code words = 86.7%, over 49 of 51 notices; 2 notices are decoded, not read, and left out).
Key state: partial (293 sure words, 25 doubtful).

Catalogue 5975-5998, 6066-6076, 6078-6086, 6093, 6113, 6175, 7214, 7215. 27 January and 16 November 1893 are not in the catalogue.
Key, reading and translation by Tarruck Wheeler with Claude (issue #4792, 28 December 2026, CC BY 4.0). Method: key recovered from ciphertext-only.

[Print](transcription.txt) · [key](key.tsv) · [straight output of the key](decryption.txt) · [French](reading.md) · [English](translation.md) · [check](check.py)

## The notices

51 notices, 27 November 1892 to 19 July 1894, one writer, who signs Géo, in the personal notices of Le Figaro. Didier Müller cropped and indexed them and lists them as not deciphered. The scans are linked in the table, not copied.

## The code

Page and word number (page,word) in an alphabetical French dictionary of about 391 pages, not identified; from 17 February 1893 facing pages change places. Mixed with shortened clear French. The key gives the basic form of a word; the endings are supplied from the grammar.

## Evidence

- **Order.** All 318 words of the key stand in alphabetical order by page and word (check.py: no break). The order was used to choose the words, so this shows that the key is consistent, not that every word is right.
- **Change of pages.** From 17 February 1893 an odd page is written for the even page before it, and an even page for the odd page after it. The numbers alone show it: of 237 different numbers used after the change, 63 are earlier numbers with the page swapped; 3 with the swap the other way; at best 36 with one shift for all pages (check.py).
- **Found before.** Daniel Navarro Leiva placed *aimer* and *attendre* on 11 December 2026 ([Book C](https://github.com/Dani-Navarr0/Ciphers/tree/main/Le%20Figaro%20Unsolved/Book%20C%20family)); the key agrees. His weaker proposals (libre, message, un, heure) are not kept; *rendez-vous* and *silence* are.
- **Reported by the contributor, not made again:** the page scale set with the early words and tried on 174 later numbers, against 588 wrong positions of the dictionary.

## How sure the words are

197 of the 293 sure words stand only once. Such a word was chosen by the sense from a short stretch of the alphabet, and a close neighbour could be right. A copy of the dictionary would settle them. Doubtful words count as holes.

## Count

All 51 notices: 592 code words, 496 sure, 27 doubtful, 69 open. A notice is called read when at most 2 of its code words are holes and at least 80% are sure. All notices have fewer than 40 code words (short-text floor).

| notice | catalogue | code words | sure | doubtful | open | share | state |
|---|---|---|---|---|---|---|---|
| [27 November 1892](https://www.apprendre-en-ligne.net/crypto/Figaro/1892/18921127.jpg) | 6066 | 22 | 10 | 0 | 12 | 45.5% | decoded, not read |
| [29 November 1892](https://www.apprendre-en-ligne.net/crypto/Figaro/1892/18921129.jpg) | 6067 | 7 | 5 | 0 | 2 | 71.4% | read in part |
| [30 November 1892](https://www.apprendre-en-ligne.net/crypto/Figaro/1892/18921130.jpg) | 6068 | 7 | 6 | 0 | 1 | 85.7% | read |
| [2 December 1892](https://www.apprendre-en-ligne.net/crypto/Figaro/1892/18921202.jpg) | 6069 | 13 | 10 | 0 | 3 | 76.9% | read in part |
| [3 December 1892](https://www.apprendre-en-ligne.net/crypto/Figaro/1892/18921203.jpg) | 7214 | 3 | 3 | 0 | 0 | 100.0% | read |
| [7 December 1892](https://www.apprendre-en-ligne.net/crypto/Figaro/1892/18921207.jpg) | 6070 | 20 | 14 | 2 | 4 | 70.0% | read in part |
| [10 December 1892](https://www.apprendre-en-ligne.net/crypto/Figaro/1892/18921210.jpg) | 6071 | 7 | 7 | 0 | 0 | 100.0% | read |
| [13 December 1892](https://www.apprendre-en-ligne.net/crypto/Figaro/1892/18921213.jpg) | 6072 | 14 | 9 | 1 | 4 | 64.3% | read in part |
| [15 December 1892](https://www.apprendre-en-ligne.net/crypto/Figaro/1892/18921215.jpg) | 6073 | 5 | 5 | 0 | 0 | 100.0% | read |
| [16 December 1892](https://www.apprendre-en-ligne.net/crypto/Figaro/1892/18921216.jpg) | 6074 | 6 | 4 | 2 | 0 | 66.7% | read in part |
| [18 December 1892](https://www.apprendre-en-ligne.net/crypto/Figaro/1892/18921218.jpg) | 6075 | 6 | 5 | 1 | 0 | 83.3% | read |
| [30 December 1892](https://www.apprendre-en-ligne.net/crypto/Figaro/1892/18921230.jpg) | 6076 | 24 | 16 | 1 | 7 | 66.7% | read in part |
| [6 January 1893](https://www.apprendre-en-ligne.net/crypto/Figaro/1893/18930106.jpg) | 5975 | 12 | 11 | 1 | 0 | 91.7% | read |
| [7 January 1893](https://www.apprendre-en-ligne.net/crypto/Figaro/1893/18930107.jpg) | 5976 | 12 | 10 | 1 | 1 | 83.3% | read |
| [10 January 1893](https://www.apprendre-en-ligne.net/crypto/Figaro/1893/18930110.jpg) | 5977 | 22 | 18 | 1 | 3 | 81.8% | read in part |
| [12 January 1893](https://www.apprendre-en-ligne.net/crypto/Figaro/1893/18930112.jpg) | 5978 | 30 | 28 | 0 | 2 | 93.3% | read |
| [22 January 1893](https://www.apprendre-en-ligne.net/crypto/Figaro/1893/18930122.jpg) | 5979 | 7 | 6 | 1 | 0 | 85.7% | read |
| [27 January 1893](https://www.apprendre-en-ligne.net/crypto/Figaro/1893/18930127.jpg) | none | 1 | 1 | 0 | 0 | 100.0% | read |
| [12 February 1893](https://www.apprendre-en-ligne.net/crypto/Figaro/1893/18930212.jpg) | 5980 | 28 | 28 | 0 | 0 | 100.0% | read |
| [13 February 1893](https://www.apprendre-en-ligne.net/crypto/Figaro/1893/18930213.jpg) | 5981 | 19 | 17 | 1 | 1 | 89.5% | read |
| [17 February 1893](https://www.apprendre-en-ligne.net/crypto/Figaro/1893/18930217.jpg) | 5982 | 19 | 18 | 1 | 0 | 94.7% | read |
| [19 February 1893](https://www.apprendre-en-ligne.net/crypto/Figaro/1893/18930219.jpg) | 5983 | 18 | 16 | 0 | 2 | 88.9% | read |
| [26 February 1893](https://www.apprendre-en-ligne.net/crypto/Figaro/1893/18930226.jpg) | 5984 | 21 | 17 | 1 | 3 | 81.0% | read in part |
| [5 March 1893](https://www.apprendre-en-ligne.net/crypto/Figaro/1893/18930305.jpg) | 5985 | 23 | 22 | 0 | 1 | 95.7% | read |
| [6 March 1893](https://www.apprendre-en-ligne.net/crypto/Figaro/1893/18930306.jpg) | 5986 | 15 | 13 | 1 | 1 | 86.7% | read |
| [8 March 1893](https://www.apprendre-en-ligne.net/crypto/Figaro/1893/18930308.jpg) | 5987 | 7 | 5 | 0 | 2 | 71.4% | read in part |
| [20 March 1893](https://www.apprendre-en-ligne.net/crypto/Figaro/1893/18930320.jpg) | 5988 | 13 | 13 | 0 | 0 | 100.0% | read |
| [1 April 1893](https://www.apprendre-en-ligne.net/crypto/Figaro/1893/18930401.jpg) | 7215 | 3 | 3 | 0 | 0 | 100.0% | read |
| [13 April 1893](https://www.apprendre-en-ligne.net/crypto/Figaro/1893/18930413.jpg) | 5989 | 15 | 5 | 4 | 6 | 33.3% | decoded, not read |
| [25 April 1893](https://www.apprendre-en-ligne.net/crypto/Figaro/1893/18930425.jpg) | 5990 | 7 | 7 | 0 | 0 | 100.0% | read |
| [4 May 1893](https://www.apprendre-en-ligne.net/crypto/Figaro/1893/18930504.jpg) | 5991 | 20 | 19 | 0 | 1 | 95.0% | read |
| [7 May 1893](https://www.apprendre-en-ligne.net/crypto/Figaro/1893/18930507.jpg) | 6078 | 6 | 6 | 0 | 0 | 100.0% | read |
| [14 May 1893](https://www.apprendre-en-ligne.net/crypto/Figaro/1893/18930514.jpg) | 5992 | 7 | 7 | 0 | 0 | 100.0% | read |
| [20 May 1893](https://www.apprendre-en-ligne.net/crypto/Figaro/1893/18930520.jpg) | 5993 | 7 | 7 | 0 | 0 | 100.0% | read |
| [22 May 1893](https://www.apprendre-en-ligne.net/crypto/Figaro/1893/18930522.jpg) | 5994 | 8 | 8 | 0 | 0 | 100.0% | read |
| [28 May 1893](https://www.apprendre-en-ligne.net/crypto/Figaro/1893/18930528.jpg) | 5995 | 7 | 5 | 0 | 2 | 71.4% | read in part |
| [1 June 1893](https://www.apprendre-en-ligne.net/crypto/Figaro/1893/18930601.jpg) | 5996 | 12 | 8 | 2 | 2 | 66.7% | read in part |
| [4 June 1893](https://www.apprendre-en-ligne.net/crypto/Figaro/1893/18930604.jpg) | 6079 | 6 | 6 | 0 | 0 | 100.0% | read |
| [11 June 1893](https://www.apprendre-en-ligne.net/crypto/Figaro/1893/18930611.jpg) | 6080 | 7 | 7 | 0 | 0 | 100.0% | read |
| [16 June 1893](https://www.apprendre-en-ligne.net/crypto/Figaro/1893/18930616.jpg) | 5997 | 16 | 15 | 0 | 1 | 93.8% | read |
| [22 June 1893](https://www.apprendre-en-ligne.net/crypto/Figaro/1893/18930622.jpg) | 6081 | 6 | 4 | 1 | 1 | 66.7% | read in part |
| [25 June 1893](https://www.apprendre-en-ligne.net/crypto/Figaro/1893/18930625.jpg) | 6082 | 7 | 6 | 0 | 1 | 85.7% | read |
| [6 July 1893](https://www.apprendre-en-ligne.net/crypto/Figaro/1893/18930706.jpg) | 6083 | 6 | 5 | 0 | 1 | 83.3% | read |
| [9 July 1893](https://www.apprendre-en-ligne.net/crypto/Figaro/1893/18930709.jpg) | 6084 | 6 | 4 | 0 | 2 | 66.7% | read in part |
| [16 July 1893](https://www.apprendre-en-ligne.net/crypto/Figaro/1893/18930716.jpg) | 5998 | 15 | 13 | 2 | 0 | 86.7% | read |
| [21 July 1893](https://www.apprendre-en-ligne.net/crypto/Figaro/1893/18930721.jpg) | 6085 | 6 | 5 | 0 | 1 | 83.3% | read |
| [25 July 1893](https://www.apprendre-en-ligne.net/crypto/Figaro/1893/18930725.jpg) | 6086 | 6 | 6 | 0 | 0 | 100.0% | read |
| [16 November 1893](https://www.apprendre-en-ligne.net/crypto/Figaro/1893/18931116.jpg) | none | 10 | 6 | 3 | 1 | 60.0% | read in part |
| [28 December 1893](https://www.apprendre-en-ligne.net/crypto/Figaro/1893/18931228.jpg) | 6093 | 10 | 10 | 0 | 0 | 100.0% | read |
| [11 January 1894](https://www.apprendre-en-ligne.net/crypto/Figaro/1894/18940111.jpg) | 6113 | 9 | 9 | 0 | 0 | 100.0% | read |
| [19 July 1894](https://www.apprendre-en-ligne.net/crypto/Figaro/1894/18940719-M.jpg) | 6175 | 9 | 8 | 0 | 1 | 88.9% | read |

## What was checked in the review

- The key was run over the print by script; it gives the contributor's output for every notice.
- Every number was compared by script with the separate copy of Daniel Navarro Leiva: no difference.
- Seven notices (7 December 1892, 27 January 1893, 12 February 1893, 5 March 1893, 16 June 1893, 16 November 1893, 19 July 1894; 107 code words) were compared with Müller's crops by an AI agent: no difference.
- No person has checked the numbers or the reading.

## Transcription doubts

- none marked in the numbers: the seven notices compared show no difference.

## Remaining gaps

- 69 code words without a value - blocker: workable; most stand once, and the dictionary would give them
- 27 doubtful words - blocker: workable; same

## Escalation

- [x] siblings: all notices with page,word numbers of 1892 to 1894 in Navarro Leiva’s list and in the catalogue are here; his Books A and B are other books.
- [x] clear-pages: none known; the notices are the only source.
- [x] known-keys: no dictionary with this page count is among the keys here; Navarro Leiva found that Larousse 1883 and Bescherelle 1864 do not fit.
- [x] print: Müller's index and Navarro Leiva's repository give no reading of these notices (28 December 2026).
- [ ] key-rebuild: find the dictionary.
- [ ] retry: the open words, with the dictionary.

## Open avenues

- The dictionary is not identified. In it aimer is word 51 on page 11, attendre word 11 on page 29, impossible word 3 on page 195, merci word 22 on page 234, voiture word 8 on page 389.
- A second reader of French for the words that stand once.

## Credit

Tarruck Wheeler with Claude (Anthropic): key, reading, translation. Daniel Navarro Leiva: the system (one alphabetical dictionary) and the first words. Didier Müller: the crops and the index. Files and counts: the review (AI agent).
