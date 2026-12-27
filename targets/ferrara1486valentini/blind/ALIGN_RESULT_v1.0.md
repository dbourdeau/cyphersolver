# RESULT v1.0: ALIGN-FER-01, 25 Dec 2026. Our R1119 transcription against the blind reader's (DECODE R1119)

## Bottom line
1. The two readers agree on 114 of the 132 positions where both sides have a sign: 86.4%. Without the two marker signs it is 112 of 130, or 86.2%. Counting the one-sided positions as well, it is 114 of 146 = 78.1%. [measured]
2. Our frozen key run once on the blind transcription gives S 97 / E 31 / N 10 of 138, which is 70.3% (75.8% of the 128 signs that are in the key). Our own transcription scored 80.4% against the same slip reference. [measured]
3. The gap is mostly in row F (9 of the 17 disagreements) and in the signs the key already listed as risky: the b-family (b / d6 / bv) and the crossed-S t sign (S5). [measured]
4. Check tool: there is no project check tool for this task. The label map stamp verified 4/4 RFC 3161.

## Inputs
1. Ours: out/CMP_FER_01/freeze_tx/TX_R1119_v1.0.txt (md5 99e603cfebc7b59b0f304a2ce692c4d8), 138 tokens including the OVAL and BOX markers.
2. Blind: out/BLIND_FER_01/BLIND_TRANSCRIPTION_v1.0.md, 138 positions excluding markers M1 and M2 (140 with them), 2 marked "?". The tokens were parsed from Section 4 by script, with clear text in braces dropped.
3. Label map: out/ALIGN_FER_01/map/LABEL_MAP_v1.0.tsv, md5 8cdce5042bae8944ca93268adcb7de8e, frozen 2026-12-25T03:15:42Z, stamped before alignment (manifest sha256 d0b5faa3000b8c12be7eab37059c94cb1b907474fd0776a6877f3d5c796b4a51; Sectigo, FreeTSA, DigiCert and GlobalSign all VERIFY OK; OTS submitted).
4. How the map was built: from the two shape descriptions, checked against the blind reader's crops in the workspace (cipher_block_full_res.png, row1). The Mac images were not opened because the workspace crops were enough. The mapper could see both transcriptions while mapping, which is unavoidable here. Nine map lines are marked weak: S04, S23, S24, S27, S29, S30, S34, S42 and S44.
5. Script: out/ALIGN_FER_01/align.py (Needleman-Wunsch per row, match +2, "?" 0, mismatch -1, gap -2). Full output: out/ALIGN_FER_01/align_output.txt.

## Alignment counts (per row)
| row | blind | ours | agree | disagree | unclear (?) | blind only | ours only |
|---|---|---|---|---|---|---|---|
| A | 33 | 34 | 31 | 1 | 0 | 1 | 2 |
| B | 8 | 7 | 5 | 1 | 1 | 1 | 0 |
| D | 43 | 44 | 39 | 4 | 0 | 0 | 1 |
| E | 25 | 26 | 22 | 2 | 0 | 1 | 2 |
| F | 26 | 27 | 17 | 9 | 0 | 0 | 1 |
| G | 5 | 0 | 0 | 0 | 0 | 5 | 0 |
| all | 140 | 138 | 114 | 17 | 1 | 8 | 6 |

Arithmetic:
1. Agree: 31+5+39+22+17 = 114. Disagree: 1+1+4+2+9 = 17. Unclear: 1, the blind "?" at B7. The second blind "?" (G1) falls in a blind-only row.
2. Blind columns: 114+17+1+8 = 140 (138 + 2 markers). Ours: 114+17+1+6 = 138.
3. Both-sided: 114+17+1 = 132, so 114/132 = 86.4%. Without the markers: 112/130 = 86.2%. All columns: 132+8+6 = 146, so 114/146 = 78.1%.

## Every disagreement (row, position index from 0 within row incl. markers; blind label -> mapped; ours)
1. A ours#20: ours i1, blind nothing. This is next to the blind "{premer}" clear-text boundary.
2. A b#27/o#28: blind S23 (->T), ours Yh.
3. A ours#31: ours sg, blind nothing.
4. A blind#32: blind S27 (->i1), ours nothing. This is the end of row A.
5. B b#1/o#1: blind S04 (->t), ours T.
6. B blind#7: blind S17 (->o), ours nothing. This sits after the blind "?" at B6.
7. D #8: blind S34 (->I1), ours i1.
8. D #16: blind S07 (->3), ours S5.
9. D #26: blind S24 (->bv), ours v.
10. D ours#34: ours i1, blind nothing. This is the blind "6 · 6" spot, where the blind reader recorded clear punctuation.
11. D b#34/o#35: blind S06 (->d6), ours b.
12. E ours#8: ours i1, blind nothing. This is the blind "{·}" punctuation.
13. E ours#17: ours o, blind nothing.
14. E b#17/o#19: blind S17 (->o), ours sg.
15. E b#19/o#21: blind S07 (->3), ours o.
16. E blind#24: blind S45 (circled sign), ours nothing. We read this as clear text.
17. F #1: blind S12 (->sl), ours S5.
18. F #2: blind S02 (->p), ours f4x.
19. F #6: blind S06 (->d6), ours b.
20. F #7: blind S42 (->Bl), ours S5.
21. F #8: blind S16 (->8), ours gl.
22. F #10: blind S24 (->bv), ours b.
23. F #22: blind S13 (->q), ours q9.
24. F #23: blind S08 (->I1), ours L.
25. F #24: blind S42 (->Bl), ours S5.
26. F ours#26: ours f4x, blind nothing.
27. G 0-4: blind "S46 ? S22 S09 S38". We read row G as clear text, and the blind reader also doubted these signs (notes 7 and 8).
Items 2, 5, 7-9, 11, 14, 15 and 17-25 are the 17 substitutions. Items 1, 3, 10, 12, 13 and 26 are the 6 ours-only columns. Items 4, 6, 16 and the 5 positions of 27 are the 8 blind-only columns.

## Frozen key on the blind transcription (one run, no emendation)
1. Method: blind label -> our label (frozen map) -> frozen key value (CMP_FER_01 decode.py KEY). Each blind token is scored against the slip letter (controls.py EXP) at the our-token column it aligns to. Blind-only tokens have no reference letter and count as E if they are in the key. Markers are excluded, as in the blind's 138.
2. Result: S 97, E 31, N 10, so 97+31+10 = 138, and 97/138 = 70.3%. In-key: 97/(138-10) = 97/128 = 75.8%.
3. The N count of 10 is S10 (PHI), S15 (EQ) x4, S44 (YCROSS), S45, S46 and "?" x2.
4. Output by row: A intendola[S10]firm[S15]cuondqucatiminuue; B eeiuue[?]u; D [S44]ilCONceblrnardinomadictolaintr[S15]laddtrigonio; E nonpass[S15]ruincemiaiudocati[S45]; F einouodlcoioprat[S15]leintrlla; G [S46][?]aao.
5. Against ours: 80.4% (111/138) on our transcription against 70.3% (97/138) on the blind. The words "intendo la", "conte Bernardino me ha dicto la intrata de Strigonio" and "non passare" come through on the blind reading too. Most of the drop is in row F.
6. Caveat: the scoring goes through our own alignment to the slip. Both the map and that alignment are single-reader.

## What it means
1. Independent shape reading supports our segmentation (only 14 one-sided columns, 8 of them in places the blind reader itself marked as clear text or doubtful) and most sign identities.
2. Row F needs a fresh look at a better image before filing: our S5, b and f4x against the blind S42, d6/bv and p.

AI-checked; no person has checked this by hand.
