# Cryptanalytic Notes — Catalogue 11187 (`targets/kopp1920no667`)

Status: decoded, not read (under 45% of the words exact; 43 of 99 cipher words exact, strict count; 43.4%).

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
- `akpas` (p. 17 overstrike) - read: retained as transcribed from the overstruck group on p. 17; checked: image, decode.
- `hpeee` (p. 17 overstrike) - read: retained as transcribed from the overstruck group on p. 17; checked: image, decode.
- `XXX` (p. 17 overstrike/cancellation) - read: struck-out/cancelled group on p. 17, omitted from key grid; checked: image, decode.
- `uilå` (p. 17 overstrike/irregular glyph) - read: retained as transcribed from the overstruck 4-letter group on p. 17; checked: image, decode.
- `gesher` (group 5) - read: `geser`; checked: image, decode (alignment edit in `key.json` to match indicator length 671).
- `relada` (group 32) - read: `rlada`; checked: image, decode (alignment edit in `key.json` to match indicator length 671).
- `hudnyg` (group 39) - read: `hudny`; checked: image, decode (alignment edit in `key.json` to match indicator length 671).
- `gcnool` (group 45) - read: `gcnol`; checked: image, decode (alignment edit in `key.json` to match indicator length 671).
- `lieaeo` (group 57) - read: `lieae`; checked: image, decode (alignment edit in `key.json` to match indicator length 671).
- `pueara` (group 71) - read: `puera`; checked: image, decode (alignment edit in `key.json` to match indicator length 671).
- `kpymys` (group 78) - read: `kpymy`; checked: image, decode (alignment edit in `key.json` to match indicator length 671).
- `vepo` (group 86) - read: `?vepo`; checked: image, decode (alignment edit in `key.json` to match indicator length 671).
- `ecrs` (group 96) - read: `ecrs?`; checked: image, decode (alignment edit in `key.json` to match indicator length 671).

## Escalation
- [x] siblings: checked sibling 1920 Berlin/Vienna intercepts on `main` (`targets/kopp1920no385`, `targets/bronski1920no179`, `targets/salambo501_1920`, `targets/chicherin1920no7276`); no duplicate or shared daily key for cat. 11187.
- [x] clear-pages: read clear German/Russian routing header, service number, word count, and indicator directly on CAW-WBH I.301.8.660 part 1, PDF p. 17; no second Polish reception or NARA M316 copy was located in online holdings.
- [x] known-keys: checked 1920 SALAMBO/NINA keys on `main` before recovering this dispatch's daily transposition column order from ciphertext-only.
- [x] print: checked `PRIOR_ART.md` references (Matveev / Polish-Soviet War diplomatic calendars and online NKID/Kopp correspondence); no published cleartext of this dispatch was found.
- [x] key-rebuild: verified mechanical replay (`replay.py`, `docs/_replay.py kopp1920no667 --check`) and non-circular permutation/SA controls (`control.py`).
- [x] retry: re-inspected every alignment-edited group, `?` cell, and bracket-repaired word on CAW-WBH I.301.8.660 part 1, PDF p. 17; confirmed remaining single-letter slips are radio reception/typescript corruptions rather than key-order errors.
- [ ] physical: remaining gaps (`needs-physical-access` — verifying exact transmitted letters in the bracket-repaired words requires a Moscow/Berlin file copy).

## Readings on ww1ciphers.com, from George Lasry's requests of 31 December 2026

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.

- [Kopp to Chicherin, Moscow, 6 December 1920](https://www.ww1ciphers.com/m/2613) (his count: 136 of 138 (deciphered)). 40% of his words stand without brackets; our key on our transcription gives 38% letter for letter. Under the 60% of sure words that "read in part" needs. State kept (decoded, not read).
