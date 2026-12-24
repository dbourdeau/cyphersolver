# NAP-CMP-24 method declaration v1.1, 24 Dec 2026 (written and stamped BEFORE any comparison or decode is run)

Project P-CIPHER. Target: Naples letters, BL Add MS 20620, DECODE R8090 to R8107.
This is the NAP-CMP-23 method declaration v1.0 (out/NAP_CMP_23/M0_method, stamp manifest 3fd12858...4099ad) carried over for BLIND_N1, with the changes listed in section 9. Where this file says nothing new, v1.0 applies word for word.

## 1. Inputs (read only), with SHA-256, checked before this file was written

1. out/BLIND_N1/blind_figures_v1.0.txt (17 records: R8090 to R8107 less R8102): c934b414584c012a30c846a9b16c4c04db86a9eb083a6dfbc3b9241903164ee5. Equals its own stamp manifest (manifest SHA-256 7cf959e61c6d8c84e1cc7eec75f8dbd3aa8adfc5472c2b9b5d943ecee113fec6; 4 of 4 RFC 3161 tokens verify).
2. R8102 is not in BLIND_N1. Our S2_03b transcription of R8102 exists and is not compared here.
3. pkg/naples1745, stamp manifest ea3a6732aaab03a1ec98546bcd732870f2b9eb98d7f63dd5dae511ff42536ede (817 files). `sha256sum -c` on all 817 files passes; the four RFC 3161 tokens verify; the three key JSON hashes equal the hash commitment in KEY_WITHHELD.md s.2 (A v1.0 a7ba600e..., A v1.1 24779a62..., B/C v1.0 552b06a6...). Each script checks the key hashes again before loading a key.
4. For the combined table only: the stamped NAP-CMP-23 outputs (folder manifest 79adb361...; S1_align 810b169c...; S3_decode f6590122...; S3_controls 48536813...), used as they stand, not re-run.

## 2. Our side per record: the frozen FIRST transcription of the figure of record (ledger_per_letter_v1.0.tsv)

1. R8090, R8091, R8092, R8107: S2_04 T1 raw files; key A v1.1; decoder work/S2_04/D1_decode/decode_v1.1.py (its own lone-digit rule: any flagged lone digit is a mark); frozen tokenised file "S2_04 transcription v1.0 23Dec2026.txt" (SHA-256 a86c2291...). Held out.
2. R8094, R8095, R8096, R8098, R8099, R8101, R8103, R8104, R8105: S2_03b T1 raw files; key A v1.0; decoder work/S2_03b/D1_decode/decode_v1.0.py; frozen S2_03b transcription v1.0. Held out. The S2_04 re-read of R8096 (T2_reread_v1.1) is not used.
3. R8093, R8097, R8100, R8106: S2_BC T1 raw files; key B/C v1.0; decoder S2_BC/D2_decode decode_v1_0.py with common2.parse. These are TRAINING letters of key B/C (no first-pass figure; any decode test is biased towards ours). R8093 page 2 (gutter-damaged) is tokenised line by line on both sides, as the frozen decoder does for ours.

## 3. Blind side (BLIND_N1)

1. Record and page: "=== R.... ... (IMG_R...._I....._Pn ...) ===" header; the page name is the image suffix (P, P1, P2 ...).
2. Figure lines are "Lnn [n] ..."; [n] is the reader's count. Indented "note" lines, the SUMMARY, TOTAL lines and the whole "RE-READ AT HIGHER ZOOM" list at the end are dropped (its changes are already applied in the body, per the file's own header). (Round-bracket notes) on a figure line are dropped. {Braces} on a figure line are kept as clear-text/sign marks (as for N3); figures inside braces (e.g. "struck out: 4 6 6") are not figures.
3. Symbols as v1.0 s.3.2: digit; d[?] doubtful; x[?] unreadable; [a|b] either/or. N1 has no a-sign.
4. Parser check as v1.0: every line's parsed count must equal [n]; mismatches are reported, not fixed.

## 4. Alignment (step 1)

As v1.0 s.4, with one change: a page transcribed by only one side (or with no figures on one side) is left out of the alignment and reported with its figure count. Expected cases: R8092 page 1 (blind only; our first transcription did not read the verso; the reader notes it is partly mirrored show-through); R8107 page 2 (blind reader gives 0 figures: show-through only). If the remaining page sets still differ, the record is aligned as one stream, as in v1.0.

## 5. Disagreements (step 2)

As v1.0 s.5. Additionally: for R8105 the reader flags that this hand's Z-form 3 may systematically be 7. The count of R8105 DIFFER columns with blind 3 against our 7, and the agreement if they were counted as agreeing, are reported beside the record. Nothing is changed.

## 6. Decode of the blind transcription (step 3), ONCE

As v1.0 s.6, with the keys and decoders of section 2. Read figures (in-key %, vocab-word %) are computed on the pages both sides transcribed. A blind-only page (R8092 P1) is decoded in the same single pass and reported on its own line; it has no "ours" to compare. Controls as v1.0 s.6.4 (5,000 class-preserving key shuffles at seed 20261112 and at seed 7, metric it-cinquecento mean log-probability per character), on the common pages, plus the blind-only page on its own line. Blind decoded text stays in out/NAP_CMP_24/PRIVATE_KEY/.

## 7. Flags (step 4)

As v1.0 s.7: every record under 90.0% agreement flagged; 90.0 to 91.0% listed as NEAR.

## 8. Combined table (step 5)

All records of N1 (this task) and N2 + N3 (NAP-CMP-23, as stamped), one row each, in record order, then the total. R8102 (no blind reading here) and R8130, R8137, R8140 (compared earlier in S2_BLINDCMP with another method) are named as absent.

## 9. Changes from v1.0, in one place

1. Inputs: N1 instead of N2 + N3; records and stages as section 2.
2. N1 parser rules (section 3).
3. One-side-only pages left out of the alignment (section 4).
4. S2_04 decoder lone-digit rule mirrored in the indexed tokeniser; R8093 P2 per line on both sides.
5. R8105 3-versus-7 sensitivity reported (section 5).
6. Combined table (section 8).

## 10. Rules

python3 -I (the controls script imports the shared lang package by path from the Cyphersolver checkout, as in v1.0); nothing sent; scratch under $TMPDIR deleted; each step folder stamped with stamps/stamp.sh (need 2 of 4 RFC 3161) as it is finished. No key value and no decoded text in any file outside PRIVATE_KEY/.

AI-checked; no person has checked this by hand.
