# Cryptanalytic Notes — Catalogue 11186 (`targets/kopp1920no436`)

- **Document**: Viktor Kopp (relaying Mikhail Borodin) to Georgy Chicherin, Berlin radiogram 436 of 5 November 1920 (Catalogue 11186)
- **Archive Source**: CAW-WBH I.301.8.660 part 1, PDF p. 15 body, radiogram no. 436 (Berlin service no. 14, w. 77) ([scan](https://web.archive.org/web/20200703132533id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_1.pdf#page=15))
- **System & Key**: `SALEMBO` single ragged columnar transposition, indicator `00276`, width `28`, grid length `276` (`9 × 28 + 24`).
- **Column Readout Order (`order`, wire → plain, 0-based)**: `[2, 13, 18, 23, 24, 4, 11, 16, 27, 19, 22, 12, 7, 3, 6, 9, 20, 5, 8, 0, 25, 14, 17, 10, 21, 1, 15, 26]`
- **Inverse (`wire_block_for_each_plain_column_zero_based`)**: `[19, 25, 0, 13, 5, 17, 14, 12, 18, 15, 23, 6, 11, 1, 21, 26, 7, 22, 2, 9, 16, 24, 10, 3, 4, 20, 27, 8]`
- **Strict Word Count**: `30 / 41` exact zero-repair words (`0.731707`), `11` bracket-marked Morse/typescript repairs, `7` `x` separators (`0` unmarked differences).
- **Equal-Budget 100-Shuffle SA Refit Control**: Real score `1.08577` nats/char vs shuffled-and-refitted `-0.068999 ± 0.029343` (max `0.006305`, **`z = 39.35`**, `0/100` exceedances).

## Remaining gaps
- **Morse reception and typescript corruptions in 11 bracket-repaired words** (`blocker: needs-physical-access`): All repaired words are uniquely determined by Russian grammar and historical context, but verifying verbatim transmitted letters requires an archival Moscow/Berlin file copy.

## Transcription doubts
- `11186`: Transcribed directly from high-resolution WBH page scan (276 fitted grid positions matching indicator 00276).

## Escalation
- [x] siblings: checked sibling 1920 Kopp/Broński Berlin-Vienna radio intercepts merged on `main` (`targets/kopp1920*`, `targets/bronski1920no179`) (each telegram uses its own daily transposition key).
- [x] clear-pages: checked original Polish CAW-WBH archive scan headers, callsigns, and group counts.
- [x] known-keys: tested known 1920 SALAMBO/NINA key lengths and column patterns; recovered this dispatch's transposition key from ciphertext-only.
- [x] print: checked published diplomatic records and prior-art references (see `PRIOR_ART.md`).
- [x] key-rebuild: verified mechanical replay (`docs/_replay.py --check`) and 2,000-shuffle + SA refit controls (`control.py`).
- [x] retry: re-checked garbled radio transmission cells against the scan.
- [ ] physical: remaining gaps (needs-physical-access: Morse reception and typescript corruptions in 11 bracket-repaired words).
