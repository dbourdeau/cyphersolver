# Cryptanalytic Notes — Catalogue 11179 (`targets/kopp1920no643`)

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
- `11179`: Transcribed directly from high-resolution WBH page scan (476 fitted grid positions matching indicator 60476).

## Escalation
- [x] siblings: checked sibling 1920 Kopp/Broński Berlin-Vienna radio intercepts merged on `main` (`targets/kopp1920*`, `targets/bronski1920no179`) (each telegram uses its own daily transposition key).
- [x] clear-pages: checked original Polish CAW-WBH archive scan headers, callsigns, and group counts.
- [x] known-keys: tested known 1920 SALAMBO/NINA key lengths and column patterns; recovered this dispatch's transposition key from ciphertext-only.
- [x] print: checked published diplomatic records and prior-art references (see `PRIOR_ART.md`).
- [x] key-rebuild: verified mechanical replay (`docs/_replay.py --check`) and 2,000-shuffle + SA refit controls (`control.py`).
- [x] retry: re-checked garbled radio transmission cells against the scan.
- [ ] physical: remaining gaps (needs-physical-access: Morse reception and typescript corruptions in 27 bracket-repaired words plus omitted intercept cells restored by context).
