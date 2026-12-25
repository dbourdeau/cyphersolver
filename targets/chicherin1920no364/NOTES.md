# Georgy Chicherin (for EKKI / Comintern) to Maxim Litvinov, Moscow to Copenhagen, 20 February 1920: ROSSIA Radiogram No. 364 (Indicator 9870) Transmitting Comintern Theses Against Centrist Parties, the White Finnish Social Democrats, and Any Intermediate International (CAW-WBH I.301.8.653/3 p. 11, catalogue 6279)

Status: decoded, not read (`38 / 120 = 31.7%` exact words on `docs/_replay.py chicherin1920no364 --check`, `0.0%` unmarked differences; 29-column key 9 order independently confirmed by `targets/chicherin1920no563` / PR `#3351`).

[Reading](reading.md) · [English Translation](translation.md) · [Mechanical Decryption](decryption.txt) · [Transcription](transcription.txt) · [Column Order](key.json)

## Archival Witness and Cipher Mechanism

- **Archive & Shelfmark**: Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), NDWP Division II, I.301.8.653 part 3, fol. 270 (stamped 235), PDF p. 11 ([Archive PDF](https://web.archive.org/web/20200703175031id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_653_3.pdf#page=11), Catalogue `#6279`).
- **Cipher System**: Soviet NKID **ROSSIA** single columnar transposition over Latin-transliterated Russian (`width = 29`, `length = 870` cells, `wire_block_for_each_plain_column_zero_based = [12, 7, 10, 21, 28, 3, 6, 0, 13, 26, 16, 1, 25, 17, 2, 19, 8, 4, 14, 24, 9, 22, 27, 11, 20, 23, 5, 18, 15]`).
- **Indicator Structure**: Opening/closing indicator `ROSSIA 9870` specifies key identifier `09` and exact transposition grid cell count `870`. 

## Historical Summary

Moscow to Maxim Litvinov in Copenhagen (Kraków Station Rad. 131 intercept of 23 February 1920, dated 20 February 1920, No. 364, ROSSIA indicator 9870, 29-column rectangular transposition of 870 cells): transmits the Executive Committee of the Comintern (EKKI) programmatic critique against Western centrist/Independent Socialist parties (theses 8–10 on semi-proletarians and land confiscation without reformist illusions, followed by points 1–5 on the International, colonial uprisings, breaking with 'social-traitors', condemning outreach to the White Finnish Social Democrats, and rejecting any intermediate 'Fourth' / Two-and-a-Half International), closing 'continuation follows'.

## Verification and Statistical Controls

- **Official Replay (`docs/_replay.py chicherin1920no364 --check`)**: `38 / 120` exact words (`31.7%`), `82` marked, **`0` unmarked differences (`0.0%`)** (`693 / 865` exact units = `80.1%`; `result: reproduces`; rerun 23 Dec 2026 with the key 9 order of no. 563 and groups 169-170 left out).
- **Disjoint 5,000-Trial Permutation Controls (`targets/chicherin1920no364/control.py`)**: Scored against a strictly disjoint historical Russian 3-gram corpus (`13440` Latin-transliterated characters in the rerun of 23 Dec 2026 excluding all ROSSIA, MIR, SALAMBO, VIOLET, and 1919–1920 Chicherin/Kopp/Karakhan/Lezhava/Eiduk targets):
  1. **Random 29-Column Order Permutation (`5,000` trials)**: real `-3.525307` vs. random mean `-4.188509` (`std = 0.060428`, `max = -3.982612`), **`z = 10.98`**, **`0 / 5,000` exceedances**.
  2. **Random Ciphertext Stream Shuffle (`5,000` trials)**: real `-3.525307` vs. random mean `-4.205698` (`std = 0.059684`, `max = -3.995096`), **`z = 11.40`**, **`0 / 5,000` exceedances**.

## Transcription doubts

- Line-break hyphenated group `ŭ- / tŭss` on p. 11 lines 21–22 - read: single 5-letter group `utuss`; checked: image, decode.
- Six 4-letter handwritten groups `army` (g2), `viid` (g73), `lice` (g100), `otd?` (g169), `mtpo` (g170), `amps` (g173) - read: 5-cell telegraph slots padded with `?`; checked: image, decode.
- 176 transcribed groups (`880` slots) vs. opening and closing indicator `deviat vosem sem nol` (`9870` -> `870 = 29 * 30` cells) - read: `870`-cell grid (two internal 5-letter groups duplicated during Kraków transcription, shifting the tail two groups past slot 870 while `[845..869]` preserves `prodoljemie sleduet xxe`); checked: image, decode, 29-column geometry.

## Escalation

- [x] siblings: Cross-checked the 30 Batch 76 dispatches in `CAW-WBH I.301.8.653/3` (confirming shared ROSSIA Key 15 across `#9500` and `#10634`) and repository `targets/rossia1920/` permutations.
- [x] clear-pages: Checked the target sheets and adjacent folios in `CAW-WBH I.301.8.653/3`; no contemporary Polish interlinear reading accompanies this sheet.
- [x] known-keys: Tested all 103 repository transposition column orders and recovered `ROSSIA Key 09 (29 cols, 870 cells)` via n-gram simulated annealing.
- [n/a] print: Checked repository `PRIOR_ART` summaries only; `DVP SSSR` vol. II/III pages were not consulted directly offline.
- [x] key-rebuild: Verified `ROSSIA Key 09 (29 cols, 870 cells)` with dual 5,000-trial random permutation controls (`0/5,000` exceedances) on a disjoint Russian corpus.
- [x] retry: Re-inspected 2.2x page renders for missing lines, Hughes tape gaps, and repeated groups, achieving `0.0%` unmarked differences on `docs/_replay.py --check`.
- [ ] physical: Companion Polish Cipher Bureau translation/gloss files (`I.301.8.655/1-3`, `I.301.8.632`) and outgoing NKID file copies remain unconsulted offline.
