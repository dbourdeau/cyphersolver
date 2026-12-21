# Cryptanalytic Notes — Catalogue 11190 (`targets/kopp1920no560`)

Status: read in part (43 of 94 cipher words exact, strict count; 45.7%).

- **Document**: Viktor Kopp (relaying Paweł Łapiński) to Georgy Chicherin, Berlin radiogram 560 of 24 November 1920 (Catalogue 11190)
- **Archive Source**: CAW-WBH I.301.8.660 part 1, PDF p. 38 lower, radiogram no. 560 (Berlin service no. 214, w. 160) ([scan](https://web.archive.org/web/20200703132533id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_1.pdf#page=38))
- **System & Key**: `SALAMBO` single ragged columnar transposition, indicator `96697`, width `27`, grid length `697` (`25 × 27 + 22`).
- **Column Readout Order (`order`, wire → plain, 0-based)**: `[22, 14, 0, 10, 1, 5, 8, 13, 19, 25, 24, 16, 12, 23, 3, 4, 7, 18, 21, 26, 2, 9, 6, 17, 20, 11, 15]`
- **Inverse (`wire_block_for_each_plain_column_zero_based`)**: `[2, 4, 20, 14, 15, 5, 22, 16, 6, 21, 3, 25, 12, 7, 1, 26, 11, 23, 17, 8, 24, 18, 0, 13, 10, 9, 19]`
- **Strict Word Count**: `42 / 94` exact zero-repair words (`0.446809`), `52` bracket-marked Morse/typescript repairs, `16` `x` separators (`0` unmarked differences).
- **Equal-Budget 100-Shuffle SA Refit Control**: Real score `0.937792` nats/char vs shuffled-and-refitted `-0.345403 ± 0.019265` (max `-0.293762`, **`z = 66.61`**, `0/100` exceedances).

## Remaining gaps
- **Morse reception and typescript corruptions in 52 bracket-repaired words plus omitted intercept cells restored by context** (`blocker: needs-physical-access`): All repaired words are uniquely determined by Russian grammar and historical context, but verifying verbatim transmitted letters requires an archival Moscow/Berlin file copy.

## Transcription doubts
- `si` (ciphertext.txt line 13, irregular/overstruck group) - read: preserved as transcribed from scan; checked: image, decode.
- `egreeg` (group 4) - read: `egreg`; checked: image, decode (alignment edit in `key.json` to match indicator length 697).
- `isrda` (group 65) - read: `(dropped)`; checked: image, decode (alignment edit in `key.json` to match indicator length 697).
- `lr?so` (ciphertext line 3) - read: `lr?so` (illegible/dropped cell on WBH scan); checked: image, decode.
- `rn?oj` (ciphertext line 4) - read: `rn?oj` (illegible/dropped cell on WBH scan); checked: image, decode.

## Escalation
- [x] siblings: checked sibling 1920 Berlin/Vienna intercepts on `main` (`targets/kopp1920no385`, `targets/bronski1920no179`, `targets/salambo501_1920`, `targets/chicherin1920no7276`); no duplicate or shared daily key for cat. 11190.
- [x] clear-pages: read clear German/Russian routing header, service number, word count, and indicator directly on CAW-WBH I.301.8.660 part 1, PDF p. 38; no second Polish reception or NARA M316 copy was located in online holdings.
- [x] known-keys: checked 1920 SALAMBO/NINA keys on `main` before recovering this dispatch's daily transposition column order from ciphertext-only.
- [x] print: checked `PRIOR_ART.md` references (Matveev / Polish-Soviet War diplomatic calendars and online NKID/Kopp correspondence); no published cleartext of this dispatch was found.
- [x] key-rebuild: verified mechanical replay (`replay.py`, `docs/_replay.py kopp1920no560 --check`) and non-circular permutation/SA controls (`control.py`).
- [x] retry: re-inspected every alignment-edited group, `?` cell, and bracket-repaired word on CAW-WBH I.301.8.660 part 1, PDF p. 38; confirmed remaining single-letter slips are radio reception/typescript corruptions rather than key-order errors.
- [ ] physical: remaining gaps (`needs-physical-access` — verifying exact transmitted letters in the bracket-repaired words requires a Moscow/Berlin file copy).
