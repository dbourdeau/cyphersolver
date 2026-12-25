# Notes — Höpken & Carlson (Constantinople), 8/19 April 1742, image 00199 (Catalogue #2244)

Status: read in part (blind application of the unchanged frozen 665-group Code 3 key from `targets/hopken1740_code3/key.tsv` to the completely bare, unglossed spread `R0003637_00199`; 272/278 groups mapped = 97.84%; 117/131 cipher words exact in `docs/_replay.py --check` = 89.3%, 0.0% unmarked; 5,000-trial non-circular Swedish trigram control passes at z = +4.133, 0/5,000 exceedances).

## Method & provenance

- Primary scan (`R0003637_00199`) downloaded at 3200 px width from Riksarkivet IIIF (`lbiiif.riksarkivet.se`, Public Domain Mark), split into left/right halves, and transcribed digit-by-digit blindly prior to key application.
- `key.tsv` is copied byte-for-byte from `targets/hopken1740_code3/key.tsv` (665 strictly gloss-attested Code 3 groups, rebuilt by uppla in PR #1428). Zero context-only values were added to `key.tsv`.
- Every unmapped group (6 types, 6 tokens: `1073`, `1772`, `1587`, `1118`, `1729`, `1559`) is left unmapped in `key.tsv` and bracketed in `reading.md`.

## Transcription doubts

- `199R01`: `1108` (last group, in `2165 1034 1108`) — read: `1108` (`tion`, giving `obligation`); checked: image, decode. Top loop of `8` is slightly open, initially misread as `1106`, confirmed `1108` on 3200 px crop.
- `199R10`: `1776` (last group, in `2858 1776`) — read: `1776` (`et`, giving `kriget`); checked: image, decode. Crossbar of `7` initially misread as `4` (`1746`), confirmed `1776` on 3200 px crop.
- `199L13`: `1143` (`fa`, between `1027` `pa` and `1871` `all`) — read: `1143`; checked: image, decode. Clearly written `1143` on the scan (dittography/scribal slip before `allt`); kept verbatim in `transcription.txt` and counted as a hole.
- `199R17`: `1311 1572 1304 1182 1005` (`fin-ntz-or-ne-s`) — read: `1311 1572 1304 1182 1005`; checked: image, decode. Contextually `fästningarnes` ("the fortresses'") or `finnarnes`/`gränsernes`; kept verbatim and bracketed as a hole.

## Remaining gaps

- 6 unmapped Code 3 groups (`1073` in `[b]enventure`, `1772` in `entreti[en]`, `1587` in `[bri]st`, `1118` in `[en][cou]rat`, `1729` in `st[ö][rr]e`, `1559` in `re[stitue]rande`) - blocker: open-codes; absent from the 665 gloss-attested groups in `targets/hopken1740_code3/key.tsv`.

## Escalation

- [x] siblings: checked `targets/hopken1740_code3/` (which already covers `00198`, `00246`, `00378`, leaving `00199` completely unworked).
- [x] clear-pages: transcribed all clear Swedish framing text on `R0003637_00199L`–`00199R` and verified date `8/19 April 1742` on `00200R`.
- [x] known-keys: applied unchanged frozen 665-group `targets/hopken1740_code3/key.tsv` (272/278 groups mapped = 97.84%).
- [x] print: checked catalogue #2244 and GitHub PRs; no prior reading of `R0003637_00199` found.
- [x] key-rebuild: not needed (frozen Code 3 key already maps 97.84% of groups); verified `docs/_replay.py --check` (0.0% unmarked) and 5,000-trial non-circular Swedish trigram control (`control.py`: z = +4.133, 0/5,000).
- [x] retry: re-checked all 6 unmapped groups and `199R01`/`199R10`/`199L13`/`199R17` on 3200 px crops.
