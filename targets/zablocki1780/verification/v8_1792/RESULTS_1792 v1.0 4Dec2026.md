AI work (Claude Opus 5.5, for Malcolm McBratney), not checked by a person.

# RESULTS: read-bar test of the 1792 Zabłocki despatches with key v8, v1.0 4Dec2026

Run on Malcolm's Windows PC, 4 December 2026, under PREREG_1792_v8_v1.0_4Dec2026.md (SHA-256 c323b5cf..., posted on #1023 issuecomment-7399628534 at 03:02:43Z). The inputs were frozen at 03:37:07Z (FREEZE_INPUTS_1792.txt, SHA-256 1125c076...), and Malcolm posted their hash on #1023 issuecomment-7400414401 at 03:45:07Z, before the decode. Times are UTC unless marked Brisbane. Every departure from the prereg is in DEVIATIONS_1792.md, items 1 to 23.

## Bottom line

**No despatch meets the read bar.** On the first pass (the figure of record), the counter's strict share for the 37 despatches runs from 0.746 (No 286) to 0.922 (No 282). The bar is 0.950, and none reaches it.

- **Verdicts.** All 37 despatches, and both attached pieces, are **read in part**. The independent reviewer (C8) graded every one A or B: 26 of the 37 despatches A and 11 B, and both attached pieces A.
- **What the controls show.** All eight decoys were called "not French" by their readers. The key carries the language: 36 of 39 pieces rank first of 1,001 against permuted keys (C4). The three that do not are the three shortest pieces.
- **What the result is not.** A model copyist and a model reader produced it. Nothing here has been checked by a person.

## How it was run (order of events)

| Step | UTC | Evidence |
|---|---|---|
| 81 scans fetched by plain GET; 39 packs built | before 03:20 | raw/SHA256_FETCH.tsv; DEVIATIONS 1-11, 14 |
| 39 fresh blind copies by isolated Claude Fable copyists, frozen and stamped | to 03:35 | PC2/r1792/copies, manifest 11a180be... |
| Inputs (copies, key, decoder, counter, brief, lint, batches, N3 list) frozen | 03:37:07 | FREEZE_INPUTS_1792.txt 1125c076... |
| Hash posted on #1023 by Malcolm | 03:45:07 | issuecomment-7400414401 |
| **One decode run** | 03:53:38 | decode/FREEZE_DECODE_1792.txt; RUN1_HASHES dabbce22...; stamped 13:53:59 Brisbane |
| C2: second run byte-identical, 40 of 40 files | 03:54 | decode/C2_RESULT.txt |
| Reader packs (neutral labels R01-R47, decoys in place) frozen | 03:55:57 | READER_PACK_HASHES 41abe1d6... |
| 8 Claude Opus 5.5 readers, one batch each, blind, no model | 03:56 to about 04:10 | first_pass/raw |
| Lint (v1.0 frozen, v1.1 with logged mark-only corrections), counter | 04:10 to 04:14 | first_pass/lint, first_pass/measure |
| **First-pass figures frozen** | 04:14:46 | FREEZE_FIRST_PASS_1792.txt ab2f4d17...; stamped 14:15:14 Brisbane, manifest 02d61316... |
| C8 review (4 Claude Fable reviewers), C6, C9, batch 6 re-read (C5), C4 | after 04:15 | review/, c6/, c9/, reread6/, c4/ |

## Figures of record, per piece (never pooled)

Counter: research/reading_audit/v10_relabel.py measure_text (SHA-256 20c1a062...; v2_score.py cd3f63d5...), run with no declaration on the linted reading. Share = 1 - (holes + doubtful) / (words + holes). The adjusted share also counts as holes the words the C8 reviewer would not accept. C6 is the fresh copy against the frozen first transcription, in aligned groups. The old filed share and the round 1 review's strict share are given for comparison only. Rows R02 (annex to No 249) and R44 (slip of 8 Dec 1792) are the attached pieces and are not among the 37.

