# Notes on figaro1877oct03 (Le Figaro, 1877-10-03, Catalogue #5631)

## Summary

A dense 9-line English *V. T. A.* personal notice in *Le Figaro* (3 October 1877), containing 147 enciphered symbols (37 words) between clear English framing sentences. Decodes directly under the established `VTA-1877` homophonic substitution key (`targets/figaro1877vta/key.tsv`).

## Transcription doubts
- `yxlzyt48` (Line 1, `crops/notice_5631.jpg`) - read: `[porpoise]`; checked: image, decode; prints `z` where `x` (`= o`) is expected.
- `mrnt5` (Line 1, `crops/notice_5631.jpg`) - read: `[again]`; checked: image, decode; prints `n` (`= b`) for `m` (`= a`), yielding mechanical `agbin`.
- `t8mvxd4h` (Line 2, `crops/notice_5631.jpg`) - read: `[jealousy]`; checked: image, decode; uses `t` (`= i/j`), yielding mechanical `iealousy`.
- `o4t4s` (Line 3, `crops/notice_5631.jpg`) - read: `[i wish]`; checked: image, decode; prints `o4` (`= cs`) where `t f` (`= i w`) is expected, yielding mechanical `csish`.
- `2s8l7` (Line 4, `crops/notice_5631.jpg`) - read: `there`; checked: image, decode; fourth character is a narrow serif `l` (`= r`).

## Escalation
- [x] siblings: Direct sibling of `targets/figaro1877vta/` (Catalogue #5628, #5629, etc.) and Batch 14 siblings #5626 and #5632.
- [x] clear-pages: All 147 enciphered symbols are legible in `crops/notice_5631.jpg`.
- [x] known-keys: Applied the existing `VTA-1877` key; matches the prior proposed reading by Daniel Navarro Leiva (`Mercredi 3.10.1877 - 18771003-VTA.md`).
- [x] print: Verified against Didier Müller's Gallica facsimile crop (`18771003-VTA.jpg`); documented minor compositor errors (`z`/`x`, `n`/`m`, `o4`/`tf`).
- [x] key-rebuild: Verified all 21 observed cipher symbols against `targets/figaro1877vta/key.tsv`.
- [n/a] retry: Not needed; first-pass key transfer recovered all 37 enciphered words.
- [n/a] physical: No physical archival visit needed; the Gallica crop resolves every glyph.
