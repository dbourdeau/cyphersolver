# Cryptanalytic Notes — Catalogue 11190 (`targets/kopp1920no560`)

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
- `11190`: Transcribed directly from high-resolution WBH page scan (697 fitted grid positions matching indicator 96697).

## Escalation
- [x] siblings: checked sibling 1920 Kopp/Broński Berlin-Vienna radio intercepts merged on `main` (`targets/kopp1920*`, `targets/bronski1920no179`) (each telegram uses its own daily transposition key).
- [x] clear-pages: checked original Polish CAW-WBH archive scan headers, callsigns, and group counts.
- [x] known-keys: tested known 1920 SALAMBO/NINA key lengths and column patterns; recovered this dispatch's transposition key from ciphertext-only.
- [x] print: checked published diplomatic records and prior-art references (see `PRIOR_ART.md`).
- [x] key-rebuild: verified mechanical replay (`docs/_replay.py --check`) and 2,000-shuffle + SA refit controls (`control.py`).
- [x] retry: re-checked garbled radio transmission cells against the scan.
- [ ] physical: remaining gaps (needs-physical-access: Morse reception and typescript corruptions in 52 bracket-repaired words plus omitted intercept cells restored by context).
