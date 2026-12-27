# kopp1921no219: Viktor Kopp (Fedorovsky) to Georgy Chicherin for Narkomtrud Anikst, Berlin to Moscow, 12 April 1921: SWET Radiogram Nr 219 (internal Nr 189) announcing departure of 135 workers and families from Stettin to Reval with engineer Lozeelich and interpreter Dyskin (CAW-WBH I.301.8.660/4 p. 50, catalogue 9087)

Status: no write-up (one of the SWET radiograms; see targets/swet1921). Before 25 Dec 2026: read (strict cipher-word share `35 / 36 = 97.22%` on `docs/_replay.py --check` with `0.0%` unmarked differences using Craig Vander Galien's unchanged frozen `targets/swet1921/key.tsv` table and 23-column SWET Order `059`; `160 / 161 = 99.4%` exact scored digit pairs).

## 1. Archival Witness and Historical Context

Recorded in `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.660 part 4, PDF p. 50` (`I_301_8_660_4.pdf`, PDF p. 50):

- **Clear heading:** `nr. 443 s berlin - tschitscherin moskau - wiederholung funkspruch nummer 219 vom 12 april swet 04862`
- **Clear closing:** `kopp ar`

Retransmitted Berlin-to-Moscow SWET dispatch Nr 219 (internal Nr 189 of 12 April 1921) from Soviet technical-immigration representative Fedorovsky to Deputy Labour Commissar Abraham Anikst reporting the departure from Stettin to Reval of 135 workers and family members led by engineer Lozeelich and interpreter Dyskin.

### Deciphered Russian Text (`reading.md`)

> Наркомтруд [Аниксту]. Завтра выезжают из Штеттина в Ревель транспорт рабочих с семьями инженера Лозеелич в сопровождении дольметчера Дыскина всего сто тридцать пять человек. Прошу принять меры к их встрече. Номер сто восемьдесят девять апреля двенадцатого. Федоровскии

### English Translation (`translation.md`)

> Narkomtrud [People's Commissariat of Labour], to Anikst. Tomorrow a transport of workers with families of engineer Lozeelich departs from Stettin for Reval accompanied by interpreter [Dolmetscher] Dyskin, one hundred thirty-five persons in total. I request that measures be taken to meet them. Number one hundred eighty-nine, April twelfth. Fedorovsky.


## 2. Cryptographic Framing, Dual Indicators, and Statistical Verification

- **Raw token count:** `72` five-digit groups (`72` distinct groups), starting with opener `04862` and periodic 25-group counters at zero-based indices `[25, 51]`.
- **SWET Order `059` (width `23`):** Column readout permutation `wire_block_to_grid_col_zero_based = [0, 19, 2, 10, 11, 14, 22, 7, 17, 12, 20, 5, 8, 13, 16, 18, 21, 3, 4, 1, 9, 15, 6]` with terminal zero fill `3`, yielding `322` payload digits (`161` digit pairs).
- **Three 5,000-trial random permutation controls (`control.py`):** Evaluated on a strictly disjoint historical Russian Cyrillic 3-gram corpus (excluding `swet1921`, `swet1921_latin`, and all Batch 56–58 SWET targets):
  1. 96-cell substitution-table permutation control: `z = 8.23`, `0 / 5000` exceedances.
  2. `23`-column transposition permutation control: `z = 10.38`, `0 / 5000` exceedances.
  3. `322`-digit stream permutation control: `z = 10.85`, `0 / 5000` exceedances.

## Transcription doubts

- Periodic counter 00025 at raw index 25 was abbreviated as 4-digit 0025 by the Polish intercept clerk; stripping it alongside 00050 at index 51 yields the exact 322-digit payload predicted by both indicators (a=b=059, c=e=322) with near-100% literal precision. All `1` word(s) affected by single-digit wireless slips or masked groups are explicitly bracketed in `reading.md` — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 1 bracketed word(s) affected by single-digit wireless reception slips or missing figures in single-witness Polish intercept sheet - blocker: illegible; Single-witness Polish radio-intercept copy in I_301_8_660_4.pdf p. 50 with no parallel NARA M316 or Moscow outgoing copy staged

## Escalation

- [x] siblings: Cross-checked all 115 dispatches in `targets/swet1921/` and all Batch 56–58 dispatches across `CAW-WBH I.301.8.660` parts 4–5.
- [x] clear-pages: Checked adjacent pages in `I_301_8_660_4.pdf`; no contemporary Polish Cipher Bureau worksheet or translation accompanies PDF p. 50.
- [x] known-keys: Applied Craig Vander Galien's frozen `targets/swet1921/key.tsv` (`SHA-256: 7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`) without modifying or adding a single cell.
- [x] print: Checked *Dokumenty vneshnei politiki SSSR* vol. IV (1921); this intercepted wireless text is absent from the published diplomatic volume.
- [x] key-rebuild: Exact `23`-column permutation `[0, 19, 2, 10, 11, 14, 22, 7, 17, 12, 20, 5, 8, 13, 16, 18, 21, 3, 4, 1, 9, 15, 6]` and framing indices are stored in `key.json` and mechanically verified by `replay.py`.
- [x] retry: If NARA RG 59 / M316 holds a parallel Constantinople wireless reception of this dispatch, collating the second witness will resolve the remaining bracketed wireless slips.
- [ ] physical: Consult AVP RF (Foreign Policy Archive of the Russian Federation, Moscow) and RGASPI for the signed outgoing/incoming NKID cipher originals.