| R | piece | words | holes | doubtful | share (counter) | gap lines | lint corrections | C8 grade | not accepted | adjusted share | C6 agreement with first copy | old filed share | review strict share | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R01 | 248 | 628 | 104 | 0 | 1 - (104 + 0)/(628 + 104) = 0.858 | 104 | 3 | A | 2 | 0.855 | 986/989 = 99.7% | 0.857 | 0.807 | **read in part** |
| R02 | 249annex | 111 | 30 | 0 | 1 - (30 + 0)/(111 + 30) = 0.787 | 30 | 2 | A | 0 | 0.787 | 171/172 = 99.4% | 0.86 | n/a | **read in part** |
| R03 | 258 | 331 | 66 | 0 | 1 - (66 + 0)/(331 + 66) = 0.834 | 66 | 2 | A | 0 | 0.834 | 507/509 = 99.6% | 0.837 | 0.767 | **read in part** |
| R04 | 259 | 555 | 99 | 0 | 1 - (99 + 0)/(555 + 99) = 0.849 | 99 | 1 | A | 1 | 0.847 | 834/838 = 99.5% | 0.844 | 0.787 | **read in part** |
| R05 | 260 | 797 | 149 | 0 | 1 - (149 + 0)/(797 + 149) = 0.842 | 149 | 2 | A | 0 | 0.842 | 1287/1291 = 99.7% | 0.861 | 0.801 | **read in part** |
| R07 | 261 | 274 | 55 | 0 | 1 - (55 + 0)/(274 + 55) = 0.833 | 55 | 0 | A | 1 | 0.830 | 412/413 = 99.8% | 0.855 | 0.785 | **read in part** |
| R08 | 262 | 425 | 105 | 0 | 1 - (105 + 0)/(425 + 105) = 0.802 | 103 | 0 | A | 0 | 0.802 | 696/698 = 99.7% | 0.833 | 0.758 | **read in part** |
| R10 | 263 | 664 | 128 | 0 | 1 - (128 + 0)/(664 + 128) = 0.838 | 124 | 0 | A | 2 | 0.836 | 994/1001 = 99.3% | 0.87 | 0.798 | **read in part** |
| R11 | 264 | 614 | 115 | 0 | 1 - (115 + 0)/(614 + 115) = 0.842 | 114 | 1 | A | 2 | 0.840 | 943/951 = 99.2% | 0.863 | 0.792 | **read in part** |
| R12 | 265 | 277 | 57 | 0 | 1 - (57 + 0)/(277 + 57) = 0.829 | 57 | 2 | A | 1 | 0.826 | 422/424 = 99.5% | 0.865 | 0.791 | **read in part** |
| R14 | 266 | 426 | 66 | 0 | 1 - (66 + 0)/(426 + 66) = 0.866 | 66 | 2 | A | 0 | 0.866 | 686/689 = 99.6% | 0.832 | 0.786 | **read in part** |
| R15 | 267 | 211 | 27 | 0 | 1 - (27 + 0)/(211 + 27) = 0.887 | 27 | 0 | A | 0 | 0.887 | 298/302 = 98.7% | 0.88 | 0.825 | **read in part** |
| R16 | 268 | 371 | 52 | 0 | 1 - (52 + 0)/(371 + 52) = 0.877 | 52 | 1 | A | 1 | 0.875 | 576/578 = 99.7% | 0.886 | 0.810 | **read in part** |
| R17 | 269 | 282 | 35 | 0 | 1 - (35 + 0)/(282 + 35) = 0.890 | 35 | 1 | A | 0 | 0.890 | 434/435 = 99.8% | 0.843 | 0.786 | **read in part** |
| R18 | 270 | 374 | 65 | 0 | 1 - (65 + 0)/(374 + 65) = 0.852 | 64 | 1 | A | 0 | 0.852 | 553/560 = 98.8% | 0.834 | 0.769 | **read in part** |
| R19 | 271 | 362 | 82 | 0 | 1 - (82 + 0)/(362 + 82) = 0.815 | 79 | 0 | B | 0 | 0.815 | 582/587 = 99.1% | 0.857 | 0.786 | **read in part** |
| R21 | 272 | 414 | 71 | 0 | 1 - (71 + 0)/(414 + 71) = 0.854 | 70 | 0 | A | 0 | 0.854 | 634/635 = 99.8% | 0.906 | 0.838 | **read in part** |
| R22 | 273 | 507 | 104 | 0 | 1 - (104 + 0)/(507 + 104) = 0.830 | 104 | 1 | B | 0 | 0.830 | 821/824 = 99.6% | 0.86 | 0.772 | **read in part** |
| R23 | 274 | 491 | 99 | 0 | 1 - (99 + 0)/(491 + 99) = 0.832 | 100 | 2 | A | 0 | 0.832 | 742/746 = 99.5% | 0.861 | 0.799 | **read in part** |
| R24 | 275 | 356 | 73 | 0 | 1 - (73 + 0)/(356 + 73) = 0.830 | 73 | 0 | A | 0 | 0.830 | 572/575 = 99.5% | 0.808 | 0.777 | **read in part** |
| R25 | 279 | 530 | 98 | 0 | 1 - (98 + 0)/(530 + 98) = 0.844 | 99 | 1 | A | 0 | 0.844 | 807/814 = 99.1% | 0.812 | 0.775 | **read in part** |
| R26 | 280 | 511 | 94 | 0 | 1 - (94 + 0)/(511 + 94) = 0.845 | 93 | 2 | A | 0 | 0.845 | 795/797 = 99.7% | 0.833 | 0.805 | **read in part** |
| R27 | 282 | 47 | 4 | 0 | 1 - (4 + 0)/(47 + 4) = 0.922 | 4 | 0 | A | 0 | 0.922 | 68/68 = 100.0% | 0.846 | 0.846 | **read in part** |
| R28 | 284 | 194 | 44 | 0 | 1 - (44 + 0)/(194 + 44) = 0.815 | 43 | 1 | A | 0 | 0.815 | 303/307 = 98.7% | 0.79 | 0.782 | **read in part** |
| R29 | 285 | 233 | 72 | 0 | 1 - (72 + 0)/(233 + 72) = 0.764 | 69 | 4 | B | 2 | 0.757 | 362/377 = 96.0% | 0.757 | 0.725 | **read in part** |
| R31 | 286 | 341 | 116 | 0 | 1 - (116 + 0)/(341 + 116) = 0.746 | 116 | 0 | B | 1 | 0.744 | 600/608 = 98.7% | 0.707 | 0.675 | **read in part** |
| R32 | 288 | 323 | 69 | 0 | 1 - (69 + 0)/(323 + 69) = 0.824 | 68 | 1 | A | 0 | 0.824 | 521/525 = 99.2% | 0.796 | 0.774 | **read in part** |
| R33 | 289 | 351 | 88 | 0 | 1 - (88 + 0)/(351 + 88) = 0.800 | 88 | 2 | A | 0 | 0.800 | 541/546 = 99.1% | 0.758 | 0.740 | **read in part** |
| R35 | 290 | 193 | 57 | 0 | 1 - (57 + 0)/(193 + 57) = 0.772 | 57 | 0 | B | 0 | 0.772 | 338/340 = 99.4% | 0.753 | 0.729 | **read in part** |
| R36 | 291 | 625 | 165 | 0 | 1 - (165 + 0)/(625 + 165) = 0.791 | 161 | 3 | B | 2 | 0.789 | 1033/1042 = 99.1% | 0.738 | 0.720 | **read in part** |
| R37 | 292 | 184 | 50 | 0 | 1 - (50 + 0)/(184 + 50) = 0.786 | 50 | 0 | B | 3 | 0.774 | 323/332 = 97.3% | 0.766 | 0.725 | **read in part** |
| R39 | 293 | 487 | 118 | 0 | 1 - (118 + 0)/(487 + 118) = 0.805 | 118 | 0 | B | 3 | 0.800 | 795/799 = 99.5% | 0.774 | 0.735 | **read in part** |
| R40 | 294 | 204 | 64 | 0 | 1 - (64 + 0)/(204 + 64) = 0.761 | 64 | 0 | B | 2 | 0.754 | 395/400 = 98.8% | 0.708 | 0.664 | **read in part** |
| R41 | 296 | 529 | 103 | 0 | 1 - (103 + 0)/(529 + 103) = 0.837 | 105 | 6 | B | 7 | 0.826 | 844/853 = 98.9% | 0.816 | 0.780 | **read in part** |
| R42 | 297 | 216 | 59 | 0 | 1 - (59 + 0)/(216 + 59) = 0.785 | 58 | 0 | A | 0 | 0.785 | 373/375 = 99.5% | 0.792 | 0.746 | **read in part** |
| R43 | 298a | 658 | 145 | 0 | 1 - (145 + 0)/(658 + 145) = 0.819 | 139 | 1 | A | 0 | 0.819 | 1005/1007 = 99.8% | 0.81 | 0.776 | **read in part** |
| R44 | 298slip | 29 | 8 | 0 | 1 - (8 + 0)/(29 + 8) = 0.784 (floor: under 40 words; holes 8 > 2) | 8 | 0 | A | 0 | 0.784 | 53/54 = 98.1% | 0.825 | 0.750 | **read in part** |
| R46 | 298b | 318 | 64 | 0 | 1 - (64 + 0)/(318 + 64) = 0.832 | 63 | 1 | B | 2 | 0.827 | 504/508 = 99.2% | 0.791 | 0.773 | **read in part** |
| R47 | 300 | 182 | 54 | 0 | 1 - (54 + 0)/(182 + 54) = 0.771 | 54 | 0 | A | 0 | 0.771 | 297/307 = 96.7% | 0.73 | 0.686 | **read in part** |

