# NAP-CMP-24 RESULT v1.0, 24 Dec 2026 (Brisbane), P-CIPHER, Naples letters BL Add MS 20620: BLIND_N1 (R8090 to R8107) and BLIND_N4 (R8130, R8137, R8140)

INTERNAL. Nothing sent, filed or published. This file holds no key value and no decoded text.

## Bottom line

1. [measured] N1: the blind reader agrees with our frozen first transcriptions on 17,820 of 18,898 aligned figure columns over 17 records (94.30%). The total is not the headline. Every record is in the table below.
2. [measured] N1: 3 records are under 90% and are flagged for a person to look at: R8092 83.77% (our P2 only), R8107 85.86% and R8105 87.23%. In R8105, 85 of its 129 DIFFER columns are our 7 against blind 3. That is the reader's systemic 3/7 doubt. If those 85 counted as agreeing, R8105 would be 1021/1073 = 95.15% (not applied).
3. [measured] N1 decode, done once with the frozen keys: on all 13 held-out records the blind in-key % is within 6.4 points of ours (range -6.4 to +6.3). The true key ranks 1 of 5,001 at seed 20261112 and again at seed 7 on all 17 records and on the blind-only page R8092 P1. 0 of 180,000 shuffles reached the true score.
4. [measured] N4 (addendum v1.2): R8137 351/354 = 99.15%. R8130 527/604 = 87.25% and R8140 348/408 = 85.29% are flagged under the rule, but almost all of the shortfall is the reader's r-shaped sign set against our 2 (A_SIGN: 73 and 57 columns). If r = 2, both are 99.3% (600/604 and 405/408). The blind in-key % is within 0.1 points of ours, and every rank is 1 of 5,001 at both seeds.
5. [measured] Combined N1 + N2 + N3 + N4: 55 of the 56 records from R8090 to R8145 are compared, 53,560 / 56,216 = 95.28%. R8102 is the only Naples letter with no blind reader (it is not in N1). The full table is section 5.

## Inputs and checks

1. [measured] BLIND_N1 v1.0 SHA-256 c934b414...3164ee5 and BLIND_N4 v1.0 41b3c703...fb19b each match their own stamp manifests (7cf959e6..., ed9f78e4...). 4 of 4 RFC 3161 tokens verify for each.
2. [measured] pkg/naples1745: all 817 files pass `sha256sum -c` against the stamp manifest ea3a6732...2536ede. Its 4 RFC 3161 tokens verify. The three key JSON hashes equal the commitment in KEY_WITHHELD.md s.2. The decode and controls scripts check those hashes again before they load a key.
3. R8102 is not in BLIND_N1, so it is not compared.
4. [measured] Parser: every N1 line count matches the reader's own count. N4 has 4 mismatches (R8130 L06, R8137 L09 and L12, R8140 P1 L06), each 1 below the reader's count. Each sits on a line with a d[?] mark, so the reader seems to have counted the [?] as an extra figure. Reported, not changed.
5. Pages left out (method v1.1 s.4): R8092 P1 is blind only (373 figures; our first transcription did not read the verso; the reader calls it partly mirrored). R8107 P2 has 0 blind figures (show-through only). R8140 is one stream on each side, because our single header covers P1 and P2 (addendum s.4).

## Per record, N1 and N4

Columns: agree ([a|b]); only = ours / blind; unread; sign = r against our 2; verdicts = our slip / blind slip / can't tell; first pass S = our figure of record; in-key and vocab-word = mechanical figures, ours / blind; ranks at seeds 20261112 and 7.

