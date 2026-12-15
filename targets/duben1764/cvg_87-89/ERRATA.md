# Errata

## 2026-12-09: three words in the clear witness (images 85-86)

Daniel Bourdeau (Cyphersolver issue #1389) checked the full-size image 86 and found three words in `documents/85-86-swedish_v2.txt` that do not match the fair copy. The aligned Swedish reading in `documents/swedish.md` already had them right.

| Line | v2 (wrong) | Corrected |
| --- | --- | --- |
| 86L.04 | offra | göra |
| 86L.07 | giorde | gorde |
| 86R.09 | de | ei |

The corrected witness is `documents/85-86-swedish_v3.txt`. `documents/85-86-swedish_v2.txt` is kept unchanged because it is a frozen input of the verification record (its SHA-256 is pinned in `evidence/`).

Effect on the published checks, recomputed with the corrected witness: all frozen-key hit counts, null controls, p-values and the LIS/Kendall's tau ordered-alignment figures are unchanged. Only the SequenceMatcher similarities move slightly: 0.5626 -> 0.5643 (88L01-88R12) and 0.7941 -> 0.7954 (87L01-88R12). No reading in `swedish.md` or `english.md` changes.
