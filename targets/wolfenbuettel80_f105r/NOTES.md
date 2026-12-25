# Notes — Wolfenbüttel Cod. Guelf. 80.4 Aug. 8°, f. 105r (Cat. #3897)

Status: read in part (48/48 cipher signs mapped = 100.0%, 47/48 exact = 97.9%, 6/9 cipher words exact + 3 marked = 0 silent diffs; uses unchanged `targets/wolfenbuettel80/key.tsv`).

## Cipher system and transcription refinements

This separate 8-line Latin alchemical recipe on f. 105r uses the exact same monoalphabetic substitution alphabet recovered on f. 103v (`targets/wolfenbuettel80/key.tsv`, 16 supported signs). Only 12 of those 16 supported signs occur on f. 105r (`2, 4, 5, 6, 7, 8, 9, B, D, K, T, V, y` — 13 signs, 0 unknown signs).

High-resolution 2× zoomed inspection of HAB image `00221.jpg` resolves the previously open/smudged groups on lines 4–6:
- **Line 4 (`L04a`, `L04b`)**: Clear initial `f` followed by `T 9 D` (`iat` -> `fiat`), colon, then `y V 6 4 7` -> **`solem`** (*Solem*, gold — the fourth glyph is unmistakably `4` = `e`, identical to the `4` in `salem` directly above it, correcting the preliminary `solum` guess in `wolfenbuettel80/NOTES.md`).
- **Line 5 (`L05a`, `L05b`, `L05c`)**: Clear `sepe`, then `9 B y V` (`arso`, roasted/calcined), colon, `4` (`e[t]`, beside a smudge), then `y V 6 K T D` (`soluit`) followed by a curved `-ur` abbreviation with overbar -> **`soluit[ur]`** ("is dissolved").
- **Line 6 (`L06`)**: Clear `fiat`, then `y K 6 8 K B` (`sulpur`), followed by faint clear `albus et [rubeus]`.

## Transcription doubts

- **L01 `mercuri[u]m` (`7 4 B 2 K B T 2 7`)**: The penultimate glyph lacks the clear horizontal crossbar of `K` (`u`) and reads `2` (`c`), yielding literal `mercuricm`; marked `mercuri[u]m` in `reading.md`.
- **L05b `e[t]` (`4`)**: Stands beside a dark ink smudge; the cipher glyph `4` (`e`) is clear, while the second letter or abbreviation stroke of `et` is obscured by the smudge.
- **L05c `soluit[ur]` (`y V 6 K T D` + `-ur`)**: The six cipher signs `y V 6 K T D` (`soluit`) are clear; the final mark with an overbar is a standard medieval Latin `-ur` abbreviation rather than cipher letters.
- **Clear-text tail of L04 and L06**: The faded clear-text Latin words after `solem` on L04 and after `albus et` on L06 are heavily abraded on the leaf; they are outside the cipher groups.

## Remaining gaps

- No cipher signs on f. 105r remain unmapped (48/48 mapped under the unchanged supported key `key.tsv`).
- Two faded clear-text words at the right ends of lines 4 and 6 remain partially illegible due to ink abrasion.

## Escalation

- [x] Full-resolution HAB scan `00221.jpg` (f. 105r) downloaded and inspected at 2× zoom alongside `00218.jpg` (f. 103v).
- [x] Verified unchanged `targets/wolfenbuettel80/key.tsv` reproduces 47/48 signs exactly with 0 silent replay diffs and passes 5,000-trial non-circular Latin control (`control.py`).
- [ ] No further escalation required; ready for verification and PR submission.
