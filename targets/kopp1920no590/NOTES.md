# Cryptanalytic Notes — Catalogue 11181 (`targets/kopp1920no590`)

Status: read in part (59 of 124 cipher words exact, strict count; 47.6%).

- **Document**: Berlin mission (Paweł Łapiński via Viktor Kopp) to Georgy Chicherin, Berlin radiogram 590 of 27 November 1920 (Catalogue 11181)
- **Archive Source**: CAW-WBH I.301.8.660 part 1, PDF p. 22 middle, radiogram no. 590 (Berlin service no. 253, w. 195) ([scan](https://web.archive.org/web/20200703132533id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_1.pdf#page=22))
- **System & Key**: `SALAMBO` single ragged columnar transposition, indicator `99872`, width `27`, grid length `872` (`32 × 27 + 8`).
- **Column Readout Order (`order`, wire → plain, 0-based)**: `[4, 14, 16, 2, 8, 10, 13, 18, 0, 5, 24, 1, 15, 21, 26, 20, 25, 7, 11, 17, 9, 3, 6, 23, 22, 12, 19]`
- **Inverse (`wire_block_for_each_plain_column_zero_based`)**: `[8, 11, 3, 21, 0, 9, 22, 17, 4, 20, 5, 18, 25, 6, 1, 12, 2, 19, 7, 26, 15, 13, 24, 23, 10, 16, 14]`
- **Strict Word Count**: `59 / 124` exact zero-repair words (`0.475806`), `65` bracket-marked Morse/typescript repairs, `13` `x` separators (`0` unmarked differences).
- **Equal-Budget 100-Shuffle SA Refit Control**: Real score `0.458881` nats/char vs shuffled-and-refitted `-0.364085 ± 0.016623` (max `-0.314294`, **`z = 49.51`**, `0/100` exceedances).

## Remaining gaps
- **Morse reception and typescript corruptions in 65 bracket-repaired words plus omitted intercept cells restored by context** (`blocker: needs-physical-access`): All repaired words are uniquely determined by Russian grammar and historical context, but verifying verbatim transmitted letters requires an archival Moscow/Berlin file copy.

## Transcription doubts
- Scan inspection (p. 22): overtyped letters appear in `nvkew`, `sasrq`, `exviy`, `oetdn`, `sepzk`, `yrrlp`, `ranve`, `luhdo`, `otkrr`, and `sprawq`; four `q` tails (`egeqi`, `quter`, `ooqqa`, `seqtd`) verified at high zoom; checked: image, decode.
- `bercas` (group 44) - read: `berca`; checked: image, decode (alignment edit in `key.json` to match indicator length 872).
- `vqbo` (group 102) - read: `?vqbo`; checked: image, decode (alignment edit in `key.json` to match indicator length 872).
- `astnr` (group 116) - read: `(dropped)`; checked: image, decode (alignment edit in `key.json` to match indicator length 872).
- `ntiikmoszhe` (group 132) - read: `ntiik oszhe`; checked: image, decode (alignment edit in `key.json` to match indicator length 872).
- `(none)` (group 136) - read: `?????`; checked: image, decode (alignment edit in `key.json` to match indicator length 872).
- `sprawq` (group 166) - read: `spraq`; checked: image, decode (alignment edit in `key.json` to match indicator length 872).
- `(none)` (group 173) - read: `??`; checked: image, decode (alignment edit in `key.json` to match indicator length 872).

## Escalation
- [x] siblings: checked sibling 1920 Berlin/Vienna intercepts on `main` (`targets/kopp1920no385`, `targets/bronski1920no179`, `targets/salambo501_1920`, `targets/chicherin1920no7276`); no duplicate or shared daily key for cat. 11181.
- [x] clear-pages: read clear German/Russian routing header, service number, word count, and indicator directly on CAW-WBH I.301.8.660 part 1, PDF p. 22; no second Polish reception or NARA M316 copy was located in online holdings.
- [x] known-keys: checked 1920 SALAMBO/NINA keys on `main` before recovering this dispatch's daily transposition column order from ciphertext-only.
- [x] print: checked `PRIOR_ART.md` references (Matveev / Polish-Soviet War diplomatic calendars and online NKID/Kopp correspondence); no published cleartext of this dispatch was found.
- [x] key-rebuild: verified mechanical replay (`replay.py`, `docs/_replay.py kopp1920no590 --check`) and non-circular permutation/SA controls (`control.py`).
- [x] retry: re-inspected every alignment-edited group, `?` cell, and bracket-repaired word on CAW-WBH I.301.8.660 part 1, PDF p. 22; confirmed remaining single-letter slips are radio reception/typescript corruptions rather than key-order errors.
- [ ] physical: remaining gaps (`needs-physical-access` — verifying exact transmitted letters in the bracket-repaired words requires a Moscow/Berlin file copy).
