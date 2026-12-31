# Viktor Kopp (relaying Paweł Łapiński and Rubinstein) to Georgy Chicherin and Andrey Lezhava, Berlin to Moscow, 14 December 1920: SALAMBO Radiogram No. 737 on Polish plans to intern Poles in the future Soviet embassy in Warsaw and a defective-goods ultimatum (CAW-WBH I.301.8.660/6 pp. 78–79, catalogue 11234)

Status: decoded, not read (`35 / 87` exact words = `40.23%`, `393 / 524` exact scored cells = `75.0%`, `0.0%` unmarked differences).

[Reading](reading.md) · [English Translation](translation.md) · [Mechanical Decryption](decryption.txt) · [Transcription](transcription.txt) · [Column Order](key.json)

## Archival Witness and Cipher Mechanism

- **Archive & Shelfmark**: Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), NDWP Division II, I.301.8.660 part 6, fols. 778–779 (pencil 657–658), Toruń docket 5182, PDF pp. 78–79 ([Archive PDF](https://web.archive.org/web/20200704131729id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_6.pdf#page=78), Catalogue `#11234`).
- **Cipher System**: Soviet NKID **SALAMBO** single ragged columnar transposition over Latin-transliterated Russian (`x` proper-name/number delimiter, `q` = `ь/ъ`, `j` = `ж`, `c` = `ц`, `ch` = `ч`, `sh` = `ш`, `sch` = `щ`, `w`/`iu` = `ю`, `ia` = `я`).
- **Two-Digit SALAMBO Key-Number System**: The 5-digit SALAMBO indicator `75533` encodes both the shared Moscow–Berlin keybook entry (`75`, first two digits) and the exact transposition grid length (`533`, final three digits). Matching `75` directly against `targets/lezhava1920no7796/key.json (SALAMBO Key 75, indicator 75155, width 15)` decrypts all `533` cells unchanged under the 15-column `wire_block_for_each_plain_column_zero_based` order `[6, 8, 0, 4, 1, 10, 11, 12, 3, 7, 13, 9, 14, 5, 2]`.

## Historical Summary

Transmitted by Viktor Kopp in Berlin to Georgy Chicherin in Moscow (14 December 1920, Radiogram No. 737, Toruń docket 5182, SALAMBO indicator 75533, width 15, consistent with targets/lezhava1920no7796/key.json): two-part dispatch relaying (1) Paweł Łapiński's intelligence warning that the Polish government allegedly decided to intern Polish nationals serving on the staff of the future Soviet embassy in Warsaw, and (2) a foreign-trade postscript from Rubinstein to Andrey Lezhava reporting a supplier's three-day ultimatum threatening public resale of defective goods at Soviet expense, recording Kopp's opposition to acceptance even if forfeiting the deposit, and requesting Moscow's final decision.

## Verification and Statistical Controls

- **Official Replay (`docs/_replay.py kopp1920no737 --check`)**: `35 / 87` exact cipher words (`40.23%`), `48` marked emendations, `4` unread holes, **`0` unmarked differences (`0.0%`)** (`393 / 524` exact scored letter cells = `75.0%`; `result: reproduces`).
- **Disjoint 5,000-Trial Permutation Controls (`targets/kopp1920no737/control.py`)**: Scored with a disjoint historical Russian 3-gram model built from Cyrillic passages in `targets/*/NOTES.md` strictly excluding all SALAMBO and 1920 Kopp–Chicherin–Karakhan–Lezhava–Eiduk targets (`30129` Latin-transliterated characters):
  1. **Random 15-Column Order Permutation (`5,000` trials)**: real `-3.356833` vs. random mean `-4.221604` (`std = 0.087579`, `max = -3.903017`), **`z = 9.87`**, **`0 / 5,000` exceedances**.
  2. **Random Ciphertext Stream Shuffle (`5,000` trials)**: real `-3.356833` vs. random mean `-4.238502` (`std = 0.082455`, `max = -3.990363`), **`z = 10.69`**, **`0 / 5,000` exceedances**.

## Transcription doubts

- Four-letter groups `glvo` (g5, p. 78 line 2), `apga` (g19, p. 78 line 4), `ovuv` (g72, p. 79 line 1 with trailing period `ovuv.`), and `kini` (g100, p. 79 line 6) - read: `glvo?`, `apga?`, `ovuv?`, `kini?` (5 slots each); checked: image, decode, indicator `75533`.
- Operator's four-dash gap `----` (g6, p. 78 line 2) - read: `?????` (one missing 5-letter group); checked: image, decode.
- Final three-letter group `chu` before `75533 - kopp ar` (g106, p. 79 line 7) - read: `chu` (`c-h-u` with Kurrent breve over `u`, 3 slots); checked: image, decode, indicator `75533` (`106*5 + 3 = 533` cells; header `w 124` = `17` wrapper tokens + `107` body groups).
- Kurrent `g` written for soft-sign `q` (`polgskim`, `pravntetgstvom`, `iuteriirovatg`, `okofatgsia`, `pcsolgstve`) - read: literal `g` preserved in `transcription.txt` and `decryption.txt`, marked `[q]` in `reading.md`; checked: image, decode.

## Remaining gaps

- `52` bracketed or unread lexical slots caused by wireless reception errors, Kurrent cursive confusions, or dropped cells in the single-witness Polish intercept sheet — blocker: illegible / `needs-physical-access` (comparison with outgoing/incoming NKID originals in AVP RF or British GC&CS HW 12 intercepts would settle damaged cells).

## Escalation

- [x] siblings — Cross-checked all 23 remaining `I.301.8.660/6` SALAMBO intercepts in Batch 66 and all repository SALAMBO folders by 2-digit indicator prefix, establishing the exact Key `75` match with `targets/lezhava1920no7796/key.json (SALAMBO Key 75, indicator 75155, width 15)`.
- [x] clear-pages — Inspected clear German/Russian routing headers, word counts, spoken indicators, and signed closes across both rendered PDF pages.
- [x] known-keys — Screened all 203 repository column permutations; Key `75` (`width = 15`) uniquely decodes the `533`-cell grid end-to-end.
- [n/a] print: Checked repository `PRIOR_ART` summaries only; `DVP SSSR` vol. III and Matveev (2017) page ranges were not consulted directly offline.
- [x] key-rebuild — Verified exact ragged column heights (`divmod(533, 15)`) and zero-modification transfer of `[6, 8, 0, 4, 1, 10, 11, 12, 3, 7, 13, 9, 14, 5, 2]` across two 5,000-trial controls (`z = 9.87` and `z = 10.69`).
- [x] retry — Re-inspected high-resolution 2.0x page renders line-by-line to verify short groups, line-break joins, Kurrent diacritics, and overstrikes without promoting contextual restorations to exact words.
- [ ] physical — Outgoing/incoming Moscow NKID file copies (AVP RF / RGASPI) and TNA HW 12 intercepts remain unconsulted offline.

## Readings on ww1ciphers.com, from George Lasry's requests of 31 December 2026

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.

- [Viktor Kopp to Georgy Chicherin, 14 December 1920](https://www.ww1ciphers.com/m/15178) (his count: 107 of 107 (deciphered)). 28% of his words stand without brackets; our key on our transcription gives 28% letter for letter. Under the 60% of sure words that "read in part" needs. State kept (decoded, not read).
