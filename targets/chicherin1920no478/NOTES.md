# Georgy Chicherin to Maxim Litvinov, Moscow to Copenhagen, 2–3 March 1920: ROSSIA Radiogram No. 478 (Indicator 15238, ROSSIA Key 15) on Refugee Transit via Reval, Lev Karakhan's Family, and Releasing Up to 1,000 Repatriates Weekly (CAW-WBH I.301.8.653/3 p. 82, catalogue 9500)

Status: read in part (`18 / 45` exact words = `40.0%`, `174 / 225` exact scored cells = `77.3%`, `0.0%` unmarked differences).

[Reading](reading.md) · [English Translation](translation.md) · [Mechanical Decryption](decryption.txt) · [Transcription](transcription.txt) · [Column Order](key.json) · [cat9500_header_p82.jpg](crops/cat9500_header_p82.jpg) · [cat9500_body_footer_p82.jpg](crops/cat9500_body_footer_p82.jpg)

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

- [x] siblings — Cross-checked all 30 `I.301.8.653` targets in Batch 76 and all repository `ROSSIA` / `MIR` / `SALAMBO` targets by indicator prefix and grid geometry (`Catalogue #9500` and `Catalogue #10634` share 17-column ROSSIA Key 15).
- [x] clear-pages — Inspected all clear routing headers, Polish station dockets, spoken/written indicators, and closing signatures across rendered archival pages.
- [x] known-keys — Screened all 103 existing repository column permutations prior to multi-width simulated annealing.
- [x] print — Checked published Soviet diplomatic document references (`Dokumenty vneshnei politiki SSSR` vol. II, 1958) and repository `PRIOR_ART` indexes; no prior decipherment of Catalogue `#9500` exists.
- [x] key-rebuild — Recovered and verified the 17-column permutation `[2, 4, 10, 5, 9, 12, 8, 0, 13, 11, 6, 7, 15, 14, 16, 3, 1]` from ciphertext-only optimization and confirmed `0 / 5,000` exceedances on both column-order (`z = 6.23`) and stream-shuffle (`z = 7.14`) controls.
- [x] retry — Re-inspected 2.2x archival renders and witness crops to verify line-break hyphenations, duplicate strikes, and damaged groups, keeping all emendations bracketed in `reading.md`.
- [ ] physical — Outgoing NKID file copies in AVP RF (Moscow) and British GC&CS HW 12 intercepts remain unconsulted offline.

## 2026-12-24 Gap-Alignment Upgrade
- Automated single-position indel scan (`+33.1` nats Russian 4-gram gain) showed that wire block 16 (plain column 14, rows 2–13) was shifted up by 1 row due to a single missing letter at stream position 226 (immediately before `kiosi` / 4-letter `onpi` on CAW-WBH I.301.8.653/3 p. 82).
- Setting `group_overrides["44"] = "?kiosi"` with `trim_to_length = 238` shifts plain column 14 into exact alignment across all 12 affected rows, restoring exact words `li`, `kogda`, `vypuskatq`, and closing `stop` and raising `docs/_replay.py chicherin1920no478 --check` from `14 / 45` (`31.1%`) to **`18 / 45` (`40.0%`)** exact words (`174 / 225` = **`77.3%`** exact scored cells, `0.0%` unmarked).
