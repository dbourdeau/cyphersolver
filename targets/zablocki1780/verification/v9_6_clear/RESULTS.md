# Keys v8 and v9.6 against clear copies (26 Dec 2026)

AI-checked; no person has checked this by hand. Work by Claude Opus 5.6 for Malcolm McBratney.

**Result: key v8 is the better key. On sure and probable values, key v9.6 matches fewer groups in all 47 despatches tested, of 1789
to 1793; with tentative values too, in 46 of the 47.**
This corrects our own release of v9.6. No text is newly deciphered here.

Credit: Brice Dudout found and transcribed the Warsaw clear copies of the sixteen despatches of 1789 and wrote the comparison
rule used here (`targets/zablocki1789/verification/clear423/`, `RULE_16.md`). His result for v8 is reproduced group for group.

## How

- Script: `check_v9_6_clear.py`, written afresh from `RULE_16.md`. Exact lookup, one alignment in order, groups matched over
  all scored groups, one despatch at a time. Stops are left out; doubtful groups count as misses.
- S+P: sure and probable values only (the rule's own line). S+P+T adds the tentative values. v9.6 moved 22 codes from
  S or P to T, so S+P partly measures labels. S+P+T measures mostly the values.
- Codes 3018 and 485: the text that stands in the clear copy between the two neighbouring groups, when both neighbours match on
  a value and status that are the same in the two keys. "Other" includes places where nothing stands between.
- Not blind and not held out for this purpose: the texts and the v8 results were public and seen first. No shuffle controls were run in this script.
- As far as our records show, sets A and B did not train v8. Set C did (v9.6 keeps that evidence), so its high figures are not a test.

Command, from the repository root: `python3 -I targets/zablocki1780/verification/v9_6_clear/check_v9_6_clear.py targets OUTDIR`

## A. Sixteen despatches of 1789 (Dudout)

| No | date | groups | v8 S+P | v9.6 S+P | v8 S+P+T | v9.6 S+P+T | 3018: s or es / et / other | 485: ni / ne / other |
|---|---|---|---|---|---|---|---|---|
| 48 | 1789 | 331 | 265 = 80.1% | 241 = 72.8% | 274 = 82.8% | 272 = 82.2% | - | 1 / 0 / 0 |
| 50 | 1789 | 361 | 292 = 80.9% | 263 = 72.9% | 304 = 84.2% | 303 = 83.9% | - | - |
| 51 | 1789 | 1430 | 1218 = 85.2% | 1104 = 77.2% | 1243 = 86.9% | 1221 = 85.4% | 8 / 0 / 4 | 2 / 0 / 0 |
| 52 | 1789 | 1131 | 952 = 84.2% | 853 = 75.4% | 979 = 86.6% | 965 = 85.3% | 2 / 0 / 0 | 2 / 0 / 0 |
| 53 | 1789 | 653 | 551 = 84.4% | 509 = 77.9% | 554 = 84.8% | 550 = 84.2% | 2 / 0 / 0 | 2 / 0 / 0 |
| 54 | 1789 | 1563 | 1285 = 82.2% | 1155 = 73.9% | 1330 = 85.1% | 1313 = 84.0% | 8 / 0 / 1 | 1 / 0 / 0 |
| 55 | 1789 | 1012 | 869 = 85.9% | 774 = 76.5% | 878 = 86.8% | 857 = 84.7% | 6 / 0 / 2 | 6 / 0 / 0 |
| 56 | 1789 | 1414 | 1188 = 84.0% | 1085 = 76.7% | 1220 = 86.3% | 1214 = 85.9% | 3 / 0 / 0 | 2 / 0 / 0 |
| 57 | 1789 | 1019 | 860 = 84.4% | 771 = 75.7% | 878 = 86.2% | 867 = 85.1% | 3 / 0 / 0 | 2 / 0 / 0 |
| 58 | 1789 | 416 | 358 = 86.1% | 320 = 76.9% | 363 = 87.3% | 357 = 85.8% | 2 / 0 / 0 | 3 / 0 / 0 |
| 59 | 1789 | 687 | 598 = 87.0% | 541 = 78.7% | 611 = 88.9% | 606 = 88.2% | 1 / 0 / 0 | 2 / 0 / 0 |
| 60 | 1789 | 870 | 749 = 86.1% | 683 = 78.5% | 762 = 87.6% | 750 = 86.2% | 3 / 0 / 0 | 8 / 0 / 1 |
| 61 | 1789 | 560 | 481 = 85.9% | 430 = 76.8% | 488 = 87.1% | 476 = 85.0% | 3 / 0 / 0 | 4 / 0 / 0 |
| 62 | 1789 | 654 | 570 = 87.2% | 527 = 80.6% | 577 = 88.2% | 572 = 87.5% | - | 1 / 0 / 0 |
| 63 | 1789 | 1348 | 1158 = 85.9% | 1066 = 79.1% | 1185 = 87.9% | 1178 = 87.4% | 1 / 0 / 0 | 2 / 0 / 0 |
| 64 | 1789 | 637 | 544 = 85.4% | 511 = 80.2% | 551 = 86.5% | 542 = 85.1% | 3 / 0 / 0 | 1 / 0 / 0 |

## B. The 25 held-out despatches of tests H1, H2 and H3, June 1790 to October 1793

| No | date | groups | v8 S+P | v9.6 S+P | v8 S+P+T | v9.6 S+P+T | 3018: s or es / et / other | 485: ni / ne / other |
|---|---|---|---|---|---|---|---|---|
| 123 | 27 Jul 1790 | 724 | 645 = 89.1% | 613 = 84.7% | 658 = 90.9% | 650 = 89.8% | 1 / 0 / 0 | 2 / 0 / 0 |
| 178 | 12 Mar 1791 | 909 | 770 = 84.7% | 718 = 79.0% | 780 = 85.8% | 774 = 85.1% | 4 / 0 / 0 | 1 / 0 / 0 |
| 183 | 29 Mar 1791 | 535 | 454 = 84.9% | 416 = 77.8% | 463 = 86.5% | 459 = 85.8% | - | - |
| 240 | 3 Jan 1792 | 965 | 875 = 90.7% | 816 = 84.6% | 884 = 91.6% | 879 = 91.1% | 2 / 0 / 4 | - |
| 241 | 7 Jan 1792 | 521 | 463 = 88.9% | 417 = 80.0% | 469 = 90.0% | 459 = 88.1% | 3 / 0 / 2 | 3 / 0 / 0 |
| 312 | early 1793 | 500 | 343 = 68.6% | 321 = 64.2% | 350 = 70.0% | 349 = 69.8% | - | 1 / 0 / 0 |
| 113 | 15 Jun 1790 | 176 | 139 = 79.0% | 124 = 70.5% | 141 = 80.1% | 137 = 77.8% | 1 / 0 / 0 | - |
| 125 | 3 Aug 1790 | 488 | 385 = 78.9% | 341 = 69.9% | 396 = 81.1% | 385 = 78.9% | 7 / 0 / 1 | - |
| 196 | 12 May 1791 | 441 | 381 = 86.4% | 362 = 82.1% | 384 = 87.1% | 382 = 86.6% | 1 / 0 / 0 | - |
| 239 | 31 Dec 1791 | 195 | 176 = 90.3% | 166 = 85.1% | 177 = 90.8% | 175 = 89.7% | - | 2 / 0 / 0 |
| 243 | 14 Jan 1792 | 451 | 393 = 87.1% | 362 = 80.3% | 401 = 88.9% | 394 = 87.4% | 3 / 0 / 1 | 1 / 0 / 0 |
| 246 | 25 Jan 1792 | 1574 | 1441 = 91.6% | 1345 = 85.5% | 1457 = 92.6% | 1437 = 91.3% | 5 / 0 / 0 | 3 / 0 / 0 |
| 311 | 2 Mar 1793 | 409 | 353 = 86.3% | 327 = 80.0% | 358 = 87.5% | 356 = 87.0% | 2 / 0 / 0 | - |
| 316 | 23 Mar 1793 | 606 | 513 = 84.7% | 478 = 78.9% | 520 = 85.8% | 519 = 85.6% | 1 / 0 / 1 | - |
| 317 | 26 Mar 1793 | 477 | 381 = 79.9% | 352 = 73.8% | 388 = 81.3% | 390 = 81.8% | - | - |
| 318 | 30 Mar 1793 | 570 | 486 = 85.3% | 456 = 80.0% | 496 = 87.0% | 490 = 86.0% | 1 / 0 / 1 | 2 / 0 / 1 |
| 324 | 20 Apr 1793 | 1034 | 910 = 88.0% | 845 = 81.7% | 924 = 89.4% | 907 = 87.7% | 7 / 0 / 1 | - |
| 325 | 23 Apr 1793 | 532 | 389 = 73.1% | 361 = 67.9% | 394 = 74.1% | 386 = 72.6% | 3 / 0 / 1 | - |
| 328 | 18 May 1793 | 477 | 401 = 84.1% | 366 = 76.7% | 412 = 86.4% | 409 = 85.7% | 1 / 0 / 0 | 1 / 0 / 0 |
| 334 | 11 Jun 1793 | 653 | 373 = 57.1% | 353 = 54.1% | 380 = 58.2% | 379 = 58.0% | 1 / 0 / 0 | 1 / 0 / 0 |
| 337 | 2 Jul 1793 | 583 | 487 = 83.5% | 454 = 77.9% | 499 = 85.6% | 490 = 84.0% | 4 / 0 / 0 | 2 / 0 / 1 |
| 338 | 16 Jul 1793 | 304 | 240 = 78.9% | 222 = 73.0% | 243 = 79.9% | 241 = 79.3% | 0 / 0 / 1 | - |
| 339 | 24 Aug 1793 | 674 | 558 = 82.8% | 518 = 76.9% | 571 = 84.7% | 568 = 84.3% | 2 / 0 / 0 | - |
| 340 | Aug 1793 | 445 | 363 = 81.6% | 332 = 74.6% | 370 = 83.1% | 367 = 82.5% | 3 / 0 / 0 | 1 / 0 / 0 |
| 344 | 15 Oct 1793 | 578 | 491 = 84.9% | 448 = 77.5% | 502 = 86.9% | 495 = 85.6% | 1 / 0 / 0 | - |

No 334 is low for both keys because its clear copy stops partway. With v9.6, No 312 falls under the 65% line.

## C. Six despatches of 1792 with clear copies that were used to build v8

| No | date | groups | v8 S+P | v9.6 S+P | v8 S+P+T | v9.6 S+P+T | 3018: s or es / et / other | 485: ni / ne / other |
|---|---|---|---|---|---|---|---|---|
| 251 | 28 Feb 1792 | 548 | 491 = 89.6% | 460 = 83.9% | 508 = 92.7% | 504 = 92.0% | 2 / 0 / 0 | 1 / 0 / 0 |
| 253 | 17 Mar 1792 | 681 | 633 = 93.0% | 590 = 86.6% | 642 = 94.3% | 636 = 93.4% | 3 / 0 / 0 | 1 / 0 / 0 |
| 254 | 24 Mar 1792 | 345 | 319 = 92.5% | 295 = 85.5% | 323 = 93.6% | 321 = 93.0% | 1 / 0 / 0 | - |
| 256 | 7 Apr 1792 | 442 | 400 = 90.5% | 365 = 82.6% | 408 = 92.3% | 405 = 91.6% | 2 / 0 / 0 | - |
| 257 | 16 Apr 1792 | 559 | 511 = 91.4% | 479 = 85.7% | 519 = 92.8% | 516 = 92.3% | 0 / 0 / 1 | 2 / 0 / 0 |
| 301 | 29 Dec 1792 | 403 | 365 = 90.6% | 329 = 81.6% | 373 = 92.6% | 368 = 91.3% | - | 2 / 0 / 0 |

## What it says

- S+P: v9.6 is lower in 47 of 47 (16 + 25 + 6). S+P+T: lower in 46 of 47; No 317 gains two groups. Most of the S+P loss is the
  22 relabelled codes; the S+P+T loss is small, at most 22 groups in a despatch.
- **3018**: v8 has *-s*, v9.6 has *-et*. In 127 places with both neighbours matched, *et* stands there 0 times and *s* or *es* 106 times;
  most of the other 21 are longer endings in -s.
- **485**: v8 has *-ni*, v9.6 has *-ne*. In 68 such places, *ni* stands there 65 times, *ne* 0 times, other 3.
- The evidence column of v9.6 itself says the same: of 235 contexts for 3018, 200 are *s*, 24 *es* and none *et*; of 81 for 485,
  77 are *ni* and none *ne*. The two values were changed against their own evidence. We should have caught that before release.
- With 3018 and 485 put back, v9.6 scores about the same as v8 on S+P+T (`TABLE.tsv`, last two columns). That is a description, not a new key.
- 1792: ten of these despatches are of 1792 (Nos 240, 241, 243, 246, 251, 253, 254, 256, 257, 301) and v9.6 is lower in every one.
  The 37 despatches of 1792 without a clear copy cannot decide it. We have no evidence that v9.6 is better for them.
- Limit: accents and joining marks are ignored by the rule, so changes of that kind in v9.6 cannot show a gain.

Files: `TABLE.tsv` (all counts), `GAPS_3018_485.tsv` (every place, with its neighbours).
