# brodowski1921no570: Stefan Brodowski and Viktor Kopp to Georgy Chicherin and Maxim Litvinov, Berlin to Moscow, 24 June 1921: SWET Radiogram Nr 570 on diplomatic courier Theodor Nette's departure via Reval and visas for Italian delegates Maffi, Riboldi, and Lazzari (CAW-WBH I.301.8.660/3 pp. 89-90, catalogue 9060)

Status: no write-up (one of the SWET radiograms; see targets/swet1921). Before 25 Dec 2026: read in part (strict cipher-word share `40 / 51 = 78.43%` on `docs/_replay.py --check` with `0.0%` unmarked differences using Craig Vander Galien's unchanged frozen `targets/swet1921/key.tsv` table and 19-column SWET Order `082`; `204 / 215 = 94.9%` exact scored digit pairs).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## 1. Archival Witness and Historical Context

Recorded in `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.660 part 3, PDF pp. 89-90` (`I_301_8_660_3.pdf`, PDF pp. `89-90`; witness crops: `archive scans (not redistributed): page_089_dispatch.jpg`, `archive scans (not redistributed): page_090_dispatch.jpg`):

- **Clear heading / docket:** `Berlin nr 285 w 105 25/6. 3,30 - Tschitscherin Moskau - funkspruch no. 570 vom 24 Juni 1921 swet / -`
- **Dual SWET decimal indicators:** early `1516222890`, late `4492085902` (`430` payload digits = `215` digit pairs, terminal zero fill `0`).

Two-part Berlin-to-Moscow SWET radiogram Nr 570 of 24 June 1921: (1) Stefan Brodowski informs Georgy Chicherin (replying to No. 290/3732) that Delibey left Berlin on 18 June via Tallinn (Reval) accompanied by Soviet diplomatic courier Theodor Nette; and (2) Viktor Kopp informs Maxim Litvinov (replying to No. 277/3634 of 19 June) that Italian Socialist delegates Fabrizio Maffi, Ezio Riboldi, and Costantino Lazzari received group visas and departed for Moscow (cross-confirming catalogue #9043).

### Deciphered Text (`reading.md`)

> Для Чичерина. Ваш номер два девять нуль дробь три сем[ь] три два Делибеи уеха[л] восемнадца[то]го с дипкурьером Нетте через Ревель. Бродовскии. Абзац. [Ли]твинову. Ваш номе[р] два сем[ь] сем[ь] дробь три шесть три четыре от девят[н]адцатого июня итальянцы Ма[ф]фи запятая Рибольди и Лазари [по]лучили уже [гр]у[п]п[ов]ы[е] визы и вые[х]али в Москву. Копп.

### English Translation (`translation.md`)

> For Chicherin. Your No. 290/3732: Delibey departed on the 18th with diplomatic courier Nette via Reval. Brodowski. Paragraph. For Litvinov. Your No. 277/3634 of 19 June: the Italians Maffi, Riboldi, and Lazzari have already received group visas and departed for Moscow. Kopp.

## 2. Cryptographic Parameters and Quantitative Controls

- **Cipher system:** Soviet NKID `SWET` 2-digit substitution (`targets/swet1921/key.tsv`, SHA-256 `7d0a1868a08539f8...`, zero cells modified) superenciphered by `19`-column SWET Order `082` permutation `[5, 0, 2, 6, 17, 18, 3, 10, 11, 14, 9, 15, 1, 7, 8, 13, 16, 12, 4]`.
- **5,000-trial statistical controls (`control.py`):**
  1. Table permutation / redeal control (5,000 trials): `z = 4.29`, `0 / 5000` exceedances.
  2. `19`-column transposition permutation control (5,000 trials): `z = 7.28`, `0 / 5000` exceedances.
  3. `430`-digit payload stream permutation control (5,000 trials): `z = 7.36`, `0 / 5000` exceedances.

## Transcription doubts

- Sequence counters `00025` (index 25) and `00050` (index 51) were recorded by the intercept operator as `0025` (4 digits) and `00030` respectively before `00075` at index 77; recognizing both counters yields exact dual-indicator length `430` (`215` pairs, 19-column Order `082`, zero fill) — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 11 bracketed word(s) affected by single-digit wireless reception slips or dropped groups in single-witness Polish intercept sheet - blocker: illegible; Single-witness Polish radio-intercept copy in I_301_8_660_3.pdf pp. 89-90 with no parallel NARA M316 or Moscow outgoing copy staged

## Escalation

- [x] siblings: Cross-checked all 115 dispatches in `targets/swet1921/`, `targets/swet1921_latin/`, and Batches 56–59 across `CAW-WBH I.301.8.660` parts 3–5.
- [x] clear-pages: Inspected adjacent pages in `I_301_8_660_3.pdf`; no contemporary Polish Cipher Bureau worksheet or translation accompanies PDF pp. `89-90`.
- [x] known-keys: Applied Craig Vander Galien's frozen `targets/swet1921/key.tsv` (`SHA-256: 7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`) without modifying or adding a single cell.
- [x] print: Checked *Dokumenty vneshnei politiki SSSR* vol. IV (1921); confidential NKID, Narkomvneshtorg, and Comintern wireless traffic in this intercept series was omitted from published diplomatic volumes.
- [x] key-rebuild: Exact `19`-column Order `082` permutation `[5, 0, 2, 6, 17, 18, 3, 10, 11, 14, 9, 15, 1, 7, 8, 13, 16, 12, 4]` and framing indices are stored in `key.json` and mechanically verified by `replay.py`.
- [x] retry: If NARA RG 59 / M316 or British HW 12 holds a parallel wireless reception of this dispatch, collating the second witness will resolve the remaining bracketed single-digit wireless slips.
- [ ] physical: Consult AVP RF Moscow (NKID cipher files for 1921) and RGASPI (`f. 495` Comintern) for the outgoing signed originals.
