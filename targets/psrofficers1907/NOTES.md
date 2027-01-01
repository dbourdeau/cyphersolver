# psrofficers1907: Two leaves of officers' links, Socialist Revolutionary Party, about 1907

Status: **read in part**
Key state: recovered
Method: key recovered from ciphertext-only.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Catalogue: 11848. Two leaves of squared paper: towns, units and surnames of officers, with two short remarks half in clear. IISG, Amsterdam, Partija Socialistov-Revoljucionerov Archives, ARCH01038, [inv. 743](https://hdl.handle.net/10622/ARCH01038.743), images 91, 90 and 89 in this order. The year is inferred from dated papers of the folder. [psrnotebook1907](../psrnotebook1907/NOTES.md) and [psrarmylist1907](../psrarmylist1907/NOTES.md) come from the same folder and use another book.

- Image 91, IISG, Amsterdam, ARCH01038, inv. 743, image 91: 19 of 23 cipher words, read in part
- Image 90, IISG, Amsterdam, ARCH01038, inv. 743, image 90: 20 of 20 cipher words, read
- Image 89, IISG, Amsterdam, ARCH01038, inv. 743, image 89: 20 of 21 cipher words, read

59 of 64 cipher words (92.2%), 448 signs. A number that is one digit off counts as a hole: on a printed page a wanted letter is one digit away from an average number in 56 of 100 cases, so that would show little.

## The key

`key.tsv`: page 166 of N. A. Morozov, *Откровеніе въ грозѣ и бурѣ*, 2nd edition, 1907, line by line. a/b is letter b of line a. The first number of image 91, 99/67, names the page (99 + 67 = 166), as in the notebook. ф is written with ѳ. A dash stands for each letter left out at the end of a word.

## The holes

Офи[ц]еры, Е[н]укидзе, Воронежскі[й] and [Г]урьев have a number that gives another letter; Карас[е]в lacks one. *Шингарев* and *Одесса* rest on the third look of the contributor's agents against both older copies; with the older numbers it is 57 of 64.

## Checked in the review (31 December 2026)

All 448 numbers were looked up on the typed key page: 44 of 44 lines give the contributor's output. Five of the 64 words have a wrong or a missing letter, so 59. `python decode.py` applies `key.tsv` to `transcription.txt`; `docs/_replay.py` compares the result with the reading.

Not checked: the scans of the leaves (the server could not be reached), the scan of page 166, the officers' list of 1908 and the life of Krakovetsky. Not checked in any item of this author: the time stamps and seals, the solver runs, and whether the second copies were blind. No person has checked the signs or the reading.

## Transcription doubts

- 25/15 (image 91, Шингарев) and 7/6 (image 89, Одесса) - read: as given; checked: image (contributor), decode; evidence: both older copies had 25/13 and 7/8
- "Eastern Academy" (image 89) - read: as given; checked: image (contributor), decode; evidence: that the Oriental Institute at Vladivostok is meant is a guess

## Remaining gaps

- five words with a slip - blocker: illegible; slips of the writer; the numbers stand so on the scan

## Escalation

- [x] siblings: the notebook and the army list of the same folder, another book
- [n/a] clear-pages: two remarks half in clear, used
- [x] known-keys: the pages of the notebook's book do not fit
- [x] print: the key page found
- [x] key-rebuild: done
- [x] retry: every number was looked up again in the review

## Credit

Jacob Houtrouw (writing as Jake Tschakka), with an AI agent: transcription, key page, reading and translation. Issue [#5779](https://github.com/dbourdeau/cyphersolver/issues/5779), CC BY 4.0.
