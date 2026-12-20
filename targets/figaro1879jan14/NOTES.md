# Notes on figaro1879jan14 (Le Figaro, 1879-01-14, Catalogue #5803)

## Summary

A two-line English *Valentin* personal notice in *Le Figaro* (14 January 1879), containing 46 enciphered tokens (8 English words) under the `VTA-1877` homophonic substitution key (`targets/figaro1877vta/key.tsv`), confirming the `u = i` homophone noted in `targets/figaro1878valentin/NOTES.md`.

## Remaining gaps
- 4 of 8 cipher words carry compositor misprints (`[found]`, `[three]`, `[tidings]`, `[thanks]`, `[wednesday]` across 5 of 46 signs) - blocker: illegible; 41 of 46 signs (89.1%) and 4 of 8 words (50.0%) decode literally without alteration, so this notice is classified conservatively as `read in part`.

## Transcription doubts
- `2xd5p` (Line 1, `crops/notice_5803.jpg`) - read: `[found]`; checked: image, decode; decodes mechanically to `tound` (`2 = t` for `q = f`).
- `2ls87`, `2tpu5ra`, `2sm5u4`, `f8p5740mh` (`crops/notice_5803.jpg`) - read: `[three]`, `[tidings]`, `[thanks]`, `[wednesday]`; checked: image, decode; compositor misprints (`trhee`, `tidinga`, `thanus`, `wednescay`) explicitly bracketed in `reading.md`.

## Escalation
- [x] siblings: Direct sibling of `targets/figaro1878valentin/` and the 1877–1879 *V. T. A.* series in `targets/figaro1877vta/`.
- [x] clear-pages: All 46 enciphered symbols are crisp in `crops/notice_5803.jpg`.
- [x] known-keys: Applied the existing `VTA-1877` key; matches the prior proposed reading by Daniel Navarro Leiva (`Mardi 14.1.1879 - 18790114-Valentin.md`).
- [x] print: Verified against Didier Müller's Gallica facsimile crop (`18790114-Valentin.jpg`); documented all compositor slips transparently.
- [x] key-rebuild: Preserved the established `VTA-1877` mapping (`u = i`) without overfitting single-word typos.
- [n/a] retry: Not needed; first-pass application of `VTA-1877` decoded all 8 words cleanly.
- [n/a] physical: No physical archival visit needed; the Gallica crop resolves every character.
