# NAP-CMP-25 RESULT v1.0, 24 Dec 2026 (Brisbane), P-CIPHER, Naples letters BL Add MS 20620: BLIND_N5 (R8102, Roma 19 Oct 1745)

INTERNAL. Nothing sent, filed or published. This file holds no key value and no decoded text.

## Bottom line

1. [measured] The blind reader (BLIND_N5, image only, stamped before stage B) agrees with our frozen first transcription of R8102 on 699 of 723 aligned figure columns: 96.68%. Not flagged (the line is 90.0%).
2. [measured] One decode with the frozen key A v1.0: blind in-key 229/293 = 78.2% against ours 229/300 = 76.3% (+1.8 points); vocab-word 59/293 = 20.1% against ours 70/300 = 23.3% (-3.2). Our first pass S of record is 226/300 = 75.3%.
3. [measured] Controls on the blind decode: the true key ranks 1 of 5,001 at seed 20261112 and 1 of 5,001 at seed 7. 0 of 10,000 class-preserving shuffles reached the true score (best shuffle -3.53 against true -2.88 per character; ours -2.63).
4. [measured] Combined N1 + N2 + N3 + N4 + N5: 56 of 56 records R8090 to R8145 now have a blind reader. 54,259 / 56,939 = 95.29% (was 53,560 / 56,216 = 95.28% over 55 records). The total is not the headline; every record is in S5_combined/combined_v1.1.tsv.

## Inputs and checks

1. [measured] BLIND_N5 v1.0 SHA-256 590b92fe...ea468ec3 equals its stamp manifest 53e26323...faa25e; 4 of 4 RFC 3161 tokens verify. The reader opened only the image, its own output folder and the BLIND_N4 file (layout only) in stage A.
2. [measured] pkg/naples1745: all 817 files pass `sha256sum -c` against stamp manifest ea3a6732...2536ede; its 4 RFC 3161 tokens verify. The three key JSON hashes equal the commitment in KEY_WITHHELD.md s.2. The decode and controls scripts assert those hashes again before loading a key.
3. [measured] Parser: every N5 line count matches the reader's own count (parse_check_N5_v1.0.txt has no MISMATCH line). Ours 722 figures, blind 715.
4. [measured] Decode validation: blind tokeniser mirror equals tok.py; blind words mirror equals the frozen decoder (68 words); ours mirror equals the decoder on the frozen file; ours 300 units equal the ledger's 300.
5. Method: M0_method/NAP-CMP-25 method declaration v1.0 (stamped before any run). Scripts are the NAP-CMP-24 N4 scripts with nap5.py (input file and record table only) and suffix _N5_v1.0. combined_v1.1.py adds the N5 source to combined_v1.0.py.

## R8102

| record | set | compared | agree ([a\|b]) | differ | only ours/blind | unread | sign | verdicts our/blind/can't tell | agreement | first pass S | in-key % ours/blind | vocab-word % ours/blind | ranks |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R8102 | N5 | 723 | 699 (5) | 15 | 8/1 | 0 | 0 | 5/4/15 | 96.68% | 75.3% | 76.3/78.2 | 23.3/20.1 | 1, 1 |

1. [measured] Arithmetic: 699 + 15 + 8 + 1 + 0 + 0 = 723. Verdicts 5 + 4 + 15 = 24 = 15 + 8 + 1.
2. [measured] Disagreement pattern (S2_disagree/disagreements_N5_v1.0.tsv): 5 of the 15 DIFFER columns are our 1 against blind 7, and 3 of the 8 ONLY_OURS columns are our 1. The reader warned that this hand has a short ')'-shaped stroke that they read as 7; a 1/7 confusion on that sign is the likeliest single cause. Others: 7 against 3 (2), 3 against 5 (2), single cases.
3. [measured] The reader's 7 doubt marks: 1 sits on a DIFFER column (L03 pos 34, [5|8] against our 6); the other 6 agree with ours (5 of them as [a|b] matches, the AGREE_AB count).

## Combined (S5_combined/combined_v1.1.tsv)

1. [measured] 56,939 = 56,216 (N1 to N4, from NAP-CMP-24 stamped outputs, not re-run) + 723 (N5). 54,259 = 53,560 + 699. 54,259 / 56,939 = 95.29%.
2. [measured] Records under 90% are unchanged: R8092, R8105, R8107, and R8130*, R8138*, R8140* (* sign convention). R8102 is not among them.
3. [measured] Coverage: 56 of 56 records R8090 to R8145; none without a blind reading.

## Limits

1. No image was opened in stage B. Every slip verdict is by rule and provisional.
2. [sourced] The package already holds an earlier blind transcription that covers R8102 (work/S2_BLIND/blind_tx_v1.0.txt, compared in S2_BLINDCMP). It was not opened in stage A and is not used here. BLIND_N5 is the first blind reading of the whole page in the NAP-CMP series.
3. [sourced] 22 units of R8102 (two lines) were a held-out fragment in S2_01; the rest is held out for key v1.0 (S2_03b RESULT s.87).
4. Run log: the S1_align folder was stamped, then the decode created a Python cache there; the cache was removed and S1_align stamped again (the earlier stamp is kept in stamps_prev_1). Each step ran once.
5. Check tool: no Cyphersolver checker applies to an internal comparison. The checks are the script assertions, the validation file and the parser check.

## Stamps (stamps/stamp.sh; each 4 of 4 RFC 3161 verified; OpenTimestamps submitted)

1. BLIND_N5: 53e26323...faa25e, 23:07:35Z (before stage B).
2. M0_method: fdaa81ea...b400d4, 23:09:00Z (before any run).
3. PRIVATE_KEY 0a151b50...8432d4 23:09:38Z; S3_decode ca99474d...891c77 23:09:42Z; S2_disagree 7c4f91d9...42cc 23:09:51Z; S4_flags dc5fb54b...6c6c 23:09:53Z; S3_controls 67979cda...5e25 23:10:07Z; S5_combined a7097e82...89d4 23:10:16Z; S1_align 08d670f0...3d81 23:10:26Z (cache removed; first S1 stamp f2cca85f...2f09).
4. This RESULT and the whole folder: top-level stamps/ (made after this file was written).

AI-checked; no person has checked this by hand.