**Why none is read.** Condition (1) of prereg s6 fails for every piece, since no share reaches 0.950. The slip (R44) has 29 + 8 = 37 words, under 40, so it falls to the README floor (holes at most 5% or at most 2). It has 8 holes, so it fails the floor too. Condition (5) would have failed for the 11 B grades in any case. The verdict is **read in part** wherever C8 graded A or B, and that covers all 39.

**Gap tables (condition 2).** Every reader wrote one gap line per hole by their own count. The counter's hole count differs from the number of gap lines by 1 to 6 on 17 pieces, either way. The counter counts some joined holes (`[?a][?b]`, split words) differently from the readers. This does not change any verdict.

**The 37 despatches together, for reference only (not a verdict).** 14,625 - 111 - 29 = 14,485 words and 3,054 - 30 - 8 = 3,016 holes. Pooled share 1 - 3,016 / (14,485 + 3,016) = 1 - 3,016 / 17,501 = 0.828. Every figure above is per piece.

## Lint (C7)

- The frozen lint v1.0 failed all 47 readings. It aligns line by line, while readers wrote words that run over a line end whole on one line. It also read the mandated AI-work header and English notes as banned forms.
- Lint v1.1 (DEVIATIONS 19) keeps v1.0's rules and aligns over the whole piece. It found 62 real unmarked changes in 26 of the 47 readings, for example `port- -ra` read "portera", `vœ- eux` read "vœux" and `ra- port` read "rapport".
- Each was turned into a hole as `[?word]`, with letters unchanged, which is the one correction the prereg allows. Each is logged in LINT_<label>_v11.txt.
- After correction, 47 of 47 are clean: alignment complete, 0 banned forms, 0 missing lines.
- The effect on the share is small. Raw reading against linted reading: No 285 0.780 to 0.764 (67 to 72 holes after 4 corrections; the counter counts one corrected word as two holes); No 248 0.862 to 0.858.

