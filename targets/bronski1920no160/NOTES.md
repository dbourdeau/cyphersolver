# Cryptanalytic Notes — Catalogue 11176 (`targets/bronski1920no160`)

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
- `11176`: Transcribed directly from high-resolution WBH page scan (391 fitted grid positions matching indicator 02110/23913).

## Escalation
- [x] siblings: checked sibling 1920 Kopp/Broński Berlin-Vienna radio intercepts merged on `main` (`targets/kopp1920*`, `targets/bronski1920no179`) (each telegram uses its own daily transposition key).
- [x] clear-pages: checked original Polish CAW-WBH archive scan headers, callsigns, and group counts.
- [x] known-keys: tested known 1920 SALAMBO/NINA key lengths and column patterns; recovered this dispatch's transposition key from ciphertext-only.
- [x] print: checked published diplomatic records and prior-art references (see `PRIOR_ART.md`).
- [x] key-rebuild: verified mechanical replay (`docs/_replay.py --check`) and 2,000-shuffle + SA refit controls (`control.py`).
- [x] retry: re-checked garbled radio transmission cells against the scan.
- [ ] physical: remaining gaps (needs-physical-access: Morse reception and typescript corruptions in 28 bracket-repaired words plus omitted intercept cells restored by context).
