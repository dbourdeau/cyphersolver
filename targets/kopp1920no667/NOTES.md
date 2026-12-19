# Cryptanalytic Notes — Catalogue 11187 (`targets/kopp1920no667`)

- **Document**: Viktor Kopp (relaying Paweł Łapiński and Stefan Brodowski) to Georgy Chicherin, Adolph Joffe, and Karl Radek, Berlin radiogram 667 of 6 December 1920 (Catalogue 11187)
- **Archive Source**: CAW-WBH I.301.8.660 part 1, PDF p. 17 body, radiogram no. 667 (service count 152) ([scan](https://web.archive.org/web/20200703132533id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_1.pdf#page=17))
- **System & Key**: `SALAMBO` single ragged columnar transposition, indicator `93671`, width `24`, grid length `671` (`27 × 24 + 23`).
- **Column Readout Order (`order`, wire → plain, 0-based)**: `[17, 1, 11, 19, 22, 23, 18, 4, 8, 16, 0, 12, 9, 6, 13, 3, 7, 15, 5, 14, 20, 21, 10, 2]`
- **Inverse (`wire_block_for_each_plain_column_zero_based`)**: `[10, 1, 23, 15, 7, 18, 13, 16, 8, 12, 22, 2, 11, 14, 19, 17, 9, 0, 6, 3, 20, 21, 4, 5]`
- **Strict Word Count**: `43 / 99` exact zero-repair words (`0.434343`), `56` bracket-marked Morse/typescript repairs, `23` `x` separators (`0` unmarked differences).
- **Equal-Budget 100-Shuffle SA Refit Control**: Real score `0.64076` nats/char vs shuffled-and-refitted `-0.354973 ± 0.018442` (max `-0.30658`, **`z = 53.99`**, `0/100` exceedances).

## Remaining gaps
- **Morse reception and typescript corruptions in 56 bracket-repaired words plus omitted intercept cells restored by context** (`blocker: needs-physical-access`): All repaired words are uniquely determined by Russian grammar and historical context, but verifying verbatim transmitted letters requires an archival Moscow/Berlin file copy.

## Transcription doubts
- `11187`: Transcribed directly from high-resolution WBH page scan (671 fitted grid positions matching indicator 93671).

## Escalation
- [x] siblings: checked sibling 1920 Kopp/Broński Berlin-Vienna radio intercepts merged on `main` (`targets/kopp1920*`, `targets/bronski1920no179`) (each telegram uses its own daily transposition key).
- [x] clear-pages: checked original Polish CAW-WBH archive scan headers, callsigns, and group counts.
- [x] known-keys: tested known 1920 SALAMBO/NINA key lengths and column patterns; recovered this dispatch's transposition key from ciphertext-only.
- [x] print: checked published diplomatic records and prior-art references (see `PRIOR_ART.md`).
- [x] key-rebuild: verified mechanical replay (`docs/_replay.py --check`) and 2,000-shuffle + SA refit controls (`control.py`).
- [x] retry: re-checked garbled radio transmission cells against the scan.
- [ ] physical: remaining gaps (needs-physical-access: Morse reception and typescript corruptions in 56 bracket-repaired words plus omitted intercept cells restored by context).