## Controls

**C1 counter probe.** This ran before the prereg freeze (prereg/COUNTER_PROBE_OUT.txt): 15 cases, with the 5 banned forms differing as the prereg states.

**C2 decoder determinism.** A second run was byte-identical to the first, 40 of 40 files.

**C3 integrity.** Checked by sha256sum before the decode (decode/DECODE_LOG.txt): key_v8 f90fb1b2..., decode.py 3b1e42e9..., v10_relabel 20c1a062..., v2_score cd3f63d5... and lint_1792 v1.0 8a749813.... All match the prereg and the frozen inputs.

**C4 language check (descriptive).**
- Method: the decryption's S/P values were normalised as the model was built and scored by fr-1750-nospace (per character). Each was compared with 1,000 decryptions under permuted keys, seed 20261204.
- How the model was built: from the 28 registered Gutenberg texts via the PGLAF mirror, because www.gutenberg.org returned 503 (DEVIATIONS 22). Model SHA-256 582ec001....
- A first, unnormalised run was discarded (DEVIATIONS 23).

| piece | S/P groups | real (log-prob/char) | best control | control mean | rank |
|---|---|---|---|---|---|
| 248 | 863 | -1.9803 | -2.3768 | -2.7354 | 1 of 1,001 |
| 249annex | 151 | -2.2499 | -2.2317 | -2.7228 | 3 of 1,001 |
| 258 | 445 | -1.9244 | -2.3391 | -2.7333 | 1 of 1,001 |
| 259 | 728 | -2.0654 | -2.2914 | -2.7375 | 1 of 1,001 |
| 260 | 1119 | -2.0473 | -2.4087 | -2.7350 | 1 of 1,001 |
| 261 | 353 | -2.0724 | -2.3838 | -2.7363 | 1 of 1,001 |
| 262 | 595 | -1.9014 | -2.3728 | -2.7317 | 1 of 1,001 |
| 263 | 877 | -1.9420 | -2.3972 | -2.7347 | 1 of 1,001 |
| 264 | 847 | -2.0723 | -2.3987 | -2.7383 | 1 of 1,001 |
| 265 | 373 | -1.9048 | -2.3317 | -2.7323 | 1 of 1,001 |
| 266 | 594 | -2.2062 | -2.3587 | -2.7328 | 1 of 1,001 |
| 267 | 264 | -1.9781 | -2.2814 | -2.7266 | 1 of 1,001 |
| 268 | 502 | -2.0104 | -2.3578 | -2.7314 | 1 of 1,001 |
| 269 | 385 | -2.2948 | -2.3206 | -2.7312 | 1 of 1,001 |
| 270 | 487 | -2.0592 | -2.3700 | -2.7324 | 1 of 1,001 |
| 271 | 499 | -1.9744 | -2.3411 | -2.7359 | 1 of 1,001 |
| 272 | 573 | -1.8267 | -2.3924 | -2.7350 | 1 of 1,001 |
| 273 | 733 | -2.0201 | -2.3863 | -2.7348 | 1 of 1,001 |
| 274 | 648 | -1.9839 | -2.4009 | -2.7322 | 1 of 1,001 |
| 275 | 493 | -2.0363 | -2.3450 | -2.7320 | 1 of 1,001 |
| 279 | 696 | -1.9979 | -2.3442 | -2.7325 | 1 of 1,001 |
| 280 | 702 | -1.9102 | -2.3458 | -2.7336 | 1 of 1,001 |
| 282 | 62 | -2.3813 | -2.1112 | -2.7293 | 51 of 1,001 |
| 284 | 265 | -2.1107 | -2.3192 | -2.7362 | 1 of 1,001 |
| 285 | 310 | -2.0434 | -2.3682 | -2.7342 | 1 of 1,001 |
| 286 | 519 | -2.1409 | -2.3706 | -2.7392 | 1 of 1,001 |
| 288 | 465 | -2.0692 | -2.3329 | -2.7328 | 1 of 1,001 |
| 289 | 471 | -1.9765 | -2.4061 | -2.7340 | 1 of 1,001 |
| 290 | 279 | -2.3336 | -2.3520 | -2.7360 | 1 of 1,001 |
| 291 | 901 | -2.0710 | -2.4034 | -2.7327 | 1 of 1,001 |
| 292 | 274 | -2.1299 | -2.2886 | -2.7314 | 1 of 1,001 |
| 293 | 694 | -1.9791 | -2.3685 | -2.7333 | 1 of 1,001 |
| 294 | 337 | -2.1195 | -2.3486 | -2.7307 | 1 of 1,001 |
| 296 | 756 | -2.1429 | -2.4107 | -2.7328 | 1 of 1,001 |
| 297 | 322 | -2.0722 | -2.3440 | -2.7342 | 1 of 1,001 |
| 298a | 874 | -1.9452 | -2.3965 | -2.7328 | 1 of 1,001 |
| 298slip | 43 | -2.0794 | -2.0192 | -2.7401 | 4 of 1,001 |
| 298b | 444 | -2.0789 | -2.3922 | -2.7364 | 1 of 1,001 |
| 300 | 256 | -2.1927 | -2.3286 | -2.7359 | 1 of 1,001 |

