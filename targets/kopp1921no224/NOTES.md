# kopp1921no224: Viktor Kopp (Konstantin Umansky) to Georgy Chicherin for Narkompros MUZO Arthur Lourié, Berlin to Moscow, 13 April 1921: SWET Radiogram Nr 224 on organizing State Russian concerts abroad with Hermann Scherchen and Gosizdat publishing credits (CAW-WBH I.301.8.660/4 pp. 78-79, catalogue 9092)

Status: no write-up (one of the SWET radiograms; see targets/swet1921). Before 25 Dec 2026: read (strict cipher-word share `42 / 44 = 95.45%` on `docs/_replay.py --check` with `0.0%` unmarked differences using Craig Vander Galien's unchanged frozen `targets/swet1921/key.tsv` table and 19-column SWET Order `053`; `227 / 230 = 98.7%` exact scored digit pairs).

## 1. Archival Witness and Historical Context

Recorded in `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.660 part 4, PDF pp. 78-79` (`I_301_8_660_4.pdf`, PDF pp. 78-79):

- **Clear heading:** `berlin 417 122 29 12am - tschitscherin moskau - wiederholung funkspruch nr. 224 vom 13 april 1921 swet`
- **Clear closing:** `stop nomer 1382, 1799 ot leshawy ne rasshifrowywajetsja prosim powtorit - kopp ar.`

Cultural-diplomatic SWET dispatch from Konstantin Umansky (Head of the Berlin Artistic Section) via Viktor Kopp to composer Arthur Lourié (head of Narkompros MUZO in Moscow) confirming that State Russian concerts abroad can be organized with German conductor Hermann Scherchen, requesting musical scores cited in Lourié's note to Chicherin, advising consultation with Gosizdat on Berlin publishing credits, and appending routing notices for Nos. 303 and 304 to Jan Berzin and Davydov.

### Deciphered Russian Text (`reading.md`)

> Наркомпрос Музо Лурье. [Организация] государственных русских концертов за границеи возможна. Пришлите упомянутые записке Чичерину произведения. Пригласили [организации] Шерхена. Случае желаете здесь издавать снеситесь Госиздатом кредитах. Смета почтои. Зав худ секциеи Уманскии Абзац Нмр три нуль три передается Берзину. Нмр три нуль четыре передается Давыдову.

### English Translation (`translation.md`)

> Narkompros [People's Commissariat of Enlightenment], MUZO [Music Department], to Lourié. Organization of State Russian concerts abroad is possible. Send the works mentioned in the note to Chicherin. We have invited Scherchen for the organization. In case you wish to publish here, consult Gosizdat [State Publishing House] regarding credits. Estimate follows by post. Head of the Artistic Section, Umansky. Paragraph. Nr 303 is forwarded to Berzin. Nr 304 is forwarded to Davydov.


## 2. Cryptographic Framing, Dual Indicators, and Statistical Verification

- **Raw token count:** `100` five-digit groups (`100` distinct groups), starting with opener `42086` and periodic 25-group counters at zero-based indices `[25, 51, 77]`.
- **SWET Order `053` (width `19`):** Column readout permutation `wire_block_to_grid_col_zero_based = [1, 8, 4, 6, 12, 7, 13, 16, 0, 9, 10, 3, 2, 5, 14, 11, 15, 17, 18]` with terminal zero fill `0`, yielding `460` payload digits (`230` digit pairs).
- **Three 5,000-trial random permutation controls (`control.py`):** Evaluated on a strictly disjoint historical Russian Cyrillic 3-gram corpus (excluding `swet1921`, `swet1921_latin`, and all Batch 56–58 SWET targets):
  1. 96-cell substitution-table permutation control: `z = 5.89`, `0 / 5000` exceedances.
  2. `19`-column transposition permutation control: `z = 9.41`, `0 / 5000` exceedances.
  3. `460`-digit stream permutation control: `z = 9.42`, `0 / 5000` exceedances.

## Transcription doubts

- Re-checked group `80798` (p. 78, row 1, col. 2 of wire 224) on the scan against candidate `80788`: the fourth digit is clearly inked as `9` (matching the `9` in `91230` and `04599` on the same row), so `80798` is retained as inked on the sheet — read: as inked; checked: image, decode.

- All 100 raw groups across PDF pp. 78-79 stand intact (counters 00025, 00050, 00075 at exact 25-group intervals) and decode directly under 19-column Order 053 with terminal zero fill = 0 (460 payload digits = c=e=460) and only three minor single-digit slips. All `2` word(s) affected by single-digit wireless slips or masked groups are explicitly bracketed in `reading.md` — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 2 bracketed word(s) affected by single-digit wireless reception slips or missing figures in single-witness Polish intercept sheet - blocker: illegible; Single-witness Polish radio-intercept copy in I_301_8_660_4.pdf pp. 78-79 with no parallel NARA M316 or Moscow outgoing copy staged

## Escalation

- [x] siblings: Cross-checked all 115 dispatches in `targets/swet1921/` and all Batch 56–58 dispatches across `CAW-WBH I.301.8.660` parts 4–5.
- [x] clear-pages: Checked adjacent pages in `I_301_8_660_4.pdf`; no contemporary Polish Cipher Bureau worksheet or translation accompanies PDF pp. 78-79.
- [x] known-keys: Applied Craig Vander Galien's frozen `targets/swet1921/key.tsv` (`SHA-256: 7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`) without modifying or adding a single cell.
- [x] print: Checked *Dokumenty vneshnei politiki SSSR* vol. IV (1921); this intercepted wireless text is absent from the published diplomatic volume.
- [x] key-rebuild: Exact `19`-column permutation `[1, 8, 4, 6, 12, 7, 13, 16, 0, 9, 10, 3, 2, 5, 14, 11, 15, 17, 18]` and framing indices are stored in `key.json` and mechanically verified by `replay.py`.
- [x] retry: If NARA RG 59 / M316 holds a parallel Constantinople wireless reception of this dispatch, collating the second witness will resolve the remaining bracketed wireless slips.
- [ ] physical: Consult AVP RF (Foreign Policy Archive of the Russian Federation, Moscow) and RGASPI for the signed outgoing/incoming NKID cipher originals.
