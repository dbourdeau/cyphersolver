# Notes — Höpken & Carlson (Pera/Constantinople), 29 January / 9 February 1740, image 00054 (Catalogue #2246)

Status: read in part (blind application of the unchanged frozen second-code key `targets/hopken1740/key_1742.tsv` to the completely bare, signed spread `R0003628_00054`; 225/234 groups mapped = 96.15%; 87/101 cipher words exact in `docs/_replay.py --check` = 86.1%, 0.0% unmarked; 5,000-trial non-circular full-key Swedish bigram+trigram control passes at z = +8.502, 0/5,000, p = 0.0002).

## Method & provenance

- Primary scan (`R0003628_00054`) downloaded at 3200 px width from Riksarkivet IIIF (`lbiiif.riksarkivet.se`, Public Domain Mark), split into left/right halves, and transcribed digit-by-digit blindly prior to key application.
- `key.tsv` is copied byte-for-byte from `targets/hopken1740/key_1742.tsv` (373 gloss-attested groups). Zero context-only values were added.
- All 9 unmapped groups (`1776`, `1068`, `1539`, `1730`, `1306`, `1482`, `1894`, `1383`, `1047`) are left unmapped in `key.tsv` and bracketed in `reading.md`.

## Transcription doubts

- Diacritic rings/dots above certain 4-digit groups (marking Swedish `å/ä/ö` vowel quality, e.g. `1870`, `1408`, `1373`, `1602` on `54R`) are omitted from the plain 4-digit token stream, matching `targets/hopken1740/SIGN_CONVENTIONS.md`.
- `54L03`: `1655 1252 1870 1645 1800` (`en-te-fa-tt-ar`) — read: `[en][t]efattar`; checked: image, decode (`befattar`, encipherer wrote `1655 1252` `en-te` where `be` is expected).

## Remaining gaps

- 9 unmapped second-code groups (`1776` in `[con]tinuerar`, `1068` in `myndig[het]`, `1539 1730` in `[vice] consul`, `1306` in `af [handel]`, `1482` in `[all]tid`, `1894` in `sä[kra]`, `1383` in `[i]cke`, `1047` in `[bre]f`) - blocker: open-codes; absent from `targets/hopken1740/key_1742.tsv`.

## Escalation

- [x] siblings: checked `targets/hopken1740/` (`addendum_image53` covers image 53 only; image 54 completely unworked).
- [x] clear-pages: transcribed all clear Swedish framing text, signatures `C.F.v. Höpken, E. Carlson`, and date `Pera i Constantinopel d. 29 Jan / 9 Febr. 1740`.
- [x] known-keys: applied unchanged frozen `targets/hopken1740/key_1742.tsv` (225/234 groups mapped = 96.15%).
- [x] print: checked catalogue #2246 and GitHub PRs; no prior reading of `R0003628_00054` found.
- [x] key-rebuild: verified `docs/_replay.py --check` (0.0% unmarked) and 5,000-trial non-circular Swedish control (`control.py`: z = +8.502, 0/5,000).
- [x] retry: re-checked all 9 unmapped groups on 3200 px crops.