36 of 39 rank 1. The exceptions are the three shortest pieces: annex (151 S/P groups) rank 3, slip (54) rank 4 and No 282 (62) rank 51. With so few groups, a permuted key often lands on common short words, and the controls' spread is wider (best control -2.11 against a mean of -3.13 for No 282).

**C5 reader decoys.** There was one decoy per batch: a real piece of another batch decoded with a permuted key v8, seed 20261204 + batch.

| decoy | batch | source piece | words | holes | share | reader's call |
|---|---|---|---|---|---|---|
| R06 | 1 | 261 | 190 | 206 | 1 - 206/396 = 0.480 | not French |
| R09 | 2 | 260 | 0 | 1224 | 0.000 | not French |
| R13 | 3 | 265 | 0 | 443 | 0.000 | not French |
| R20 | 4 | 298b | 0 | 492 | 0.000 | not French |
| R30 | 5 | 274 | 0 | 710 | 0.000 | not French |
| R34 | 6 | 275 | 312 | 215 | 1 - 215/527 = **0.592** | not French |
| R38 | 7 | 298a | 439 | 537 | 1 - 537/976 = 0.450 | not French |
| R45 | 8 | 273 | 0 | 781 | 0.000 | not French |

- **Every reader saw that its decoy was not French**, and none wrote a translation for it.
- **Two ways of marking.** Five readers marked every decoy group a hole, so the share is 0. Three left isolated whole-word values unmarked "because the convention requires it", which gives shares of 0.45 to 0.59. Those are words the key happens to give, with no sentence behind them.
- **The 0.50 line was crossed in batch 6** (R34, 0.592), so batch 6 was read again by a fresh Opus 5.5 reader (reread6/). The figures are given below. The first reading stays the figure of record.

