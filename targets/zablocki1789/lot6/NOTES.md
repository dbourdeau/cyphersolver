# Lot 6: Zabłocki, Berlin, January–February 1782 (ZbPop 19), Nos 3–11

**Status: decoded, not read.** One AI reader made the transcription, the readings and the translation. There is no blind second copy, and no person has checked anything. No share of words read is given.

* Source: AGAD Warszawa, Zbiór Popielów 19, scans 8–31 (`scan-links.tsv`; scans 19 and 31 hold no cipher of these despatches). Catalogue 423. Bernard Zabłocki, Berlin, to a minister addressed as "Monseigneur" and "Votre Excellence", 15 January to 23 February 1782.
* Images are linked, not included. Their reuse terms were not confirmed.
* Contributed in issue #4493 by Krzysztof Atlasiewicz, with Claude (Anthropic). Text, transcriptions, readings, translations and added values CC BY 4.0; `decode.py` and `key_test.py` MIT.

## The key
Not ours. It is key B v4, `../lot4/key/key_B_v4.tsv` (Malcolm McBratney's key B, completed by Brice Dudout), used unchanged. New here: it was already in use in January 1782. Values added from context are kept apart:

* `added-values-no3-8.tsv`: 66 values (41 A, 25 B), punctuation included, as sent in the issue, less 1094 = de (withdrawn, see Corrections).
* `added-values-no9-11.tsv`: 42 more values from Nos 9–11 (13 A, 27 B, 2 C).

A = two or more contexts or a place in a number or weekday sequence, B = one context, C = guess. `decode.py` marks added values with `*`.

## Test
French letter 4-grams across group junctions, S and P values of key B v4 only (no added value), against 1,000 shuffled keys. French model: `../lot4/CLEAR_TRAINING.txt`. Not pre-registered, not in the `tools/holdout` format.

| Piece | Date | Scans | Groups | With an S/P value | z | Rank |
|---|---|---|---|---|---|---|
| No 3 | 15 Jan. | 8–9 | 535 | 415 | 14.4 | 1/1001 |
| No 4 | 19 Jan. | 10–12 | 627 | 501 | 12.5 | 1/1001 |
| No 5 | 22 Jan. | 12–14 | 708 | 568 | 15.7 | 1/1001 |
| No 6 | 26 Jan. | 14–15 | 388 | 319 | 11.9 | 1/1001 |
| No 7 | 2 Feb. | 16–18 | 1076 | 875 | 17.7 | 1/1001 |
| No 8, scan 22 | 9 Feb. | 22 | 590 | 470 | 12.3 | 1/1001 |
| No 8, scans 21 and 23 | 9 Feb. | 21, 23 | 539 | 432 | 13.6 | 1/1001 |
| No 9 | 16 Feb. | 24–26 | 943 | 754 | 14.4 | 1/1001 |
| No 10 | 19 Feb. | 27–28 | 319 | 253 | 11.1 | 1/1001 |
| No 11 | 23 Feb. | 29–30 | 548 | 448 | 14.1 | 1/1001 |

In total 5,035 of 6,273 groups (80.3 %). Control: key v8, the later code, on No 8, scan 22: z = 0.5, rank 321/1001. (A comment in the issue gave 753 for No 9; the count of the file here is 754.)

## Outside checks
Support for names and events, not for the wording.

* **Roberjot.** No 9 has Ro-ber-jo-t in cipher and, a few lines below, "L'Exdirecteur Roberjot de la Société maritime" in ordinary script. It supports the same name in No 4.
* **3735 = Dantzig** (No 11). Inferred from the context, then found in *Politische Correspondenz* 46, [p. 478, n. 1](https://friedrich.uni-trier.de/dfgViewer/385_af2744/385_af2744-46/385_af2744-46__0486_478.jpg): on 13 February 1782 the king lets Buchholtz put off "die Reise nach Danzig" until spring.
* **18 February** (No 11). The king saw the Russian minister bound for The Hague on "lundi dernier". Same volume, [p. 500](https://friedrich.uni-trier.de/dfgViewer/385_af2744/385_af2744-46/385_af2744-46__0508_500.jpg), letter of 19 February: "Je lui ai parlé hier" (Markof).
* **Numbers and weekdays.** Small numbers are code minus 114: No 10 cites the letter "du 130", the 16th, the date of No 9. 113 = samedi: "aujourd'hui 113" in No 11, and 23 February 1782 was a Saturday.
* **Scan.** In the PR review of 29 December 2026 an AI agent compared the first page of No 10 (scan 27, 8 lines, 105 groups) with the image: no difference.

## Where the text disagrees with other sources
* No 11: the king in danger of death on 16–17 February. On 17 February he wrote "Ma goutte est passée" (same volume, [p. 497](https://friedrich.uni-trier.de/dfgViewer/385_af2744/385_af2744-46/385_af2744-46__0505_497.jpg)).
* No 9 has Dörnberg gone to Bavaria; No 10 corrects this itself.
* The points on Nos 4, 5, 7 and 8 are in the issue, under "Limits".

## Corrections (29 December 2026, from lot 7)
* Three small letters that the transcription had missed, found by the author in lot 7 and seen on scans 9 and 22 by an AI agent for the maintainers: `s09L08` (No 3) 1094_d and 1082_d, `s22R03` (No 8) 1094_d. The added value 1094 = de is withdrawn: the key has 1094_d = de and 1082_d = de. Decryptions, counts and the test of these two pieces were made again. The French texts do not change.
* `../lot7/added-values-no1-66.tsv` replaces the two value files here for later work. It changes 1214 (gouvern), 1214_c (gou) and 1089_c (dep), and lets some sums in Nos 3 to 5 be read; see `../lot7/NOTES.md`.

## Remaining gaps
* About a fifth of the groups have no S or P value in key B. Most sums of money are unread.
* 727_b = ca and 1082_c = dec do not fit together in "décadence" (No 10). "inutile" in No 10 is written in-u-tend-le.
* In the French texts not every supplied ending is marked. `decryptions/` is the unedited output of the key with the added values.
* Passages in ordinary script are transcribed for Nos 9–11 only.
* Nos 1–2 and everything from No 12 on are not covered. No Warsaw clear copy was searched for, and Kucharski (2000) was not consulted.

## Files
`transcriptions/` and `decryptions/` (one file per piece), `texts-french-*.md`, `texts-english-*.md`, the two value files, `scan-links.tsv`, `decode.py`, `key_test.py`. From this folder:

    python3 -I decode.py ../lot4/key/key_B_v4.tsv transcriptions/no9.txt added-values-no3-8.tsv added-values-no9-11.tsv
    python3 -I key_test.py ../lot4/key/key_B_v4.tsv transcriptions/no9.txt ../lot4/CLEAR_TRAINING.txt 1000

For Nos 3–8 only the first value file was used. In a transcription `s24R01` is scan 24, right page, line 1; `_a` is a small letter under the group; `?` marks a doubtful group.
