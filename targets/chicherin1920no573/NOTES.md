# Georgy Chicherin to Maxim Litvinov, Moscow to Copenhagen, 10 March 1920: Radiogram No. 573 (Indicator 1875) on Accepting Kezhitsa for POW Repatriation, British Parties Crossing the Finnish Border, Arkhangelsk Officers under Article 8, and Exchanging Commissions with Austria via Germany (CAW-WBH I.301.8.653/3 pp. 104–105, catalogue 9507)

Status: decoded, not read (`57 / 151 = 37.7%` exact words on `docs/_replay.py --check`, `0.0%` unmarked differences).

[Reading](reading.md) · [English Translation](translation.md) · [Mechanical Decryption](decryption.txt) · [Transcription](transcription.txt) · [Column Order](key.json)

## Archival Witness and Cipher Mechanism

- **Archive & Shelfmark**: Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), NDWP Division II, I.301.8.653 part 3, fols. 362–363 (stamped 323–324), PDF pp. 104–105 ([Archive PDF](https://web.archive.org/web/20200703175031id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_653_3.pdf#page=104), Catalogue `#9507`).
- **Cipher System**: Soviet NKID **ROSSIA** single columnar transposition over Latin-transliterated Russian (`width = 25`, `length = 875` cells, `wire_block_for_each_plain_column_zero_based = [13, 0, 21, 4, 1, 5, 20, 6, 2, 7, 10, 15, 12, 22, 23, 16, 8, 24, 17, 3, 9, 14, 18, 11, 19]`).
- **Indicator Structure**: Opening/closing indicator `1875` specifies key identifier `01` and exact transposition grid cell count `875`. 

## Historical Summary

Georgy Chicherin to Maxim Litvinov in Copenhagen (Polish Field Station No. 9 intercept by operator Lutomski, 10 March 1920, radio 398 / dispatch No. 573, closing indicator 1875, 25-column rectangular transposition of 875 = 25 x 35 cells with 6 missing 5-letter groups localized at the page turn between sheet 1 and sheet 2): accepts Kezhitsa for 5,000 repatriates and confirms readiness to receive 1,000 Soviet POWs on 14 March; details the first British repatriation train crossing the Finnish border on 10 March (272 from Moscow including 90 POW soldiers and 1 officer, plus ~200 from Petrograd and ~100 Finns); notes Litvinov's No. 6592 arrived after departure and is offset by withholding officers; asks whether Article 8 of the 12 February 1920 O'Grady–Litvinov Agreement (on North Russian/Arkhangelsk officers) remains operative; agrees to exchange POW commissions with Austria and asks about safe passage to Germany without Allied seizure; and confirms Viktor Kopp's declaration.

## Verification and Statistical Controls

- **Official Replay (`docs/_replay.py chicherin1920no573 --check`)**: `57 / 151` exact words in scored transposition text (`57 / 151` whole-document words = `37.75%`), `93` marked emendations, **`0` unmarked differences (`0.0%`)** (`723 / 843` exact scored letter cells = `85.8%`; `result: reproduces`).
- **Disjoint 5,000-Trial Permutation Controls (`targets/chicherin1920no573/control.py`)**: Scored against a strictly disjoint historical Russian 3-gram corpus (`29844` Latin-transliterated characters excluding all ROSSIA, MIR, SALAMBO, VIOLET, and 1919–1920 Chicherin/Kopp/Karakhan/Lezhava/Eiduk targets):
  1. **Random 25-Column Order Permutation (`5,000` trials)**: real `-3.016574` vs. random mean `-4.135828` (`std = 0.074186`, `max = -3.806166`), **`z = 15.09`**, **`0 / 5,000` exceedances**.
  2. **Random Ciphertext Stream Shuffle (`5,000` trials)**: real `-3.016574` vs. random mean `-4.168189` (`std = 0.067332`, `max = -3.913171`), **`z = 17.1`**, **`0 / 5,000` exceedances**.

## Transcription doubts

- Struck-out duplicate group `gorix` on p. 104 row 9 box 5 - read: omitted (9 active groups on row 9); checked: image, decode.
- 169 surviving cipher groups (`98` on sheet 1 p. 104 + `71` on sheet 2 p. 105 = `845` cells) vs. form header `Ilość grup (słów): 208` and closing indicator `odin wosem sem piat` (`1875` -> `875 = 25 * 35` cells) - read: `6` missing 5-letter groups (`30` `?` cells) localized exactly at the sheet turn after group `98` (`pos = 490`, between p. 104 `korna` and p. 105 `daant`); checked: image, decode (`z` rises to `15.09 / 17.10` and aligns all 25 columns across both pages).
- Dotted group `oy.an` (p. 105 row 3) and four-letter group `upae` (p. 105 row 6) - read: `oy?an` and `upae?`; checked: image, decode.

## Escalation

- [x] siblings: Cross-checked the 30 Batch 76 dispatches in `CAW-WBH I.301.8.653/3` (confirming shared ROSSIA Key 15 across `#9500` and `#10634`) and repository `targets/rossia1920/` permutations.
- [x] clear-pages: Checked the target sheets and adjacent folios in `CAW-WBH I.301.8.653/3`; no contemporary Polish interlinear reading accompanies this sheet.
- [x] known-keys: Tested all 103 repository transposition column orders and recovered `ROSSIA Key 01 (25 cols, 875 cells)` via n-gram simulated annealing.
- [n/a] print: Checked repository `PRIOR_ART` summaries only; `DVP SSSR` vol. II/III pages were not consulted directly offline.
- [x] key-rebuild: Verified `ROSSIA Key 01 (25 cols, 875 cells)` with dual 5,000-trial random permutation controls (`0/5,000` exceedances) on a disjoint Russian corpus.
- [x] retry: Re-inspected 2.2x page renders for missing lines, Hughes tape gaps, and repeated groups, achieving `0.0%` unmarked differences on `docs/_replay.py --check`.
- [ ] physical: Companion Polish Cipher Bureau translation/gloss files (`I.301.8.655/1-3`, `I.301.8.632`) and outgoing NKID file copies remain unconsulted offline.

## Readings on ww1ciphers.com, from George Lasry's requests of 31 December 2026

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.

- [CAW-WBH, I.301.8.653/3, p. 104, 10 March 1920](https://www.ww1ciphers.com/m/15026) (his count: partially deciphered). 84% of his words stand without brackets; our key on our transcription gives 29% letter for letter. The rest depends on corrections or values we do not have from our own copy. State kept (decoded, not read).