| record | set | compared | agree ([a\|b]) | differ | only | unread | sign | verdicts | agreement | first pass S | in-key % | vocab-word % | ranks |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R8090 | N1 | 191 | 189 (1) | 2 | 0/0 | 0 | 0 | 0/1/1 | 98.95% | 94.8% | 97.4/97.4 | 40.3/32.1 | 1, 1 |
| R8091 | N1 | 1480 | 1379 (21) | 63 | 20/10 | 8 | 0 | 20/21/52 | 93.18% | 70.1% | 93.1/92.4 | 48.1/44.2 | 1, 1 |
| R8092 | N1 | 536 | 449 (3) | 45 | 16/17 | 9 | 0 | 12/5/61 | **83.77% FLAG** | 52.2% | 92.0/89.4 | 34.8/35.7 | 1, 1 |
| R8093 | N1 | 2139 | 2098 (4) | 7 | 2/30 | 2 | 0 | 12/3/24 | 98.08% | training | 97.8/97.5 | 57.3/57.6 | 1, 1 |
| R8094 | N1 | 1061 | 984 (6) | 27 | 36/11 | 3 | 0 | 11/8/55 | 92.74% | 73.7% | 75.3/75.9 | 18.9/24.1 | 1, 1 |
| R8095 | N1 | 927 | 843 (15) | 25 | 33/25 | 1 | 0 | 11/5/67 | 90.94% NEAR | 69.9% | 74.9/77.9 | 14.7/18.8 | 1, 1 |
| R8096 | N1 | 844 | 766 (2) | 18 | 51/8 | 1 | 0 | 18/2/57 | 90.76% NEAR | 71.1% | 72.5/78.9 | 14.6/28.1 | 1, 1 |
| R8097 | N1 | 760 | 758 (0) | 1 | 1/0 | 0 | 0 | 0/0/2 | 99.74% | training | 98.7/98.4 | 58.7/58.7 | 1, 1 |
| R8098 | N1 | 689 | 660 (2) | 9 | 13/7 | 0 | 0 | 1/2/26 | 95.79% | 80.4% | 81.9/79.0 | 28.1/29.9 | 1, 1 |
| R8099 | N1 | 1441 | 1333 (12) | 49 | 32/25 | 2 | 0 | 4/7/95 | 92.51% | 71.3% | 76.4/70.6 | 15.4/15.6 | 1, 1 |
| R8100 | N1 | 860 | 858 (1) | 1 | 0/1 | 0 | 0 | 0/0/2 | 99.77% | training | 97.7/97.4 | 50.9/52.9 | 1, 1 |
| R8101 | N1 | 1283 | 1209 (10) | 32 | 14/21 | 7 | 0 | 6/14/47 | 94.23% | 73.6% | 76.6/70.2 | 22.2/16.0 | 1, 1 |
| R8103 | N1 | 1082 | 1031 (10) | 19 | 20/6 | 6 | 0 | 7/1/37 | 95.29% | 71.4% | 77.8/78.4 | 19.4/23.3 | 1, 1 |
| R8104 | N1 | 1302 | 1192 (7) | 40 | 24/40 | 6 | 0 | 5/17/82 | 91.55% | 73.8% | 76.2/74.7 | 22.7/19.4 | 1, 1 |
| R8105 | N1 | 1073 | 936 (3) | 129 | 6/1 | 1 | 0 | 2/32/102 | **87.23% FLAG** | 76.9% | 80.9/74.9 | 20.9/13.2 | 1, 1 |
| R8106 | N1 | 2629 | 2619 (3) | 3 | 1/6 | 0 | 0 | 1/2/7 | 99.62% | training | 97.1/97.1 | 53.1/52.7 | 1, 1 |
| R8107 | N1 | 601 | 516 (5) | 45 | 4/29 | 7 | 0 | 18/20/40 | **85.86% FLAG** | 73.6% | 91.7/89.3 | 54.2/45.8 | 1, 1 |
| N1 TOTAL | | 18898 | 17820 (105) | 515 | 273/237 | 53 | 0 | 128/140/757 | 94.30% | | | | |
| R8092 P1 blind only | N1 | - | - | - | -/373 figs | - | - | - | - | none | -/89.1 | -/34.9 | 1, 1 |
| R8130 | N4 | 604 | 527 (0) | 1 | 2/1 | 0 | 73 | 2/0/2 | **87.25% FLAG** (99.34% if r = 2) | 90.7% | 92.3/92.3 | 58.1/62.6 | 1, 1 |
| R8137 | N4 | 354 | 351 (6) | 1 | 1/1 | 0 | 0 | 0/1/2 | 99.15% | 89.0% | 92.4/92.4 | 49.7/48.3 | 1, 1 |
| R8140 | N4 | 408 | 348 (5) | 2 | 0/1 | 0 | 57 | 1/1/1 | **85.29% FLAG** (99.26% if r = 2) | 92.0% | 95.7/95.7 | 79.8/78.5 | 1, 1 |
| N4 TOTAL | | 1366 | 1226 (11) | 4 | 3/3 | 0 | 130 | 3/2/5 | 89.75% | | | | |