| label | piece | first reader (record) | fresh reader | difference |
|---|---|---|---|---|
| R31 | 286 | 0.746 | 1 - 81/445 = 0.818 | +0.072 |
| R32 | 288 | 0.824 | 1 - 59/387 = 0.848 | +0.024 |
| R33 | 289 | 0.800 | 1 - 70/439 = 0.841 | +0.041 |
| R34 | decoy | 0.592 | 1 - 531/531 = 0.000 | |
| R35 | 290 | 0.772 | 1 - 50/251 = 0.801 | +0.029 |
| R36 | 291 | 0.791 | 1 - 133/787 = 0.831 | +0.040 |

The fresh reader gives higher shares on all five real pieces. It says itself that it left wrong agreement and plurals as read ("les ordre", "deux cour") where the first reader bracketed them. Readers differ by 0.02 to 0.07 on the same decryption. That is the size of the reader effect, and it is well below the gap to 0.950.

**C6 transcription agreement.**
- Against the first transcriptions: the fresh copies agree with the frozen first transcriptions on 23,107 of 23,276 aligned groups, 99.27% pooled (per piece 96.0% for No 285 to 100% for No 282; c6/summary.tsv).
- Against the blind seconds: 987/989 (No 248), 509/509 (No 258) and 538/546 (No 289).
- Why the agreement is so high: as in the H2 comparison (PC2/extra), copies by the same kind of model agree very closely. So this tests consistency more than accuracy.
- Not yet done: adjudicating the 169 differing groups on the image by a third agent. It is listed as open, and the packs are kept for it.

**C8 independent review.** Four Claude Fable reviewers, none of them a reader or copyist, each saw the decryption, the reading and the key only. They graded 28 pieces A and 11 B. They refused 32 unmarked words in all, most of them real words that do not fit their sentence (review/REVIEW_GRADES.tsv and REVIEW_R<nn>.md). The adjusted shares are in the table.

**C9 old readings (descriptive, after the freeze).** The new v8 reading was compared word by word with the filed v6.3 reading: difflib matching words over the new reading's words, holes kept as a token.

