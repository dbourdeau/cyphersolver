# Worklog: targets/kassel1594 (Catalogue #11858)

## 2026-12-23
- Verified catalogue #11858 (`Kassel, UB, 4° Ms. chem. 60[5,2`, f. 1r) has zero open/closed GitHub issues, PRs, or existing target folders.
- Fetched native 4312×5433 ORKA Kassel IIIF region crop (`00000009.tif`) of the six-line cipher heading at the top of f. 1r, plus ORKA image 258 (`f. 125v`) to check the digit key table noted in vetting (confirmed unrelated 9-digit vowel/consonant table).
- Created 2× micro-zoom comparison sheets and `(R - B)` blue-channel enhancement of the faded right edge of Line 1 (`brauc?h?`).
- Resolved the left baseline loop of `[OMEGA]` (`t`), removing an initial false split before `t` in `solt`, `golt`, and `gibt`, and separated the vertical descender of `y` (from `Ein` on Line 2) passing through `[C_REV]` (`e`) in `werffen` on Line 3.
- Recovered the complete 19-letter (+ 2 capital forms) 1:1 monoalphabetic substitution key ciphertext-only (`key.tsv`), written deterministically via `decode.py` to `decryption.txt` and `validation.tsv`.
- Ran offline 2,000-permutation control (`control_test.py`) against `lang/lexicons/de.json.gz`: `25/26` exact German lexicon hits (`z = +10.72`, `0/2000` beats) and 4-gram LM `z = +10.46` (`0/2000` beats, `p < 0.0005`).
- Prepared `reading_de.md`, `translation_en.md`, `NOTES.md`, and `profile.json`, and ran all CypherSolver local validation checkers.
