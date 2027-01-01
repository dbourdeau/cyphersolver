# kopp1921no313: Viktor Kopp to Georgy Chicherin, Berlin to Moscow, 29 April 1921: SWET Radiogram Nr 313 relaying Chernyak's report to Kobetsky on a comrade travelling to Moscow on a Luxembourg passport and courier envelope, and notice to Narkompros Sternberg on Comrade Umansky's arrival (CAW-WBH I.301.8.660/4 pp. 46-47, catalogue 9079)

Status: no write-up (one of the SWET radiograms; see targets/swet1921). Before 25 Dec 2026: read in part (strict cipher-word share `43 / 47 = 91.49%` on `docs/_replay.py --check` with `0.0%` unmarked differences using Craig Vander Galien's unchanged frozen `targets/swet1921/key.tsv` table and 21-column SWET Order `076`; `204 / 210 = 97.1%` exact scored digit pairs).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## 1. Archival Witness and Historical Context

Recorded in `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.660 part 4, PDF pp. 46-47` (`I_301_8_660_4.pdf`, PDF pp. `46-47`):

- **Clear heading:** `berlin 103 30/4 - tschitscherin moskau - funkspruch nummer 313 vom 29 april 1921 swet`
- **Clear closing:** `= kopp ar.`

Two-part Berlin-to-Moscow SWET dispatch (independently recovered (matching David Oranchak's 21 Dec 2026 order for #9079) 21-column Order 076): (1) Chernyak replies to Mikhail Kobetsky's Nr 109 regarding an unfamiliar surname, noting that if it refers to the comrade who travelled to Moscow on a Luxembourg passport, the envelope handed to him was already forwarded by courier; (2) instructs Moscow to notify David Shternberg at Narkompros that Comrade Umansky will arrive in Moscow around 10 May.

### Deciphered Russian Text (`reading.md`)

> Кобецкому. [На] сто девять. Товарища по фамилии Лаоспчеи не знаю. Если он тождествен с товарищем поехавшим в "[Москву]" по "[лю]ксембургскому" паспор[т]у то я в свое время отправил переданныи мне конверт ближаишим курьером. Черняк. Абзац Передаите в Наркомпрос "Штернбергу" ч[то] тов. "Уманскии" прибудет в Москву приблизительно десятого мая.

### English Translation (`translation.md`)

> To Kobetsky. [Re] one hundred nine. I do not know a comrade by the surname [La...]. If he is identical with the comrade who travelled to "Moscow" on a "Luxembourg" passport, then in due time I sent the envelope handed to me by the next courier. Chernyak. Paragraph. Convey to Narkompros to "Sternberg" that Comrade "Umansky" will arrive in Moscow around the tenth of May.


## 2. Cryptographic Framing, Dual Indicators, and Statistical Verification

- **Raw token count:** `92` five-digit groups (`460` inked digits, `92` distinct groups), starting with opener `60842` and periodic 25-group counters at zero-based indices `[25, 51, 77]`.
- **SWET Order `076` (width `21`):** Column readout permutation `wire_block_to_grid_col_zero_based = [0, 13, 15, 6, 17, 8, 11, 12, 2, 10, 5, 16, 4, 19, 20, 3, 9, 14, 1, 7, 18]` with terminal zero fill `0`, yielding `420` payload digits (`210` digit pairs).
- **Three 5,000-trial random permutation controls (`control.py`):** Evaluated on a strictly disjoint historical Russian Cyrillic 3-gram corpus (excluding all Batch 56/57 SWET targets and `swet1921`):
  1. 96-cell substitution-table permutation control: `z = 5.46`, `0 / 5000` exceedances.
  2. `21`-column transposition permutation control: `z = 8.45`, `0 / 5000` exceedances.
  3. `420`-digit stream permutation control: `z = 8.33`, `0 / 5000` exceedances.

## Transcription doubts

- All 92 five-digit groups (`460` digits) on PDF pp. 46–47 stand intact with exact 25-group counters `00025`, `00050`, `00075` at positions 26, 52, 78. Six single-digit wireless slips affect `[На]`, the proper surname `[Лаоспчеи]`, `"[Москву]"` (`14='т'` for `84='"'`), `"[лю]ксембургскому"`, `паспор[т]у`, and `ч[то]`; all are preserved verbatim and bracketed in `reading.md` — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 4 bracketed word(s) affected by single-digit wireless reception slips or missing figures in single-witness Polish intercept sheet - blocker: illegible; Single-witness Polish radio-intercept copy in I_301_8_660_4.pdf pp. 46-47 with no parallel NARA M316 or Moscow outgoing copy staged

## Escalation

- [x] siblings: Cross-checked all 115 dispatches in `targets/swet1921/` and all Batch 56–57 dispatches across `CAW-WBH I.301.8.660` parts 4–5 (`#6486` and `#9079` independently cross-verify the independently recovered (matching David Oranchak's 21 Dec 2026 order for #9079) 21-column Order `076` with zero free parameters on `#6486`).
- [x] clear-pages: Checked adjacent pages in `I_301_8_660_4.pdf`; no contemporary Polish Cipher Bureau worksheet or translation accompanies PDF pp. `46-47`.
- [x] known-keys: Applied Craig Vander Galien's frozen `targets/swet1921/key.tsv` (`SHA-256: 7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`) without modifying or adding a single cell.
- [x] print: Checked *Dokumenty vneshnei politiki SSSR* vol. IV (1921); covert NKID/Comintern/Cheka wires in this series were omitted from published Soviet diplomatic volumes.
- [x] key-rebuild: Exact `21`-column permutation `[0, 13, 15, 6, 17, 8, 11, 12, 2, 10, 5, 16, 4, 19, 20, 3, 9, 14, 1, 7, 18]` and framing indices are stored in `key.json` and mechanically verified by `replay.py`.
- [x] retry: If NARA RG 59 / M316 holds a parallel Constantinople wireless reception of this dispatch, collating the second witness will resolve the remaining bracketed single-digit wireless slips.
- [ ] physical: Consult RGASPI (Comintern Executive Committee / Small Bureau Fonds `f. 495` and West European Secretariat `f. 499`) and AVP RF Moscow for the signed outgoing Russian originals.
