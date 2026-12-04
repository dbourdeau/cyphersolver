# Timestamp tokens

Each folder holds the MANIFEST.sha256 that was stamped, the RFC 3161 query and replies (Sectigo, FreeTSA) and the OpenTimestamps receipt. Verify a reply with `openssl ts -verify -data MANIFEST.sha256 -in MANIFEST.sectigo.tsr -CAfile <tsa chain>`. Then check that a shipped file has the sha256 listed in the manifest. Files listed in a manifest but not shipped are working files (earlier key versions, logs, notes) kept back because they draw on unpublished material or are superseded.

| stamp | label (from STAMP_LOG) | manifest sha256 (first 16) | files in manifest | of which shipped here (same sha256) |
|---|---|---|---|---|
| s01_heldout_draw_v1 | jablonowski63 survey + held-out draw (132R, 036L) | e21f9ea0c8d826e1 | 6 | 6: FREEZE_HELDOUT.txt, HELDOUT_DRAW.txt, SURVEY_63.md, draw_heldout.py, pages_C.txt, pages_G.txt |
| s02_tx_heldout_v1 | jablonowski63 held-out transcriptions s132R s036L + scorer_B, before decoding | 68521b4a05711984 | 4 | 3: s036L.txt, s132R.txt, scorer_B.py |
| s03_result_v1 | jablonowski63 key_B_v1 held-out result s132R 69/122, s036L 39/69, rank 1 | 5ff2b0c38105535a | 2 | 2: heldout_s036L_score.json, heldout_s132R_score.json |
| s04_tx_heldout_v2 | jablonowski63 held-out v2 transcriptions s024L s216R before decoding | 24bb14950cfa9241 | 3 | 2: s024L.txt, s216R.txt |
| s05_result_v2 | jablonowski63 key_B_v2 held-out: s024L 192/262=73.3%, s216R 46/69=66.7%, rank 1 both seeds | 1c1d3c6a0f675c3b | 2 | 2: v2_heldout_s024L_score.json, v2_heldout_s216R_score.json |
| s06_No12_decode | jablonowski63 No 12 (19 May 1792) transcription, decode with key_B_v2, reading v1 | ece06fdfc549d5c3 | 11 | 3: CIPHER_s183R.txt, CIPHER_s184L.txt, CIPHER_s184R.txt |
| s07_No12_s185_s186 | jablonowski63 No 12 s185 (frozen 15:19Z, before clear copy seen) and s186L (after) transcriptions + v2 decodes | 81d63c363d488345 | 9 | 2: CIPHER_s185L.txt, CIPHER_s185R.txt |
| s08_No12_test | jablonowski63 No 12 test vs Warsaw clear copy s187-188: 334/481=69.4% strict S+P, rank 1 both seeds | 80ca191fe8cbdcfa | 5 | 2: CLEAR_No12_s187_s188.txt, TX_No12_test.txt |
| s09_pairs_list | jablonowski63 PAIRS_1792 (5 usable pairs) + full-size scan md5s s146-s188 | 7ec4531b557a8f12 | 3 | 1: PAIRS_1792.tsv |
| s10_key_v3 | jablonowski63 key_B_v3 (unit-63 training only) freeze, before any 1792 pair transcribed | d6023954e29cb52b | 12 | 7: build_key.py, em_align_ab.py, key_B_v3.tsv, scorer_B.py, spent_s024L.txt, spent_s216R.txt, v3_align.tsv |
| s11_blind_cipher | jab_pairs_cipher | 76ce31b2f588da4d | 6 | 6: D1.txt, D2.txt, D3.txt, D4.txt, D5.txt, NOTES.md |
| s12_blind_clear | jab_pairs_clear | fe5432b961812638 | 6 | 6: K1.txt, K2.txt, K3.txt, K4.txt, K5.txt, NOTES.md |
| s13_pairs_build_frozen | jab_pairs_frz | 9618bb2d8eb930e0 | 7 | 7: FREEZE_PAIRS_SCORE.txt, build_tx.py, pair1.txt, pair2.txt, pair3.txt, pair4.txt, pair5.txt |
| s14_pairs_results | jab_pairs_results | 97e94e671db224ce | 10 | 10: log1.txt, log2.txt, log3.txt, log4.txt, log5.txt, res_pair1_score.json, res_pair2_score.json, res_pair3_score.json, res_pair4_score.json, res_pair5_score.json |
| s15_blind_digits_rescore | jab_blind_rescore | 96d1b6a9e9f56656 | 14 | 5: s024L.blind.txt, s024L.blinddigits.txt, s216R.blind.txt, s216R.blinddigits.txt, scorer_B.py |
| s16_audit_fix_4dec2026 | jablonowski1791 PR #1238 fix-up: per-despatch figures (No 9 63.9 below 65) beside pooled 69.8 in NOTES and profile (4 Dec 2026) | 3cae2f94f12bf0b9 | 2 | 2: NOTES.md, profile.json |
| s17_audit_should_fix_4dec2026 | jablonowski1791 PR #1238 should-fix: 65 line source, frozen machine paths, Transcription doubts, 27 Nov protocol note (4 Dec 2026) | 7040dad4ddc5c4b4 | 2 | 2: NOTES.md, profile.json |

The label of s10 is reworded in the shipped STAMP_LOG (it named the external page left out of key v3); labels are not covered by the tokens. `key/key_B_v3_as_frozen.tsv` is the key as stamped in s10; `key/key_B_v3.tsv` is the same rows with the evidence column added.
