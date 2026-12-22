# Viktor Kopp (relaying Stefan Brodovsky No. 77) to Georgy Chicherin, Berlin to Moscow, 13–16 December 1920: SALAMBO Radiogram (Relay 186 / No. 792) on Polish-Ukrainian-Belorussian army negotiations, Filosofov's trip to Paris, and Polish infiltrators Sikaev and Matskevich (CAW-WBH I.301.8.660/6 pp. 50–51, catalogue 6693)

Status: read in part (`118 / 177` exact words = `66.67%`, `893 / 969` exact scored cells = `92.2%`, `0.0%` unmarked differences).

[Reading](reading.md) · [English Translation](translation.md) · [Mechanical Decryption](decryption.txt) · [Transcription](transcription.txt) · [Column Order](key.json)

## Archival Witness and Cipher Mechanism

- **Archive & Shelfmark**: Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), NDWP Division II, I.301.8.660 part 6, fols. 750–751 (pencil 630), PDF pp. 50–51 upper ([Archive PDF](https://web.archive.org/web/20200704131729id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_6.pdf#page=50), Catalogue `#6693`).
- **Cipher System**: Soviet NKID **SALAMBO** single ragged columnar transposition over Latin-transliterated Russian (`x` proper-name/number delimiter, `q` = `ь/ъ`, `j` = `ж`, `c` = `ц`, `ch` = `ч`, `sh` = `ш`, `sch` = `щ`, `w`/`iu` = `ю`, `ia` = `я`).
- **Two-Digit SALAMBO Key-Number System**: The 5-digit SALAMBO indicator `89979` encodes both the shared Moscow–Berlin keybook entry (`89`, first two digits) and the exact transposition grid length (`979`, final three digits). Matching `89` directly against `targets/kopp1920no551/key.json (SALAMBO Key 89, indicator 89376, width 22; also shared by targets/chicherin1920no10453/key.json, indicator 89438)` decrypts all `979` cells unchanged under the 22-column `wire_block_for_each_plain_column_zero_based` order `[12, 0, 7, 1, 15, 8, 2, 17, 3, 19, 13, 4, 18, 14, 5, 11, 16, 9, 20, 6, 21, 10]`.

## Historical Summary

Relayed by Viktor Kopp in Berlin to Georgy Chicherin in Moscow (Poznań typed intercept of 16 December 1920, relay 186 referencing Radiogram No. 792 of 13 December, SALAMBO indicator 89979, width 22): continuation of Stefan Brodovsky's intelligence dispatch No. 77 from Bern/Berlin reporting anti-Soviet coalition talks among Boris Savinkov's Russian Political Committee, Ukrainian and Belorussian forces in Poland, Latvia, and France (including Dmitry Filosofov's trip to Paris and the transfer of French aid from Wrangel), followed by a counter-intelligence warning detailing two Polish intelligence infiltrators crossing the front with forged Red Army papers of the 1st Cavalry Regiment, 12th Rifle Division (Yakov Sikaev, hiding notes on his galoshes, and Georgy Matskevich).

## Verification and Statistical Controls

- **Official Replay (`docs/_replay.py kopp1920no792 --check`)**: `118 / 177` exact cipher words (`66.67%`), `59` marked emendations, `0` unread holes, **`0` unmarked differences (`0.0%`)** (`893 / 969` exact scored letter cells = `92.2%`; `result: reproduces`).
- **Disjoint 5,000-Trial Permutation Controls (`targets/kopp1920no792/control.py`)**: Scored with a disjoint historical Russian 3-gram model built from Cyrillic passages in `targets/*/NOTES.md` strictly excluding all SALAMBO and 1920 Kopp–Chicherin–Karakhan–Lezhava–Eiduk targets (`30129` Latin-transliterated characters):
  1. **Random 22-Column Order Permutation (`5,000` trials)**: real `-3.023895` vs. random mean `-4.220474` (`std = 0.059599`, `max = -3.984425`), **`z = 20.08`**, **`0 / 5,000` exceedances**.
  2. **Random Ciphertext Stream Shuffle (`5,000` trials)**: real `-3.023895` vs. random mean `-4.226685` (`std = 0.058265`, `max = -4.014586`), **`z = 20.64`**, **`0 / 5,000` exceedances**.

## Transcription doubts

- Spoken vs. closing indicator (`vosem deviat deviat sem deviat` = `89979` vs. typed `98979.--` on p. 51) - read: `89979` (SALAMBO Key 89, 979 cells); checked: image, decode, sibling keys (`kopp1920no551` `89376` and `chicherin1920no10453` `89438`). The Poznań typist transposed the initial two digits `89` -> `98` at the close.
- Four-letter groups `qsea` (g38, p. 50 line 5), `iadx` (g88, p. 50 line 10), `ianr` (g130, p. 50 line 13) and dotted group `...dra` (g131, p. 50 line 13) - read: `qsea?`, `iadx?`, `ianr?`, `??dra`; checked: image, decode, transcription. Each non-final group occupies a 5-letter telegraph slot.
- Six-letter overtyped groups `ecseeo` (g94, p. 50 line 10) and `roproo` (g165, p. 50 line 16) - read: `ecsee` and `ropro` (5 slots each); checked: image, decode, transcription. The trailing `o` in `ecseeo` is visibly overstruck on p. 50, and `roproo` carries a doubled final keystroke.
- Line-break hyphenated group `yr- / qbo` (g120, p. 50 lines 12-13) and intra-group space `up bpt` (g171, p. 51 line 1) - read: single 5-letter groups `yrqbo` and `upbpt`; checked: image, decode.
- Missing 5-letter group (5 cells) in row-13 reception damage zone (inserted before raw group 140 `ararv`) - read: `?????`; checked: image, decode, indicator length (`194*5 + 4 = 974` observed slots vs. `979` in `89979`).

## Remaining gaps

- `59` bracketed or unread lexical slots caused by wireless reception errors, Kurrent cursive confusions, or dropped cells in the single-witness Polish intercept sheet — blocker: illegible / `needs-physical-access` (comparison with outgoing/incoming NKID originals in AVP RF or British GC&CS HW 12 intercepts would settle damaged cells).

## Escalation

- [x] siblings — Cross-checked all 23 remaining `I.301.8.660/6` SALAMBO intercepts in Batch 66 and all repository SALAMBO folders by 2-digit indicator prefix, establishing the exact Key `89` match with `targets/kopp1920no551/key.json (SALAMBO Key 89, indicator 89376, width 22; also shared by targets/chicherin1920no10453/key.json, indicator 89438)`.
- [x] clear-pages — Inspected clear German/Russian routing headers, word counts, spoken indicators, and signed closes across both rendered PDF pages.
- [x] known-keys — Screened all 203 repository column permutations; Key `89` (`width = 22`) uniquely decodes the `979`-cell grid end-to-end.
- [x] print — Checked published Soviet diplomatic series references (`DVP SSSR` vol. III, Matveev 2017) noted in repository `PRIOR_ART` records; no prior decipherment of Catalogue `#6693` exists.
- [x] key-rebuild — Verified exact ragged column heights (`divmod(979, 22)`) and zero-modification transfer of `[12, 0, 7, 1, 15, 8, 2, 17, 3, 19, 13, 4, 18, 14, 5, 11, 16, 9, 20, 6, 21, 10]` across two 5,000-trial controls (`z = 20.08` and `z = 20.64`).
- [x] retry — Re-inspected high-resolution 2.0x page renders line-by-line to verify short groups, line-break joins, Kurrent diacritics, and overstrikes without promoting contextual restorations to exact words.
- [ ] physical — Outgoing/incoming Moscow NKID file copies (AVP RF / RGASPI) and TNA HW 12 intercepts remain unconsulted offline.
