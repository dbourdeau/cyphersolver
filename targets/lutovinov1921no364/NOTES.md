# lutovinov1921no364: Yuri Lutovinov (Boris Stomonyakov) to Georgy Chicherin for Leonid Krasin, Berlin to Moscow, 12 May 1921: SWET Radiogram Nr 364 urgently requesting figures on Russian exportable commodities ahead of a conference with German industrial leaders (CAW-WBH I.301.8.660/4 pp. 125-126, catalogue 9105)

Status: no write-up (one of the SWET radiograms; see targets/swet1921). Before 25 Dec 2026: read in part (strict cipher-word share `49 / 57 = 85.96%` on `docs/_replay.py --check` with `0.0%` unmarked differences using Craig Vander Galien's unchanged frozen `targets/swet1921/key.tsv` table and 29-column SWET Order `033`; `251 / 261 = 96.2%` exact scored digit pairs).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## 1. Archival Witness and Historical Context

Recorded in `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.660 part 4, PDF pp. 125-126` (`I_301_8_660_4.pdf`, PDF pp. 125-126):

- **Clear heading:** `nr 170 berlin w 125 - čičerin moskau - funkspruch 364 vom 12 mai 1921 swet`
- **Clear closing:** `- lutowinow ar -`

Boris Stomonyakov (transmitted via Lutovinov as Berlin-Moscow SWET Nr 364 on 12 May 1921, cross-referencing his 3 May dispatch Nr 329, catalogue #6483) urgently asks Foreign Trade Commissar Leonid Krasin for the categories and approximate quantities of Russian export commodities available over the coming months ahead of an upcoming conference with German industrialists.

### Deciphered Russian Text (`reading.md`)

> Для Красина. Прошу ответить на мою телеграмму три два девять от [третьего] мая относительно товаров [подлежащих] [вывозу] из [России]. Важно особенно знать род и [приблизительное] количество тех материалов которые могут быть вывезены в ближаишие месяцы. Ети сведения необходимы мне для конференции с [руководителями] [германскои] [промышленности] которые пригласили меня для выяснения [возможности] русско германского обмена. Дело срочное. Стомоняков".

### English Translation (`translation.md`)

> For Krasin. I request a reply to my telegram 329 of the third of May concerning goods available for export from Russia. It is especially important to know the kind and approximate quantity of those materials that can be exported in the coming months. This information is essential to me for a conference with leaders of German industry who have invited me to clarify the feasibility of Russian-German trade exchange. The matter is urgent. Stomonyakov.


## 2. Cryptographic Framing, Dual Indicators, and Statistical Verification

- **Raw token count:** `114` five-digit groups (`113` distinct groups), starting with opener `02084` and periodic 25-group counters at zero-based indices `[25, 51, 77, 103]`.
- **SWET Order `033` (width `29`):** Column readout permutation `wire_block_to_grid_col_zero_based = [13, 21, 16, 2, 5, 22, 8, 25, 9, 15, 19, 6, 23, 0, 12, 18, 20, 26, 1, 4, 3, 10, 14, 27, 11, 28, 7, 17, 24]` with terminal zero fill `3`, yielding `522` payload digits (`261` digit pairs).
- **Three 5,000-trial random permutation controls (`control.py`):** Evaluated on a strictly disjoint historical Russian Cyrillic 3-gram corpus (excluding `swet1921`, `swet1921_latin`, and all Batch 56–58 SWET targets):
  1. 96-cell substitution-table permutation control: `z = 8.10`, `0 / 5000` exceedances.
  2. `29`-column transposition permutation control: `z = 11.53`, `0 / 5000` exceedances.
  3. `522`-digit stream permutation control: `z = 11.49`, `0 / 5000` exceedances.

## Transcription doubts

- Periodic counter 00100 at raw index 103 was copied by the intercept clerk as 60100; stripping index 103 alongside counters 00025, 00050, 00075 restores the exact 522-digit payload matching dual indicators a=b=033 and c=e=522 (terminal zero fill = 3) under 29-column Order 033. All `8` word(s) affected by single-digit wireless slips or masked groups are explicitly bracketed in `reading.md` — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 8 bracketed word(s) affected by single-digit wireless reception slips or missing figures in single-witness Polish intercept sheet - blocker: illegible; Single-witness Polish radio-intercept copy in I_301_8_660_4.pdf pp. 125-126 with no parallel NARA M316 or Moscow outgoing copy staged

## Escalation

- [x] siblings: Cross-checked all 115 dispatches in `targets/swet1921/` and all Batch 56–58 dispatches across `CAW-WBH I.301.8.660` parts 4–5.
- [x] clear-pages: Checked adjacent pages in `I_301_8_660_4.pdf`; no contemporary Polish Cipher Bureau worksheet or translation accompanies PDF pp. 125-126.
- [x] known-keys: Applied Craig Vander Galien's frozen `targets/swet1921/key.tsv` (`SHA-256: 7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`) without modifying or adding a single cell.
- [x] print: Checked *Dokumenty vneshnei politiki SSSR* vol. IV (1921); this intercepted wireless text is absent from the published diplomatic volume.
- [x] key-rebuild: Exact `29`-column permutation `[13, 21, 16, 2, 5, 22, 8, 25, 9, 15, 19, 6, 23, 0, 12, 18, 20, 26, 1, 4, 3, 10, 14, 27, 11, 28, 7, 17, 24]` and framing indices are stored in `key.json` and mechanically verified by `replay.py`.
- [x] retry: If NARA RG 59 / M316 holds a parallel Constantinople wireless reception of this dispatch, collating the second witness will resolve the remaining bracketed wireless slips.
- [ ] physical: Consult AVP RF (Foreign Policy Archive of the Russian Federation, Moscow) and RGASPI for the signed outgoing/incoming NKID cipher originals.
