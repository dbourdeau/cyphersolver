# Cryptanalytic Notes — Catalogue 11176 (`targets/bronski1920no160`)

Status: read in part (28 of 56 cipher words exact, strict count; 50.0%).

- **Document**: Mieczysław Broński to Georgy Chicherin, Vienna NINA radiogram 160 of 19 November 1920 (Catalogue 11176)
- **Archive Source**: CAW-WBH I.301.8.660 part 1, PDF p. 21 lower, radiogram no. 160 (service 0241/2, w. 100) ([scan](https://web.archive.org/web/20200703132533id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_1.pdf#page=21))
- **System & Key**: `NINA` single ragged columnar transposition, indicator `02110/23913`, width `13`, grid length `391` (`30 × 13 + 1`).
- **Column Readout Order (`order`, wire → plain, 0-based)**: `[1, 6, 12, 3, 11, 2, 10, 9, 0, 4, 7, 5, 8]`
- **Inverse (`wire_block_for_each_plain_column_zero_based`)**: `[8, 0, 5, 3, 9, 11, 1, 10, 12, 7, 6, 4, 2]`
- **Strict Word Count**: `28 / 56` exact zero-repair words (`0.500000`), `28` bracket-marked Morse/typescript repairs, `0` `x` separators (`0` unmarked differences).
- **Equal-Budget 100-Shuffle SA Refit Control**: Real score `0.320221` nats/char vs shuffled-and-refitted `-0.330071 ± 0.023097` (max `-0.245796`, **`z = 28.15`**, `0/100` exceedances).

## Remaining gaps
- **Morse reception and typescript corruptions in 28 bracket-repaired words plus omitted intercept cells restored by context** (`blocker: needs-physical-access`): All repaired words are uniquely determined by Russian grammar and historical context, but verifying verbatim transmitted letters requires an archival Moscow/Berlin file copy.

## Transcription doubts
- Scan inspection (p. 21): overtyped letters appear in `aueht`, `bctan`, `wmztd`, `enkdk`, `wgeog`, and `aeaei`; checked: image, decode.
- `(none)` (group 4) - read: `????? ?????`; checked: image, decode (alignment edit in `key.json` to match indicator length 391).
- `aeaeeiisnken` (group 68) - read: `aeaei snken`; checked: image, decode (alignment edit in `key.json` to match indicator length 391).
- `?????` (ciphertext line 2) - read: `?????` (illegible/dropped cell on WBH scan); checked: image, decode.

## Escalation
- [x] siblings: checked sibling 1920 Berlin/Vienna intercepts on `main` (`targets/kopp1920no385`, `targets/bronski1920no179`, `targets/salambo501_1920`, `targets/chicherin1920no7276`); no duplicate or shared daily key for cat. 11176.
- [x] clear-pages: read clear German/Russian routing header, service number, word count, and indicator directly on CAW-WBH I.301.8.660 part 1, PDF p. 21; no second Polish reception or NARA M316 copy was located in online holdings.
- [x] known-keys: checked 1920 SALAMBO/NINA keys on `main` before recovering this dispatch's daily transposition column order from ciphertext-only.
- [x] print: checked `PRIOR_ART.md` references (Matveev / Polish-Soviet War diplomatic calendars and online NKID/Kopp correspondence); no published cleartext of this dispatch was found.
- [x] key-rebuild: verified mechanical replay (`replay.py`, `docs/_replay.py bronski1920no160 --check`) and non-circular permutation/SA controls (`control.py`).
- [x] retry: re-inspected every alignment-edited group, `?` cell, and bracket-repaired word on CAW-WBH I.301.8.660 part 1, PDF p. 21; confirmed remaining single-letter slips are radio reception/typescript corruptions rather than key-order errors.
- [ ] physical: remaining gaps (`needs-physical-access` — verifying exact transmitted letters in the bracket-repaired words requires a Moscow/Berlin file copy).