1. [measured] Arithmetic: N1 17820 + 515 + 273 + 237 + 53 = 18898. Verdicts 128 + 140 + 757 = 1025 = 515 + 273 + 237. N4 1226 + 4 + 3 + 3 + 130 = 1366. Blind N1 figures compared = 18,998 - 373 (R8092 P1) = 18,625.
2. [measured] Our group counts from the frozen pipelines equal the ledger units on all 16 held-out records (validation_v1.1.txt and validation_N4_v1.0.txt).
3. Flag detail (S4_flags): R8107's disagreements are concentrated on P1 lines 1 to 6 (17, 11, 11, 9 and 5 on L1, L2, L6, L5, L3), the smeared lines the reader warned about. R8092 P2's are on lines 1 to 5, which are under heavy show-through. R8105's are mostly 7 against 3.
4. [derived] B/C training letters (R8093, R8097, R8100, R8106): the agreement is high (98.08% to 99.77%). The decode verdicts there are biased towards ours. They do not test the key.

## Limits

1. No image was opened. Every slip verdict is provisional.
2. [measured] N4: our side is rebuilt from the tokenised S2_01 held-out file. For R8130 and R8137 the rebuilt word list does not match the frozen decoder's exactly, so their step-2 verdicts may sit on a shifted word. The read figures and controls use the frozen file and are not affected. The S2_01 reader knew key v1.0, so ours is not key-blind for N4.
3. Run log: the first N1 decode launch stopped at a wrong ledger path before any text was decoded, then ran once. The note in dec_v1.1.py says "52 validation lines"; the true count is 69, and all 69 pass. The first controls run built R8093 P2 as one stream (871 against 870 units); this was fixed and re-run, and the re-run is the result. The N1 decode ran before S1_align was stamped; the decode does not read S1 outputs. The cached Python files were removed and S1_align was stamped again.
4. Check tool: no Cyphersolver checker applies to an internal comparison. The checks are the script assertions and the validation files.

## Combined N1 + N2 + N3 + N4 (S5_combined/combined_v1.0.tsv; N2 and N3 from the stamped NAP-CMP-23 outputs, not re-run)

| record | set | compared | agreement | in-key ours/blind | ranks |
|---|---|---|---|---|---|
| R8090 | N1 | 191 | 98.95% | 97.4/97.4 | 1, 1 |
| R8091 | N1 | 1480 | 93.18% | 93.1/92.4 | 1, 1 |
| R8092 | N1 | 536 | 83.77% | 92.0/89.4 | 1, 1 |
| R8093 | N1 | 2139 | 98.08% | 97.8/97.5 | 1, 1 |
| R8094 | N1 | 1061 | 92.74% | 75.3/75.9 | 1, 1 |
| R8095 | N1 | 927 | 90.94% | 74.9/77.9 | 1, 1 |
| R8096 | N1 | 844 | 90.76% | 72.5/78.9 | 1, 1 |
| R8097 | N1 | 760 | 99.74% | 98.7/98.4 | 1, 1 |
| R8098 | N1 | 689 | 95.79% | 81.9/79.0 | 1, 1 |
| R8099 | N1 | 1441 | 92.51% | 76.4/70.6 | 1, 1 |
| R8100 | N1 | 860 | 99.77% | 97.7/97.4 | 1, 1 |
| R8101 | N1 | 1283 | 94.23% | 76.6/70.2 | 1, 1 |
| R8102 | none | - | no blind reader | - | - |
| R8103 | N1 | 1082 | 95.29% | 77.8/78.4 | 1, 1 |
| R8104 | N1 | 1302 | 91.55% | 76.2/74.7 | 1, 1 |
| R8105 | N1 | 1073 | 87.23% | 80.9/74.9 | 1, 1 |
| R8106 | N1 | 2629 | 99.62% | 97.1/97.1 | 1, 1 |
| R8107 | N1 | 601 | 85.86% | 91.7/89.3 | 1, 1 |
| R8108 | N2 | 1227 | 95.19% | 80.4/80.0 | 1, 1 |
| R8109 | N2 | 644 | 93.79% | 74.7/78.0 | 1, 1 |
| R8110 | N2 | 1225 | 94.86% | 73.8/78.3 | 1, 1 |
| R8111 | N2 | 1441 | 90.01% | 69.9/75.4 | 1, 1 |
| R8112 | N2 | 868 | 99.54% | 98.3/98.0 | 1, 1 |
| R8113 | N2 | 683 | 93.85% | 97.4/97.7 | 1, 1 |
| R8114 | N2 | 871 | 96.79% | 96.4/95.5 | 1, 1 |
| R8115 | N2 | 649 | 95.53% | 94.0/94.0 | 1, 1 |
| R8116 | N2 | 679 | 97.20% | 97.8/97.8 | 1, 1 |
| R8117 | N2 | 874 | 95.77% | 94.5/93.9 | 1, 1 |
| R8118 | N2 | 557 | 95.51% | 95.2/94.2 | 1, 1 |
| R8119 | N2 | 1996 | 95.14% | 80.3/80.7 | 1, 1 |
| R8120 | N2 | 1259 | 92.85% | 95.8/95.5 | 1, 1 |
| R8121 | N2 | 865 | 100.00% | 97.7/97.7 | 1, 1 |
| R8122 | N2 | 795 | 95.97% | 99.1/98.2 | 1, 1 |
| R8123 | N2 | 1095 | 97.90% | 98.1/99.1 | 1, 1 |
| R8124 | N2 | 1114 | 98.03% | 97.0/97.9 | 1, 1 |
| R8125 | N2 | 1493 | 98.39% | 89.8/90.3 | 1, 1 |
| R8126 | N3 | 869 | 99.54% | 97.5/97.5 | 1, 1 |
| R8127 | N3 | 2134 | 95.31% | 90.0/87.0 | 1, 1 |
| R8128 | N3 | 1453 | 96.97% | 97.0/97.0 | 1, 1 |
| R8129 | N3 | 2215 | 97.02% | 91.4/87.8 | 1, 1 |
| R8130 | N4 | 604 | 87.25% | 92.3/92.3 | 1, 1 |
| R8131 | N3 | 819 | 96.70% | 88.4/85.6 | 1, 1 |
| R8132 | N3 | 690 | 99.13% | 91.7/91.7 | 1, 1 |
| R8133 | N3 | 612 | 95.75% | 86.7/87.2 | 1, 1 |
| R8134 | N3 | 1222 | 93.94% | 85.9/83.6 | 1, 1 |
| R8135 | N3 | 1016 | 98.03% | 95.2/91.8 | 1, 1 |
| R8136 | N3 | 491 | 95.11% | 88.2/82.3 | 1, 1 |
| R8137 | N4 | 354 | 99.15% | 92.4/92.4 | 1, 1 |
| R8138 | N3 | 1171 | 89.50% | 80.3/78.3 | 1, 1 |
| R8139 | N3 | 758 | 94.85% | 79.0/74.9 | 1, 1 |
| R8140 | N4 | 408 | 85.29% | 95.7/95.7 | 1, 1 |
| R8141 | N3 | 1277 | 99.84% | 97.3/97.3 | 1, 1 |
| R8142 | N3 | 216 | 97.69% | 97.8/94.5 | 1, 1 |
| R8143 | N3 | 425 | 96.94% | 96.5/94.3 | 1, 1 |
| R8144 | N3 | 1208 | 96.03% | 98.8/89.7 | 1, 1 |
| R8145 | N3 | 1041 | 96.25% | 99.1/93.6 | 1, 1 |
| TOTAL (55 records) | | 56216 | 53560/56216 = 95.28% | | |

