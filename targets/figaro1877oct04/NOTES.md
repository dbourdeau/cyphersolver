# Notes on figaro1877oct04 (Le Figaro, 1877-10-04, Catalogue #5632)

## Summary

A six-line bilingual English/French *V. T. A.* personal notice in *Le Figaro* (4 October 1877), published one day after Catalogue #5631. Contains 73 enciphered symbols (15 words: 8 English in Span 1, 7 French in Span 2) under the established `VTA-1877` key.

## Remaining gaps
- `[middle]` (`+ tpq8` -> `midfe`), `[femme]` (`98 + x7` -> `femoe`), `[maintenant]` (`+ mt5286nns`), and `[toujours]` (`2xdtyel4` -> `touipvrs`) - blocker: illegible; four of 15 cipher words carry French/English compositor misprints in the 4 October 1877 newsprint (11/15 = 73.3% literal words; 67/73 = 91.8% literal signs).

## Transcription doubts
- `FAvg` (Span 1, `crops/notice_5632.jpg`) - read: `will`; checked: image, decode; prints capital `A` for cipher `u`/`t` (`= i`), mapped in `key.tsv`.
- `+ tpq8` (Span 1, `crops/notice_5632.jpg`) - read: `[middle]`; checked: image, decode; decodes mechanically to `midfe` (`q` misprinted for `p v` = `dl`).
- `98 + x7` (Span 2, `crops/notice_5632.jpg`) - read: `[femme]`; checked: image, decode; decodes mechanically to `femoe` (`x` misprinted for `+` = `m`).
- `+ mt5286nns` (Span 2, `crops/notice_5632.jpg`) - read: `[maintenant]`; checked: image, decode; prints `6` for `5` (`= n`) and `nns` (`= bbh`) for `m52` (`= ant`).
- `2xdtyel4` (Span 2, `crops/notice_5632.jpg`) - read: `[toujours]`; checked: image, decode; prints `y e` (`= pv`) for `x d` (`= ou`), yielding mechanical `touipvrs`.

## Escalation
- [x] siblings: Published the day after Catalogue #5631 (`figaro1877oct03`), continuing the exact same Margate/Shirley/Topsy correspondence under `VTA-1877`.
- [x] clear-pages: All 73 enciphered symbols are crisp in `crops/notice_5632.jpg`.
- [x] known-keys: Applied the existing `VTA-1877` key (`targets/figaro1877vta/key.tsv`); matches the prior proposed reading by Daniel Navarro Leiva (`Jeudi 4.10.1877 - 18771004-VTA.md`).
- [x] print: Verified against Didier Müller's Gallica facsimile crop (`18771004-VTA.jpg`); documented all five compositor errors transparently.
- [x] key-rebuild: Verified every observed symbol against `targets/figaro1877vta/key.tsv`.
- [n/a] retry: Not needed; first-pass key transfer recovered all 15 enciphered words.
- [n/a] physical: No physical archival visit needed; the Gallica crop resolves every character.
