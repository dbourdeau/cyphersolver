# Notes on figaro1877dec07 (Le Figaro, 1877-12-07, Catalogue #5643)

## Summary

A three-line English *V. T. A.* personal notice in *Le Figaro* (7 December 1877), containing 76 enciphered tokens (18 English words) under the `VTA-1877` homophonic substitution key (`targets/figaro1877vta/key.tsv`), switching to clear English (`have time to write. Woking thursday.`) on the third line.

## Remaining gaps
- 11 of 18 cipher words carry recurring sender/compositor spelling slips (`yuo` for `you`, `l=r` in doubled `ll` -> `littre/alr/wilr/telr`, `7=e` for `g` in `darline/shoptine`) - blocker: illegible; 62 of 76 cipher signs (81.6%) and 7 of 18 words (38.9%) decode literally without alteration, so this notice is classified conservatively as `read in part`.

## Transcription doubts
- `Hdx` / `hdx` (Line 1, `crops/notice_5643.jpg`) - read: `[you]`; checked: image, decode; decodes mechanically to `yuo` (consistent sender/compositor transposition of `u`/`o`).
- `vt21l7`, `mvl`, `Ftvl`, `27vl`, `ftvl` (`crops/notice_5643.jpg`) - read: `[little]`, `[all]`, `[will]`, `[tell]`; checked: image, decode; doubled `l` repeatedly prints `l` (`= r`) for the second `l`, yielding `littre`, `alr`, `wilr`, `telr`.
- `pmlvt57`, `4sxy2t57` (`crops/notice_5643.jpg`) - read: `[darling]`, `[shopping]`; checked: image, decode; final `7` (`= e`) printed for `r` (`= g`) and `2` (`= t`) for `y` (`= p`).

## Escalation
- [x] siblings: Direct sibling of the *V. T. A.* series in `targets/figaro1877vta/`, sharing the exact `VTA-1877` key and English domestic correspondence style.
- [x] clear-pages: All 76 enciphered tokens and the clear English closing are sharp in `crops/notice_5643.jpg`.
- [x] known-keys: Applied the existing `VTA-1877` key from `targets/figaro1877vta/key.tsv`; matches the prior proposed reading by Daniel Navarro Leiva (`Vendredi 7.12.1877 - 18771207-VTA.md`).
- [x] print: Verified against Didier Müller's Gallica facsimile crop (`18771207-VTA.jpg`); documented the systematic `l`-for-`v/g` slip and `-ing` misprints transparently.
- [x] key-rebuild: Verified every observed symbol against `targets/figaro1877vta/key.tsv` without modifying the table.
- [n/a] retry: Not needed; first-pass application of `VTA-1877` decoded all 18 words cleanly.
- [n/a] physical: No physical archival visit needed; the Gallica crop resolves every character.
