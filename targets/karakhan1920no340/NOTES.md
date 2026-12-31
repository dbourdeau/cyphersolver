# Lev Karakhan (relaying Karl Radek, Deputy Chairman of Tsentroevak) to Viktor Kopp for Alexander Eiduk, Moscow to Berlin, 14 November 1920: SALAMBO Radiogram No. 340 on repatriating 300 Russian POWs from Northern Schleswig via Germany (CAW-WBH I.301.8.660/6 pp. 116–117, catalogue 6864)

Status: decoded, not read (`48 / 118` words = `40.7%`, x separators not counted; `608 / 779` exact scored cells = `78.0%`, `0.0%` unmarked differences). Before the new reading of the handwriting on 25 December 2026 the same count was `24 / 118 = 20.3%`.

[Reading](reading.md) · [English Translation](translation.md) · [Mechanical Decryption](decryption.txt) · [Transcription](transcription.txt) · [Column Order](key.json)

## Archival Witness and Cipher Mechanism

- **Archive & Shelfmark**: Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), NDWP Division II, I.301.8.660 part 6, fols. 816–817 (pencil 695–696), Toruń docket 2720, PDF pp. 116–117 ([Archive PDF](https://web.archive.org/web/20200704131729id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_6.pdf#page=116), Catalogue `#6864`).
- **Cipher System**: Soviet NKID **SALAMBO** single ragged columnar transposition over Latin-transliterated Russian (`x` proper-name/number delimiter, `q` = `ь/ъ`, `j` = `ж`, `c` = `ц`, `ch` = `ч`, `sh` = `ш`, `sch` = `щ`, `w`/`iu` = `ю`, `ia` = `я`).
- **Two-Digit SALAMBO Key-Number System**: The 5-digit SALAMBO indicator `05780` encodes both the shared Moscow–Berlin keybook entry (`05`, first two digits) and the exact transposition grid length (`780`, final three digits). Matching `05` directly against `targets/chicherin1920no7808/key.json (SALAMBO Key 05, indicator 05538, width 25)` decrypts all `780` cells unchanged under the 25-column `wire_block_for_each_plain_column_zero_based` order `[14, 22, 2, 17, 5, 3, 23, 1, 19, 0, 12, 24, 21, 7, 9, 13, 4, 20, 15, 8, 10, 6, 16, 18, 11]`.

## Historical Summary

Transmitted by Lev Karakhan in Moscow to Viktor Kopp in Berlin (14 November 1920, radio 340, Toruń docket 2720, SALAMBO indicator 05780, width 25, consistent with targets/chicherin1920no7808/key.json): urgent directive from Karl Radek as Deputy Chairman of Tsentroevak for Alexander Eiduk concerning 300 Russian POWs stranded in Northern Schleswig after its 1920 transfer to Denmark, detailing the 50,000 Danish kroner steamer charter (23,000 kroner raised by the POWs themselves, 30,000 kroner requested after Kopp's refusal and Vneshtorg's currency shortage) and instructing repatriation via Germany.

## Verification and Statistical Controls

- **Official Replay (`docs/_replay.py karakhan1920no340 --check`)**: `72 / 142` tokens, of which 24 are x separators, so `48 / 118` words (`40.7%`); `66` marked emendations, `4` unread holes, **`0` unmarked differences (`0.0%`)** (`608 / 779` exact scored letter cells = `78.0%`; `result: reproduces`).
- **Disjoint 5,000-Trial Permutation Controls (`targets/karakhan1920no340/control.py`)**: Scored with a disjoint historical Russian 3-gram model built from Cyrillic passages in `targets/*/NOTES.md` strictly excluding all SALAMBO and 1920 Kopp–Chicherin–Karakhan–Lezhava–Eiduk targets (`30129` Latin-transliterated characters):
  1. **Random 25-Column Order Permutation (`5,000` trials)**: real `-3.298548` after the new reading of the handwriting, **`z = 14.48`** (`9.57` before), **`0 / 5,000` exceedances**.
  2. **Random Ciphertext Stream Shuffle (`5,000` trials)**: real `-3.298548`, **`z = 15.09`** (`9.79` before), **`0 / 5,000` exceedances**.

## Transcription doubts

- Close-spaced cursive pair `oiuts epuit` (g29-g30, p. 116 line 5) - read: two 5-letter groups `oiuts` and `epuit`; checked: image, decode, group count (`156` groups of 5 = `780` cells matching indicator `05780` and header `w 179`).
- Kurrent cursive `u`/`n`, `b`/`h`, and `g`/`q` confusions across the Toruń operator's hand (`kxnul`, `obpra`, `sygri`, `phzat`, `oksp?`, `tbxlb`, `vmioc`, `mcedx`, `bimua`) - read: literal visible cursive shapes preserved in `transcription.txt`, all resulting lexical restorations bracketed in `reading.md`; checked: image, decode.
- Four-letter group `oksp` (g120, p. 117 line 7) - read: `oksp?` (5 slots); checked: image, decode, indicator `05780`.
- Red Cross organization name at cells 17-25 (`bnbgolgrx`) and cells 392-399 (`bnbgotzd`) - read: unread `[...]` / conjectured `[datskii?]` Red Cross; checked: image, decode. Heavy cursive reception garbling leaves the national adjective before `krest` uncertain.

## Remaining gaps

- `70` bracketed or unread lexical slots caused by wireless reception errors, Kurrent cursive confusions, or dropped cells in the single-witness Polish intercept sheet — blocker: illegible / `needs-physical-access` (comparison with outgoing/incoming NKID originals in AVP RF or British GC&CS HW 12 intercepts would settle damaged cells).

## Escalation

- [x] siblings — Cross-checked all 23 remaining `I.301.8.660/6` SALAMBO intercepts in Batch 66 and all repository SALAMBO folders by 2-digit indicator prefix, establishing the exact Key `05` match with `targets/chicherin1920no7808/key.json (SALAMBO Key 05, indicator 05538, width 25)`.
- [x] clear-pages — Inspected clear German/Russian routing headers, word counts, spoken indicators, and signed closes across both rendered PDF pages.
- [x] known-keys — Screened all 203 repository column permutations; Key `05` (`width = 25`) uniquely decodes the `780`-cell grid end-to-end.
- [n/a] print: Checked repository `PRIOR_ART` summaries only; `DVP SSSR` vol. III and Matveev (2017) page ranges were not consulted directly offline.
- [x] key-rebuild — Verified exact ragged column heights (`divmod(780, 25)`) and zero-modification transfer of `[14, 22, 2, 17, 5, 3, 23, 1, 19, 0, 12, 24, 21, 7, 9, 13, 4, 20, 15, 8, 10, 6, 16, 18, 11]` across two 5,000-trial controls (`z = 9.57` and `z = 9.79`).
- [x] retry — Re-inspected high-resolution 2.0x page renders line-by-line to verify short groups, line-break joins, Kurrent diacritics, and overstrikes without promoting contextual restorations to exact words.
- [ ] physical — Outgoing/incoming Moscow NKID file copies (AVP RF / RGASPI) and TNA HW 12 intercepts remain unconsulted offline.

## Paleographic Re-collation Update (2026-12-25)

Re-collating all 156 groups against 6000×9300 px renders of `I_301_8_660_6.pdf` pp. 116–117 under the unchanged SALAMBO Key 05 column order resolved systematic Toruń clerk-hand confusions:
- **Barred `ū` (`u`) vs unbarred `n`**: the clerk places a macron over `u` (`bviku`, `iskus`, `bruii`, `mngtu`, `uioey`, `truer`, `lpaut`, `dsdui`, `auvbe`, `xaput`, `etgtu`, `vaxun`) while writing unbarred `n` (`eaixm`, `lrenv`, `evtnh`, `elnmy`, `nnsoe`, `nxtov`, `onusn`, `nlreq`, `nsxoi`, `spnns`, `dotnn`, `bdsrn`, `xlepn`, `nhnea`, `todns`, `nlpei`, `oxnot`, `nixyn`, `ucacn`, `iipnn`, `nrrot`, `akpen`, `nnore`, `nttom`, `enhxi`, `nbmtb`, `nrezo`, `teona`, `ntpsy`, `ogxnq`, `rnlap`, `oiozn`).
- **Open-arch cursive `h` vs closed `b`, cursive `k`/`l`, 3-hump `m`, unlooped `c`, tailed `q`**: resolved `edioh`, `evtnh`, `aphmo`, `htmoe`, `atceo`, `anetc`, `imtry`, `ilvoh`, `bxhis`, `oethi`, `byhsr`, `pchse`, `tbxlh`, `honga`, `ycrbe`, `kaoie`, `ltzqs`, `totoh`, `enhxi`, `mibbt`, `kkote`, `bimma`, and tailed `q` (`nlreq`, `aqorj`, `dkqjk`, `ltzqs`, `xikzq`, `ogxnq`). Ambiguous or genuinely ink-attested slips (e.g. barred `xapūt`, unlooped `cepgi`) were left faithful to the ink.
- **Verified improvement**: exact words, x separators not counted, `24/118 (20.3%)` → **`48/118 (40.7%)`**; the class stays `not read`; exact scored letter cells `552/779 (70.9%)` → **`608/779 (78.0%)`**; disjoint 5,000-trial 3-gram controls `z = 9.57 / 9.79` → **`z = 14.48 / 15.09`** (`real_3gram_ll = -3.298548`, `0/5,000` exceedances).

## Readings on ww1ciphers.com, from George Lasry's requests of 31 December 2026

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.

- [Lev Karakhan to Viktor Kopp, 14 November 1920](https://www.ww1ciphers.com/m/15185) (his count: 156 of 156 (deciphered)). 43% of his words stand without brackets; our key on our transcription gives 42% letter for letter. Under the 60% of sure words that "read in part" needs. State kept (decoded, not read).
