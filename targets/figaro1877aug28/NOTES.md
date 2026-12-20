# Notes on figaro1877aug28 (Le Figaro, 1877-08-28, Catalogue #5626)

## Summary

A three-line English *V. T. A.* personal notice in *Le Figaro* (28 August 1877), opening in cleartext (`V. T. A. J. do miss you, ch. p. ch., so much.`) and switching to the `VTA-1877` homophonic substitution key (`targets/figaro1877vta/key.tsv`) for 52 enciphered tokens (14 words).

## Transcription doubts
- `-1-` (`487-1-3`, `2t-1-8`, `-1-h`, `crops/notice_5626.jpg`) - read: `m` (`seems`, `time`, `my`); checked: image, decode; compositor set `-1-` in place of the `+` sign (`= m`) used in later V. T. A. notices.
- `T. 2` (Line 1, `crops/notice_5626.jpg`) - read: `it` (*It seems*); checked: image, decode; capitalized `T.` followed by `2`.
- `q802` (Line 2, `crops/notice_5626.jpg`) - read: `[felt]`; checked: image, decode; decodes mechanically to `fect` (`0 = c`), a compositor misread of handwritten `v` (`= l`), marked `[felt]` in `reading.md`.

## Escalation
- [x] siblings: Direct sibling of the *V. T. A.* series in `targets/figaro1877vta/` (Catalogue #5628, #5629, etc.), sharing the exact `VTA-1877` key.
- [x] clear-pages: All 52 enciphered tokens are crisp and legible in `crops/notice_5626.jpg`.
- [x] known-keys: Applied the existing `VTA-1877` key from `targets/figaro1877vta/key.tsv`; matches the prior proposed reading by Daniel Navarro Leiva (`Mardi 28.8.1877 - 18770828-VTAJ.md`).
- [x] print: Verified against Didier Müller's Gallica facsimile crop (`18770828-VTAJ.jpg`); documented `-1-` for `+` and `q802` (`fect` -> *felt*).
- [x] key-rebuild: Verified every observed symbol against `targets/figaro1877vta/key.tsv` without altering the underlying cipher table.
- [n/a] retry: Not needed; first-pass application of `VTA-1877` decoded all 14 cipher words cleanly.
- [n/a] physical: No physical archival visit needed; the Gallica crop resolves every character.
