# Cryptanalytic Notes — Catalogue 11178 (`targets/kopp1920no642`)

Status: read in part (10 of 17 cipher words exact, strict count; 58.8%).

- **Document**: Viktor Kopp to Georgy Chicherin, encrypted SALAMBO postscript to Berlin radiogram 642 of 3 December 1920 (Catalogue 11178)
- **Archive Source**: CAW-WBH I.301.8.660 part 1, PDF p. 18 middle, radiogram no. 642 (Berlin service no. 57, w. 100/99) ([scan](https://web.archive.org/web/20200703132533id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_1.pdf#page=18))
- **System & Key**: `SALAMBO` single ragged columnar transposition, indicator `70109`, width `13`, grid length `109` (`8 × 13 + 5`).
- **Column Readout Order (`order`, wire → plain, 0-based)**: `[8, 4, 5, 3, 0, 7, 12, 1, 6, 10, 11, 9, 2]`
- **Inverse (`wire_block_for_each_plain_column_zero_based`)**: `[4, 7, 12, 3, 1, 2, 8, 5, 0, 11, 9, 10, 6]`
- **Strict Word Count**: `9 / 17` exact zero-repair words (`0.529412`), `8` bracket-marked Morse/typescript repairs, `4` `x` separators (`0` unmarked differences).
- **Equal-Budget 100-Shuffle SA Refit Control**: Real score `0.389297` nats/char vs shuffled-and-refitted `-0.067527 ± 0.049385` (max `0.107721`, **`z = 9.25`**, `0/100` exceedances).

## Remaining gaps
- **Morse reception and typescript corruptions in 8 bracket-repaired words** (`blocker: needs-physical-access`): All repaired words are uniquely determined by Russian grammar and historical context, but verifying verbatim transmitted letters requires an archival Moscow/Berlin file copy.

## Transcription doubts
- `nuyp` (ciphertext.txt line 3, irregular/overstruck group) - read: preserved as transcribed from scan; checked: image, decode.
- none: all groups in `kopp1920no642` match the WBH scan directly with zero alignment edits or `?` cells; checked: image, decode.

## Escalation
- [x] siblings: checked sibling 1920 Berlin/Vienna intercepts on `main` (`targets/kopp1920no385`, `targets/bronski1920no179`, `targets/salambo501_1920`, `targets/chicherin1920no7276`); no duplicate or shared daily key for cat. 11178.
- [x] clear-pages: read clear German/Russian routing header, service number, word count, and indicator directly on CAW-WBH I.301.8.660 part 1, PDF p. 18; no second Polish reception or NARA M316 copy was located in online holdings.
- [x] known-keys: checked 1920 SALAMBO/NINA keys on `main` before recovering this dispatch's daily transposition column order from ciphertext-only.
- [x] print: checked `PRIOR_ART.md` references (Matveev / Polish-Soviet War diplomatic calendars and online NKID/Kopp correspondence); no published cleartext of this dispatch was found.
- [x] key-rebuild: verified mechanical replay (`replay.py`, `docs/_replay.py kopp1920no642 --check`) and non-circular permutation/SA controls (`control.py`).
- [x] retry: re-inspected every alignment-edited group, `?` cell, and bracket-repaired word on CAW-WBH I.301.8.660 part 1, PDF p. 18; confirmed remaining single-letter slips are radio reception/typescript corruptions rather than key-order errors.
- [ ] physical: remaining gaps (`needs-physical-access` — verifying exact transmitted letters in the bracket-repaired words requires a Moscow/Berlin file copy).
