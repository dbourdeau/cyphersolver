# Georgy Chicherin to Maxim Litvinov (for Relay to Viktor Kopp), Moscow to Copenhagen, 8 March 1920: Hybrid ROSSIA Radiogram No. 577 / Urgent Series 322 (Indicator 15136, ROSSIA Key 15 Outer Wrapper + 230-Group Inner Kopp Numeric Cipher) (CAW-WBH I.301.8.653/4 pp. 12–13, catalogue 10634)

Status: decoded, not read (`8 / 24 = 33.3%` exact words on `docs/_replay.py --check`, `0.0%` unmarked differences).

[Reading](reading.md) · [English Translation](translation.md) · [Mechanical Decryption](decryption.txt) · [Transcription](transcription.txt) · [Column Order](key.json)

## Archival Witness and Cipher Mechanism

- **Archive & Shelfmark**: Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), NDWP Division II, I.301.8.653 part 4, leaves 400–401, PDF pp. 12–13 ([Archive PDF](https://web.archive.org/web/20200703160304id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_653_4.pdf#page=12), Catalogue `#10634`).
- **Cipher System**: Soviet NKID **ROSSIA** single columnar transposition over Latin-transliterated Russian (`width = 17`, `length = 136` cells, `wire_block_for_each_plain_column_zero_based = [2, 4, 10, 5, 9, 12, 8, 0, 13, 11, 6, 7, 15, 14, 16, 3, 1]`).
- **Indicator Structure**: Opening/closing indicator `ROSSIA 15136` specifies key identifier `15` and exact transposition grid cell count `136`. Establishes 17-column ROSSIA Key 15 (`[2, 4, 10, 5, 9, 12, 8, 0, 13, 11, 6, 7, 15, 14, 16, 3, 1]`), which simultaneously deciphers Catalogue #9500 (`targets/chicherin1920no478`, indicator `ROSSIA 15238`, 238 cells).

## Historical Summary

Georgy Chicherin in Moscow to Maxim Litvinov in Copenhagen (Polish Field Station No. 22 typed intercept of 8 March 1920, urgent series 322, radio 399 / dispatch No. 577, indicator ROSSIA 15136): hybrid two-system dispatch whose opening 27 five-letter groups (135 visible letters + 1 trailing cell = 136 = 17 x 8 cells) decipher under 17-column ROSSIA Key 15 ('Forward to Kopp the following telegram, which is enciphered in his cipher and contains mainly the information given to you in number 320:'), explaining the abrupt mid-page switch to 230 five-digit groups (beginning with repeated indicator 15136, flat 2-digit pair IC = 0.0101 across 99/100 active pairs) enciphered in Viktor Kopp's March 1920 Berlin additive numeric cipher. Recovering ROSSIA Key 15 here also unlocked sibling dispatch No. 478 (Catalogue #9500, ROSSIA 15238).

## Verification and Statistical Controls

- **Official Replay (`docs/_replay.py chicherin1920no577 --check`)**: `8 / 24` exact words in scored transposition text (`8 / 254` whole-document words = `3.15%`), `16` marked emendations, **`0` unmarked differences (`0.0%`)** (`115 / 135` exact scored letter cells = `85.2%`; `result: reproduces`).
- **Disjoint 5,000-Trial Permutation Controls (`targets/chicherin1920no577/control.py`)**: Scored against a strictly disjoint historical Russian 3-gram corpus (`29844` Latin-transliterated characters excluding all ROSSIA, MIR, SALAMBO, VIOLET, and 1919–1920 Chicherin/Kopp/Karakhan/Lezhava/Eiduk targets):
  1. **Random 17-Column Order Permutation (`5,000` trials)**: real `-2.891689` vs. random mean `-4.217609` (`std = 0.172564`, `max = -3.611519`), **`z = 7.68`**, **`0 / 5,000` exceedances**.
  2. **Random Ciphertext Stream Shuffle (`5,000` trials)**: real `-2.891689` vs. random mean `-4.262656` (`std = 0.166472`, `max = -3.670724`), **`z = 8.24`**, **`0 / 5,000` exceedances**.

## Transcription doubts

- 27 five-letter alphabetic groups (`135` letters) vs. indicator `ROSSIA 15136` (`odin piat odin tri schest` = Key `15`, `136 = 17 * 8` cells) - read: `135` visible letters plus `1` missing cell `?` at slot `135` (inside final `dvoetoch[i]e x`), followed by `230` five-digit inner Kopp cipher groups (`15136 ... 62450`) left unvalued and deducted in full from whole-document `fraction_read`; checked: image, decode, sibling Key 15 match on Catalogue `#9500`.

## Escalation

- [x] siblings: Cross-checked the 30 Batch 76 dispatches in `CAW-WBH I.301.8.653/4` (confirming shared ROSSIA Key 15 across `#9500` and `#10634`) and repository `targets/rossia1920/` permutations.
- [x] clear-pages: Checked the target sheets and adjacent folios in `CAW-WBH I.301.8.653/4`; no contemporary Polish interlinear reading accompanies this sheet.
- [x] known-keys: Tested all 103 repository transposition column orders and recovered `ROSSIA Key 15 (17 cols, 136 cells)` via n-gram simulated annealing.
- [n/a] print: Checked repository `PRIOR_ART` summaries only; `DVP SSSR` vol. II/III pages were not consulted directly offline.
- [x] key-rebuild: Verified `ROSSIA Key 15 (17 cols, 136 cells)` with dual 5,000-trial random permutation controls (`0/5,000` exceedances) on a disjoint Russian corpus.
- [x] retry: Re-inspected 2.2x page renders for missing lines, Hughes tape gaps, and repeated groups, achieving `0.0%` unmarked differences on `docs/_replay.py --check`.
- [ ] physical: Companion Polish Cipher Bureau translation/gloss files (`I.301.8.655/1-3`, `I.301.8.632`) and outgoing NKID file copies remain unconsulted offline.

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [CAW-WBH, I.301.8.653/4, p. 12, 8 March 1920](https://www.ww1ciphers.com/m/15029). 18% of the words of his text stand without brackets. Our own key on our own transcription gives 18% letter for letter. State kept.