1. [measured] 56216 = 35952 (N2 + N3) + 18898 (N1) + 1366 (N4). 53560 = 34514 + 17820 + 1226.
2. [measured] 6 records are under 90% across all sets: R8092, R8105, R8107, R8130*, R8138* and R8140*. The 3 marked * come from the sign convention (an a-sign or r-sign against our 2). With the sign read as 2 they are R8130 99.34%, R8138 92.57% and R8140 99.26%.

## Stamps (stamps/stamp.sh; every stamp 4 of 4 RFC 3161 verified; OpenTimestamps submitted)

1. M0_method v1.1 (before any run): 5781a1c2...b8d2c8, 22:47:11Z. With addendum v1.2 (before any N4 run): dd1bb8de...693da9, 22:55:15Z.
2. N1 steps: S1_align ebead9db...6e110 22:49:55Z; PRIVATE_KEY 8cff5a4b...6ff9f 22:50:00Z; S3_decode 1cf27eb2...788f4 22:50:03Z; S2_disagree 8609af29...a12a30 22:51:56Z; S4_flags 2c2619fb...26e0f 22:52:01Z; S3_controls ee14eab9...140b0 22:55:12Z.
3. N4 and final: S1_align 758a0ea5...faa5cd 22:56:24Z, then 286ab17f...afbebe 22:57:40Z (cache removed); PRIVATE_KEY 41199aa0...4ee4 22:56:28Z; S3_decode d63bff16...29a8 22:56:31Z; S2_disagree 52f2bcdd...c9f1b1 22:57:07Z; S4_flags b061b7de...154fe 22:57:12Z; S3_controls 868fbf5b...4f600 22:57:15Z; S5_combined 3cfe6d76...7b2b 22:57:44Z.
4. This RESULT and the whole folder: top-level stamps/ (made after this file was written).

AI-checked; no person has checked this by hand.
