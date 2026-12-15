# PREREG-G261 — Grubbe 30 Oct 1632: fresh test of the key of PR #1187 on the end of the letter (image 261) (03/12/2026, fil 🔓, agent Opus 5.5, no API, no browser)

Frozen (sha256 in HASHES-PREREG-G261.sha256 + freetsa) BEFORE any key is applied to 261. One execution of `measure_g261.py`, output -> MESURE-G261.txt.

## Frozen inputs
- `key-PR1187.tsv` = `targets/grubbe1632/dudout/key.tsv` at commit 28afbb9612 (branch dudout/grubbe1632, already pushed to the fork, PR #1187). sha256 20d69fbb…1ab1. **No value added or changed after reading 261 or the sheet.** 1253 stays unvalued.
- `TRANS-261.json`: the cipher of 261 (end of the letter, after the last groups of 260), two passes, frozen 23:03:38 GMT (freetsa). Never used to build the key: the key was made from 259 glosses, Salvius 1633 and the sense of 260 only.
- `GLOSS-263.json`: the plaintext letters written by a later decipherer under the same groups on the sheet 262r-263-264l ('75a', '75b'), frozen 23:09:00 GMT (freetsa). Independent of our key (not made by us).

## What I saw before this freeze (declaration)
- The sheet 262-264 at preview size (1400 px) before transcribing 261, then at full size for GLOSS-263 (after TRANS-261 was frozen). So I know the sheet's plaintext of this passage; this cannot change the key (frozen and public), but the cipher transcription was not blind to the sheet at preview level.
- I noticed while reading the sheet that its group numbers differ from TRANS-261 in at least 2 places (sheet 47 where I read 97 at the start of line 4; sheet 74 where I read 79 at the end of line 5). TRANS-261 is NOT corrected (frozen); these positions count against the key.

## Measure (one)
- D = decryption of the letter groups of TRANS-261 (int < 100 and '?'; nomenclators >= 100 and word codes rr/dg dropped; key nulls 88/94/99 dropped) with key-PR1187. A code with value '-' or absent, and '?', give no letter (never equal).
- Values with alternatives (57 v/w, 61 y/ü, 64 o (u), 74 a (e)) = set of letters; a match if the sheet's letter is in the set.
- Normalisation of both sides: å ä -> a, ö -> o, ü -> y, v -> w, j -> i.
- P = letters of GLOSS-263 in order (rule in that file).
- Global Needleman-Wunsch alignment D/P (match +2, mismatch -1, gap -2). **A = matched letters / length of P.**
- Controls: 200 keys = permutations of the value-sets of key-PR1187 over the same letter codes, seed 20261203, same procedure (same coverage).
- **PASS if A >= 0.85 AND A >= best control + 0.30.**
- **Volume: about 172 letters, below 300: the result is indicative only, not a full validation (declared before).** Not counted in the 95 % rule.

## Scope
A PASS shows that the key of PR #1187 (glosses + Salvius 1633 values + values from the sense) decrypts cipher it has never seen, in agreement with an independent decipherment. A FAIL shows that some of the non-gloss values are wrong. 259/260 (spent) are not touched.

## Forbidden
No second run; no change to the key, TRANS-261, GLOSS-263, the script or the thresholds after the output. Corrections = dated ADDENDUM only.
