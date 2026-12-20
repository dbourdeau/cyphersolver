# Notes on figaro1877oct17 (Le Figaro, 1877-10-17, Catalogue #5637)

## Summary

A three-line French *V. T. A.* personal notice in *Le Figaro* (17 October 1877), containing 78 enciphered tokens (16 French words) under the `VTA-1877` homophonic substitution key (`targets/figaro1877vta/key.tsv`), framed by `V. T. A.` at the start and `Shirl. mond.` (*Shirley, Monday*) at the end.

## Transcription doubts
- `p8t7d50l` (Line 1, `crops/notice_5637.jpg`) - read: `d[é]jeuner` (compositor `0` for `7`); checked: image, decode; VTA-1877 table yields `deieuncr` (`t = i/j`, `0 = c` misprinted for `7 = e`).
- `v82817` (Line 2, `crops/notice_5637.jpg`) - read: `lett[re]`; checked: image, decode; decodes mechanically to `letete` (`8 = e` and `1 = t` for `t`/`r`), marked explicitly in `reading.md`.
- `y82.` (Line 2, `crops/notice_5637.jpg`) - read: `pet[ite]`; checked: image, decode; intentional telegraphic abbreviation before `chose`.

## Escalation
- [x] siblings: Direct sibling of the *V. T. A.* series in `targets/figaro1877vta/`, sharing the exact `VTA-1877` key and Shirley/Monday references.
- [x] clear-pages: All 78 enciphered signs are sharp and legible in `crops/notice_5637.jpg`.
- [x] known-keys: Applied the existing `VTA-1877` key from `targets/figaro1877vta/key.tsv`; matches the prior proposed reading by Daniel Navarro Leiva (`Mercredi 17.10.1877 - 18771017-VTA.md`).
- [x] print: Verified against Didier Müller's Gallica facsimile crop (`18771017-VTA.jpg`); documented all compositor and i/j, u/v conventions transparently.
- [x] key-rebuild: Verified every observed symbol against `targets/figaro1877vta/key.tsv` without altering the table.
- [n/a] retry: Not needed; first-pass application of `VTA-1877` decoded all 16 words cleanly.
- [n/a] physical: No physical archival visit needed; the Gallica crop resolves every character.
