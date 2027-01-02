# No. 157/ch, Kyiv, 13 February 1922 (lead 9598)

Status: read (32 of 36 words; "read in part" under the bar before 1 Jan 2027).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## Document
Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.657, part 1, PDF p. 126, lower half: Radio 157/ch, Lwów intercept 690, sent 14 February 1922, 43 groups announced (41 on the sheet with the address). Typescript, no gloss. Scan: `I_301_8_657_1.pdf` of wbh.wp.mil.pl, read in the Wayback Machine copy of 3 July 2020. No image is included.

## Key
The **Series G** grid published by Craig Vander Galien in `seriesg1922`, applied without change (`scripts/decode.py`). The transcription and the word division are what this folder adds.

The address is in another code, of four digits. Four of its six groups have a value in the period gloss on no. 235/ch (part 2, PDF p. 21): 7110 корп, 1411 перв, 7115 кон, 2412 наго. 7116 and 6116 have none there.

## Count
36 words (number groups of the address without a value count as one word each): **32 sure, 2 probable, 2 not read** = 88.9 %.
- [?повторить]: the sheet has 459356 (ри-мь), which gives *повторимь*; 459536 would give *повторить*. The figure on the typescript is clear, so the slip is older than the copy.
- [?т] after "нр два": a stray letter, or the start of a number broken off.

## Leads around it
- **9597 (no. 235/ch) is already solved.** Part 2, PDF p. 21 has a second reception of it with a full Russian gloss, address included, and a Polish translation; pp. 22-23 have two more copies, partly glossed. PDF p. 125 of part 1 is not part of 235/ch: it belongs to no. 88/ch.
- 9596 (no. 88/ch) is glossed almost throughout in part 2, pp. 38, 40 and 41.
- 9595 (radio 26) seems to be the glossed message of part 2, p. 55 (seen at overview size only).

## A test made first
Before the published grid was noticed, 237 values were taken from the glosses on sister radios, hashed, and applied once to 235/ch and 157/ch (`frozen/`, protocol in French). For 157/ch: 40 of 53 codes covered; trigram score -2.317, best of 200 permuted tables -3.182, z = 7.1. For both: 230 codes, z = 13.7. 228 of the 237 values agree with the grid; the others are slips in the glosses or in reading them.
The pages had been seen before, and the hashes have no outside time stamp: not a held-out test under PR #1014. The Russian corpus is not included, so the script does not run from this folder.
On 235/ch the reading was made before its gloss was found, and agrees with it.

## Prior work (searched 22 December 2026)
- Part 2 of the file, all 140 pages at overview size: no copy of 157/ch seen. Other parts and other files were not searched, so a period reading may exist.
- `research/leads.json`: 9598 only. DECODE public list (10,106 rows): nothing from this archive. Cryptiana (index, unsolved page): nothing. HCPortal AI register (2,184 entries): nothing.

## Transcription doubts
- `459356` (six-digit line, group 17) - read: ри-мь; checked: image, decode; the typed figure is clear, 459536 would give *повторить*; kept as typed, the word is marked probable.
- `т` after "нр два" - read: т; checked: image, decode; a stray letter or a number broken off; marked probable.

## Write-up
Written up on 1 Jan 2027 as a section of the Series G page, `docs/seriesg1922.html#kyiv157`.

## Remaining gaps
- 7116 and 6116 in the address - blocker: open-codes.
- The two probable words - blocker: illegible (reception errors).
- One AI reader; no person has checked the figures or the reading.
