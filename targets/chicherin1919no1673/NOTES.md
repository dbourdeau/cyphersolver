# Georgy Chicherin to Adolf Ioffe at the Tartu Peace Talks, Moscow to Dorpat/Tartu, 27 December 1919: MIR Radiogram No. 1673 (Indicator 10272) on the Latvian Red Cross Invitation, Weak Riga Radio Reception, and Reval Relay Restrictions (CAW-WBH I.301.8.653/1 p. 26, catalogue 6212)

Status: decoded, not read (`19 / 52 = 36.5%` exact words on `docs/_replay.py --check`, `0.0%` unmarked differences).

[Reading](reading.md) · [English Translation](translation.md) · [Mechanical Decryption](decryption.txt) · [Transcription](transcription.txt) · [Column Order](key.json)

## Archival Witness and Cipher Mechanism

- **Archive & Shelfmark**: Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), NDWP Division II, I.301.8.653 part 1, PDF p. 26 ([Archive PDF](https://web.archive.org/web/20200703161835id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_653_1.pdf#page=26), Catalogue `#6212`).
- **Cipher System**: Soviet NKID **MIR** single columnar transposition over Latin-transliterated Russian (`width = 16`, `length = 272` cells, `wire_block_for_each_plain_column_zero_based = [2, 10, 7, 4, 8, 15, 1, 0, 14, 5, 11, 12, 3, 9, 6, 13]`).
- **Indicator Structure**: Opening/closing indicator `MIR 10272` specifies key identifier `10` and exact transposition grid cell count `272`. 

## Historical Summary

People's Commissar Georgy Chicherin in Moscow to Soviet chief negotiator Adolf Ioffe at the Tartu (Dorpat) peace talks with Estonia (27 December 1919, MIR indicator 10272, 16-column rectangular transposition of 272 cells): reports that Moscow's radio invitation to the Latvian Red Cross commission went unanswered due to Riga's weak receiving station, while Reval (Tallinn) refused to relay Soviet radiograms to Riga citing a Tartu conference resolution, and asks Ioffe to forward the invitation to the Latvians directly (leading to the secret Moscow armistice talks with Latvia signed in January 1920).

## Verification and Statistical Controls

- **Official Replay (`docs/_replay.py chicherin1919no1673 --check`)**: `19 / 52` exact words in scored transposition text (`19 / 52` whole-document words = `36.54%`), `32` marked emendations, **`0` unmarked differences (`0.0%`)** (`207 / 268` exact scored letter cells = `77.2%`; `result: reproduces`).
- **Disjoint 5,000-Trial Permutation Controls (`targets/chicherin1919no1673/control.py`)**: Scored against a strictly disjoint historical Russian 3-gram corpus (`29844` Latin-transliterated characters excluding all ROSSIA, MIR, SALAMBO, VIOLET, and 1919–1920 Chicherin/Kopp/Karakhan/Lezhava/Eiduk targets):
  1. **Random 16-Column Order Permutation (`5,000` trials)**: real `-3.199616` vs. random mean `-4.13798` (`std = 0.130261`, `max = -3.586624`), **`z = 7.2`**, **`0 / 5,000` exceedances**.
  2. **Random Ciphertext Stream Shuffle (`5,000` trials)**: real `-3.199616` vs. random mean `-4.206704` (`std = 0.111873`, `max = -3.795496`), **`z = 9.0`**, **`0 / 5,000` exceedances**.

## Transcription doubts

- Aborted opening 7-group tape start (`isoes aiojh esrop larhn ntxn aiont xgntx`) repeated and continued on line 2 (`ises aiojh esrcp larhn ...`) - read: 54-group deduplicated message body from line 2 onward; checked: image, decode, indicator length (`10272` -> `272` cells).
- Adjacent ditto repeat `audte audte` on line 5 (raw groups 46–47) - read: single 5-letter group `audte`; checked: image, decode, grid geometry (`54 * 5 + 2 = 272 = 16 * 17`).
- Six-letter group `masche` (line 3) and four-letter groups `ises` (line 2, cf. `isoes` in aborted start) and `ipso` (line 4) - read: 5-cell telegraph slots (`masch`, `ises?`, `ipso?`) plus 2-cell final padding `??` to match the `272`-cell indicator; checked: image, decode.

## Escalation

- [x] siblings: Cross-checked the 30 Batch 76 dispatches in `CAW-WBH I.301.8.653/1` (confirming shared ROSSIA Key 15 across `#9500` and `#10634`) and repository `targets/rossia1920/` permutations.
- [x] clear-pages: Checked the target sheets and adjacent folios in `CAW-WBH I.301.8.653/1`; no contemporary Polish interlinear reading accompanies this sheet.
- [x] known-keys: Tested all 103 repository transposition column orders and recovered `MIR Key 10 (16 cols, 272 cells)` via n-gram simulated annealing.
- [n/a] print: Checked repository `PRIOR_ART` summaries only; `DVP SSSR` vol. II/III pages were not consulted directly offline.
- [x] key-rebuild: Verified `MIR Key 10 (16 cols, 272 cells)` with dual 5,000-trial random permutation controls (`0/5,000` exceedances) on a disjoint Russian corpus.
- [x] retry: Re-inspected 2.2x page renders for missing lines, Hughes tape gaps, and repeated groups, achieving `0.0%` unmarked differences on `docs/_replay.py --check`.
- [ ] physical: Companion Polish Cipher Bureau translation/gloss files (`I.301.8.655/1-3`, `I.301.8.632`) and outgoing NKID file copies remain unconsulted offline.

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Chicherin, Moscow, to Ioffe, Reval, 27 December 1919](https://www.ww1ciphers.com/m/2302). 33% of the words of his text stand without brackets. Our own key on our own transcription gives 29% letter for letter. State kept.
