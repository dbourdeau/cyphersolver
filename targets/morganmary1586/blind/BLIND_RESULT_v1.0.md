# BLIND-MQS-02c RESULT v1.0 25Dec2026 (P-CIPHER, INTERNAL). Blind second reading of TNA SP 53/17 no.32 f.217 (DECODE R3884 P4)

## Bottom line
1. Blind transcription agrees with MQS-CMP-02 on 353 of 370 units: 2x353/(370+370) = 706/740 = 95.4% [measured: compare/ALIGN_OUT_v1.0.txt].
2. Their frozen key, run once on my transcription: S 311, E 36, N 15 = 311/362 = 85.9% S (theirs 87.3%, 316/362). Valued units 311/347 = 89.6% (theirs 91.6%). Nulls 8 [measured: compare/DECODE_ONCE_OUT_v1.0.txt].
3. The 87.3% survives a blind reading within 1.4 points. Glosses were visible to me too (low influence, see 6).

## Block definition (one-line offset, read this)
4. I took the cipher row containing y=1400 ("2 5 - 3 / 8 ...", y1392-1440) as block line 1 and transcribed lines 2-6 (y1447-1495, 1500-1548, 1555-1603, 1610-1658, 1662-1710), plus line 1 for context. MQS-CMP-02's "lines 2-6" (H1-H5) are my L1-L5: their H1 is the row at y~1400. So the comparable block is my L1-L5; my L6 (73 units, y1662-1710) has no counterpart and no reference text.
5. Decision made before any score: the single decode is run on L1-L5 (the lines the reference covers). L2-L6 was not run; it would score L6 against nothing.

## Exposure
6. Interlinear glosses were visible; I did not read them for content or use them to choose signs. They influenced only my treating '+' marks and overbars as non-cipher. Estimate under 5% of tokens touched, none decided by gloss content. Not glosses-masked.
7. Frozen and stamped before opening MQS_CMP_02: blind/ manifest 8c8865c1a405f094dda86d050bd418c691e9ed91f353effe6144a72ba7f52f7c, 2026-12-25T04:08:13Z, RFC 3161 4/4 verified, OTS submitted.

## Label map (compare/LABELMAP_v1.0.tsv)
8. 32 of my labels map one-to-one onto theirs (SL=E, DS=HH, TL=SS, I=1, Z3=3, LP=SH, LB=FH, W2=OM, B=DBL, H=UNK:hbar, HY=UNK:hhook, FX=UNK:dagger ...). Exceptions: my PX = their "7 RHO" (split); my "DL GM" after LB = their single UNK:Hbar; my B at L5 start = their UNK:beta; my VX (L6 only) has no counterpart.

## Alignment per line (difflib on label sequences, 2M/(a+b))
9. L1~H1 156/160 = 97.5%; L2~H2 138/143 = 96.5%; L3~H3 134/142 = 94.4%; L4~H4 134/142 = 94.4%; L5~H5 144/153 = 94.1%. Total 706/740 = 95.4%. Check: 156+138+134+134+144 = 706; 160+143+142+142+153 = 740.
10. Disagreements (17 units unmatched each side): short stroke I vs slash E x4 (I read short strokes where they read "/"); DL G vs UNK:Hbar x2 (label-set, same sign); EPS vs c x2 (I saw an e-like sign); o vs DOT; CO vs DOT x2; I vs G; B vs UNK:beta (label-set); two signs they have that I lack in L1 (3, 1); one E in L3 and one E/DOT in L4-L5 present on one side only.
11. Label-set artefacts (Hbar x2, beta x1) are not reading differences: 3 of the 17.

## Single decode
12. Inputs (md5 checked against their RESULT): KEY_MORGAN_v1.0 3e86fa75a208519a737dacfd27edec81; decode_once.py 0394d2d381d0519912bc5b0fe78e9997; ref 53db17cd6789a68ed2df7f40fe6da9d8. My mapped input: compare/MINE_MAPPED_L1toL5_v1.0.txt. Run once, 2026-12-25T04:08:52Z.
13. Result: S 311, E 36, N 15; base 362; 311/362 = 85.9%. Against theirs: S -5, E +7, N -2. Extra E come mostly from my I-for-E strokes (decode o for e) and EPS-for-c (decode r either way, but placement differs) and the DL G split (k i for Howard).
14. Check tool: none exists for this folder (not a Cyphersolver target). The decoder run is the check: 311/362.

## Limits
15. One blind reader, AI only; glosses not masked; one block; label boundaries are mine and the map was made after seeing their labels (mechanical, recorded).

AI-checked; no person has checked this by hand.
