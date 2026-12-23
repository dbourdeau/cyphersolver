# Georgy Chicherin to Maxim Litvinov, Moscow to Copenhagen, 2–3 March 1920: ROSSIA Radiogram No. 478 (Indicator 15238, ROSSIA Key 15) on Refugee Transit via Reval, Lev Karakhan's Family, and Releasing Up to 1,000 Repatriates Weekly (CAW-WBH I.301.8.653/3 p. 82, catalogue 9500)

Status: decoded, not read (`14 / 45 = 31.1%` exact words on `docs/_replay.py --check`, `0.0%` unmarked differences).

[Reading](reading.md) · [English Translation](translation.md) · [Mechanical Decryption](decryption.txt) · [Transcription](transcription.txt) · [Column Order](key.json)

## Archival Witness and Cipher Mechanism

- **Archive & Shelfmark**: Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), NDWP Division II, I.301.8.653 part 3, stamped fol. 341/303, PDF p. 82 ([Archive PDF](https://web.archive.org/web/20200703175031id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_653_3.pdf#page=82), Catalogue `#9500`).
- **Cipher System**: Soviet NKID **ROSSIA** single columnar transposition over Latin-transliterated Russian (`width = 17`, `length = 238` cells, `wire_block_for_each_plain_column_zero_based = [2, 4, 10, 5, 9, 12, 8, 0, 13, 11, 6, 7, 15, 14, 16, 3, 1]`).
- **Indicator Structure**: Opening/closing indicator `ROSSIA 15238` specifies key identifier `15` and exact transposition grid cell count `238`. Shares 17-column ROSSIA Key 15 (`[2, 4, 10, 5, 9, 12, 8, 0, 13, 11, 6, 7, 15, 14, 16, 3, 1]`) co-recovered in Batch 76 on Catalogue #10634 (`targets/chicherin1920no577`, indicator `ROSSIA 15136`).

## Historical Summary

Georgy Chicherin in Moscow to Maxim Litvinov in Copenhagen (Polish field station typed intercept of 3 March 1920, dispatch No. 478, ROSSIA indicator 15238, 17-column rectangular transposition of 238 = 17 x 14 cells sharing ROSSIA Key 15 with dispatch No. 577 / Catalogue #10634): discusses refugee transit numbers through Reval (Tallinn) and alternative routing, asks Litvinov for advance notice of whether and when Deputy Commissar Lev Karakhan's family is travelling, and states that Soviet authorities can release repatriates in small batches of up to 1,000 people per week.

## Verification and Statistical Controls

- **Official Replay (`docs/_replay.py chicherin1920no478 --check`)**: `14 / 45` exact words in scored transposition text (`14 / 45` whole-document words = `31.11%`), `30` marked emendations, **`0` unmarked differences (`0.0%`)** (`166 / 226` exact scored letter cells = `73.5%`; `result: reproduces`).
- **Disjoint 5,000-Trial Permutation Controls (`targets/chicherin1920no478/control.py`)**: Scored against a strictly disjoint historical Russian 3-gram corpus (`29844` Latin-transliterated characters excluding all ROSSIA, MIR, SALAMBO, VIOLET, and 1919–1920 Chicherin/Kopp/Karakhan/Lezhava/Eiduk targets):
  1. **Random 17-Column Order Permutation (`5,000` trials)**: real `-3.36482` vs. random mean `-4.192355` (`std = 0.132738`, `max = -3.714492`), **`z = 6.23`**, **`0 / 5,000` exceedances**.
  2. **Random Ciphertext Stream Shuffle (`5,000` trials)**: real `-3.36482` vs. random mean `-4.262484` (`std = 0.125728`, `max = -3.745342`), **`z = 7.14`**, **`0 / 5,000` exceedances**.

## Transcription doubts

- Damaged hyphenated groups `C--DN` (g23) and `U-GUD` (g25) plus six 4-letter groups (`IIRJ`, `EAJG`, `UTBS`, `ASKI`, `VIRS`, `ONPI`) and two 6-letter groups (`DTPEOL`, `XAUCHE`) across `47` typed tokens (`229` visible letters vs. `238` cells in `15238`) - read: `238`-cell grid with `9` `?` masks localized in the damaged/short zone (`groups 23–35`); checked: image, decode, fixed ROSSIA Key 15 (`W = 17`) from Catalogue `#10634`.

## Escalation

- [x] siblings: Cross-checked the 30 Batch 76 dispatches in `CAW-WBH I.301.8.653/3` (confirming shared ROSSIA Key 15 across `#9500` and `#10634`) and repository `targets/rossia1920/` permutations.
- [x] clear-pages: Checked the target sheets and adjacent folios in `CAW-WBH I.301.8.653/3`; no contemporary Polish interlinear reading accompanies this sheet.
- [x] known-keys: Tested all 103 repository transposition column orders and recovered `ROSSIA Key 15 (17 cols, 238 cells)` via n-gram simulated annealing.
- [n/a] print: Checked repository `PRIOR_ART` summaries only; `DVP SSSR` vol. II/III pages were not consulted directly offline.
- [x] key-rebuild: Verified `ROSSIA Key 15 (17 cols, 238 cells)` with dual 5,000-trial random permutation controls (`0/5,000` exceedances) on a disjoint Russian corpus.
- [x] retry: Re-inspected 2.2x page renders for missing lines, Hughes tape gaps, and repeated groups, achieving `0.0%` unmarked differences on `docs/_replay.py --check`.
- [ ] physical: Companion Polish Cipher Bureau translation/gloss files (`I.301.8.655/1-3`, `I.301.8.632`) and outgoing NKID file copies remain unconsulted offline.
