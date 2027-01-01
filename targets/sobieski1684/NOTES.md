# King John III Sobieski to Queen Marie-Casimire: numbers in letters of 1683 and 1684 (catalogue 13088)

Status: in progress. The two passages of 4 September 1684 give *le marechal* and *starostine*, chosen by the sense. The passages of 1683 are not read.

Class since 1 Jan 2027: **decoded, not read (under 40% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## Documents

Printed letters; the originals were not seen. Helcel, *Listy Jana Sobieskiego* (1860), nos. 159, 166 and 172 ([Internet Archive](https://archive.org/details/listyjanasobiesk00johnuoft)); *Acta historica* VI (1883), nos. 276 and 318; Raczyński (1823). The three editions agree in the numbers (contributor). The numbers of 1683 and 1684 agree with the text of Helcel’s edition on the Internet Archive (compared in the review as machine-read text, not on the page image).

| date | numbers | state |
|---|---|---|
| 15 October 1683 | 3 (134, 138, 139) | names, not known |
| 19 November 1683 | 22 | 9 have a value, no words |
| 4 September 1684 | 12 and 10 | *le marechal*, *starostine* |

## Key

Numbers from 12 to 86 stand for letters, numbers above 130 for persons (`key.tsv`). 9 of the 18 values occur once.

- 97 and 100 are taken as empty. With *le mareschal* only one number is empty: 29 s, 74 c, 97 h. Both fit.
- This project read the two words on 23 December 2026 (`research/hunt_2026-12-23/print_runs/held.json`).
- The same key stands behind November 1683: 16 38 (*st*) and 14 82 (*em*) come back there.
- `targets/sobieski1675` uses another cipher.

## The passage of 19 November 1683

This project’s note tried “honnestement s’en eloigner du monde”. Vincent Johansson tested it (issue #4769). With the values it needs, the start gives no French and one number would need two values. The attempt is withdrawn.

In the letter of 15 October the King says that he has sent the cipher by d’Aleyrac, and complains of 134, 138 and 139. So 134 and 139 at the start of the November passage are persons (contributor).

`python decode.py` writes `decryption.txt`. A dash is an empty number; a number in braces has no value.

## Remaining gaps

- the passage of 19 November 1683 - blocker: too-short; 22 numbers, 9 with a value; the values from 1684 give no words
- 134, 138, 139 - blocker: no-key-material; names of persons; no list survives
- marechal, starostine - blocker: workable; chosen by the sense of the sentence; half of the values occur once. Kukulski’s edition and the original letters have not been seen

## Escalation

- [x] siblings - the passage of 15 October 1683 found by the contributor
- [x] clear-pages - none in the editions
- [x] known-keys - the cipher of 1675 is another one
- [ ] print - Kukulski’s edition not seen
- [x] key-rebuild - searched by the contributor for the four numbers that repeat; no clean result
- [ ] retry - the original letters

## Credit

Vincent Johansson, with Google Gemini (issue #4769, MIT licence): comparison of the editions, the passage of October 1683, the test of the November draft. This project: find and the two words of 1684. No person has checked the reading.
