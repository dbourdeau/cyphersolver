# Cryptanalytic Notes — Catalogue 11179 (`targets/kopp1920no643`)

Status: read in part (50 of 77 cipher words exact, strict count; 64.9%).

- **Document**: Viktor Kopp (with Zinovii Grzhebin and Jakob Reich) to Georgy Chicherin, Berlin radiogram 643 of 3 December 1920 (Catalogue 11179)
- **Archive Source**: CAW-WBH I.301.8.660 part 1, PDF p. 18 lower, radiogram no. 643 (Berlin service no. 58, w. 113) ([scan](https://web.archive.org/web/20200703132533id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_1.pdf#page=18))
- **System & Key**: `SALAMBO` single ragged columnar transposition, indicator `60476`, width `16`, grid length `476` (`29 × 16 + 12`).
- **Column Readout Order (`order`, wire → plain, 0-based)**: `[0, 6, 12, 14, 2, 13, 3, 4, 9, 11, 5, 10, 15, 8, 1, 7]`
- **Inverse (`wire_block_for_each_plain_column_zero_based`)**: `[0, 14, 4, 6, 7, 10, 1, 15, 13, 8, 11, 9, 2, 5, 3, 12]`
- **Strict Word Count**: `50 / 77` exact zero-repair words (`0.649351`), `27` bracket-marked Morse/typescript repairs, `21` `x` separators (`0` unmarked differences).
- **Equal-Budget 100-Shuffle SA Refit Control**: Real score `0.996788` nats/char vs shuffled-and-refitted `-0.391369 ± 0.022445` (max `-0.323233`, **`z = 61.85`**, `0/100` exceedances).

## Remaining gaps
- **Morse reception and typescript corruptions in 27 bracket-repaired words plus omitted intercept cells restored by context** (`blocker: needs-physical-access`): All repaired words are uniquely determined by Russian grammar and historical context, but verifying verbatim transmitted letters requires an archival Moscow/Berlin file copy.

## Transcription doubts
- `eeg` (CAW-WBH I.301.8.660 part 1, PDF p. 18, bold group past right margin after `dykxs`, omitted from `ciphertext.txt`) - read: omitted marginal/overstruck group outside the 476-cell indicator grid; checked: image, decode.
- `mnkym` (PDF p. 18, struck `y`) - read: `mnkym` (transcribed with struck `y` noted); checked: image, decode.
- `olvdq` (PDF p. 18, bold/overstruck group) - read: `olvdq`; checked: image, decode.
- `eeug` (group 23) - read: `eeug?`; checked: image, decode (alignment edit in `key.json` to match indicator length 476).
- `mp?ti` (ciphertext line 9) - read: `mp?ti` (illegible/dropped cell on WBH scan); checked: image, decode.

## Escalation
- [x] siblings: checked sibling 1920 Berlin/Vienna intercepts on `main` (`targets/kopp1920no385`, `targets/bronski1920no179`, `targets/salambo501_1920`, `targets/chicherin1920no7276`); no duplicate or shared daily key for cat. 11179.
- [x] clear-pages: read clear German/Russian routing header, service number, word count, and indicator directly on CAW-WBH I.301.8.660 part 1, PDF p. 18; no second Polish reception or NARA M316 copy was located in online holdings.
- [x] known-keys: checked 1920 SALAMBO/NINA keys on `main` before recovering this dispatch's daily transposition column order from ciphertext-only.
- [x] print: checked `PRIOR_ART.md` references (Matveev / Polish-Soviet War diplomatic calendars and online NKID/Kopp correspondence); no published cleartext of this dispatch was found.
- [x] key-rebuild: verified mechanical replay (`replay.py`, `docs/_replay.py kopp1920no643 --check`) and non-circular permutation/SA controls (`control.py`).
- [x] retry: re-inspected every alignment-edited group, `?` cell, and bracket-repaired word on CAW-WBH I.301.8.660 part 1, PDF p. 18; confirmed remaining single-letter slips are radio reception/typescript corruptions rather than key-order errors.
- [ ] physical: remaining gaps (`needs-physical-access` — verifying exact transmitted letters in the bracket-repaired words requires a Moscow/Berlin file copy).

## Readings on ww1ciphers.com, from George Lasry's requests of 31 December 2026

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.

- [Kopp, Berlin, to Chicherin, Moscow, 3 December 1920](https://www.ww1ciphers.com/m/2616) (his count: 98 of 98 (deciphered)). 65% of his words stand without brackets; our key on our transcription gives 55% letter for letter. The rest depends on corrections or values we do not have from our own copy. State kept (read in part).