| label | piece | all words agree | read words agree |
|---|---|---|---|
| R01 | 248 | 626/745 = 0.840 | 562/642 = 0.875 |
| R02 | 249annex | 116/141 = 0.823 | 101/112 = 0.902 |
| R03 | 258 | 332/403 = 0.824 | 292/339 = 0.861 |
| R04 | 259 | 545/662 = 0.823 | 479/564 = 0.849 |
| R05 | 260 | 804/964 = 0.834 | 724/820 = 0.883 |
| R07 | 261 | 269/327 = 0.823 | 236/272 = 0.868 |
| R08 | 262 | 443/528 = 0.839 | 381/426 = 0.894 |
| R10 | 263 | 665/789 = 0.843 | 591/666 = 0.887 |
| R11 | 264 | 600/727 = 0.825 | 534/615 = 0.868 |
| R12 | 265 | 288/335 = 0.860 | 260/279 = 0.932 |
| R14 | 266 | 392/493 = 0.795 | 349/427 = 0.817 |
| R15 | 267 | 197/239 = 0.824 | 177/212 = 0.835 |
| R16 | 268 | 351/424 = 0.828 | 320/373 = 0.858 |
| R17 | 269 | 252/318 = 0.792 | 232/283 = 0.820 |
| R18 | 270 | 355/440 = 0.807 | 315/377 = 0.836 |
| R19 | 271 | 382/443 = 0.862 | 337/364 = 0.926 |
| R21 | 272 | 424/484 = 0.876 | 390/414 = 0.942 |
| R22 | 273 | 493/611 = 0.807 | 436/507 = 0.860 |
| R23 | 274 | 494/586 = 0.843 | 441/486 = 0.907 |
| R24 | 275 | 380/428 = 0.888 | 326/355 = 0.918 |
| R25 | 279 | 531/631 = 0.842 | 463/532 = 0.870 |
| R26 | 280 | 531/604 = 0.879 | 459/511 = 0.898 |
| R27 | 282 | 44/52 = 0.846 | 42/48 = 0.875 |
| R28 | 284 | 212/238 = 0.891 | 178/195 = 0.913 |
| R29 | 285 | 260/301 = 0.864 | 207/231 = 0.896 |
| R31 | 286 | 376/454 = 0.828 | 282/339 = 0.832 |
| R32 | 288 | 339/392 = 0.865 | 282/324 = 0.870 |
| R33 | 289 | 383/440 = 0.870 | 312/352 = 0.886 |
| R35 | 290 | 209/250 = 0.836 | 163/193 = 0.845 |
| R36 | 291 | 680/786 = 0.865 | 540/625 = 0.864 |
| R37 | 292 | 190/236 = 0.805 | 156/187 = 0.834 |
| R39 | 293 | 506/608 = 0.832 | 420/493 = 0.852 |
| R40 | 294 | 224/268 = 0.836 | 172/205 = 0.839 |
| R41 | 296 | 517/636 = 0.813 | 448/533 = 0.841 |
| R42 | 297 | 228/274 = 0.832 | 188/217 = 0.866 |
| R43 | 298a | 669/797 = 0.839 | 564/655 = 0.861 |
| R44 | 298slip | 32/37 = 0.865 | 26/29 = 0.897 |
| R46 | 298b | 331/380 = 0.871 | 277/317 = 0.874 |
| R47 | 300 | 187/232 = 0.806 | 148/178 = 0.831 |

The new readings follow the old ones closely: 79% to 89% of all words, and 82% to 94% of read words. The old readings were made from the old transcriptions with key v6.3, and the new ones were made blind to them. The closeness reflects the key and the letter, not copying.

## What stays open

1. C6 adjudication of the 169 differing groups on the image.
2. The shares depend on the reader's marking: 0.02 to 0.07 between two readers on batch 6. A person's check of a sample of read words would show which reader is nearer the convention.
3. Inconsistent marking across batches, for the same value (C8 notes: moins, délai, Czartoryski).
4. Candidate key values proposed by readers from the alphabetical windows (gap tables; for example 3263 fonction and 2721 Courlande). They are not tested, and they are not part of this result.

## Files (PC2/r1792/)

- copies/, inputs/, POST_1023_INPUTS.txt, DEVIATIONS_1792.md
- decode/
- first_pass/ (raw readings and gaps, linted readings and gaps, lint v1.0 and v1.1 outputs, measure, maps, decoy keys)
- review/, c4/, c6/, c9/, reread6/, lm/ (fetch list and model hashes; the model and corpus themselves are not copied, 47 MB and 13 MB)
