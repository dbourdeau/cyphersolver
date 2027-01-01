# kopp1921no602: Viktor Kopp to Georgy Chicherin, Berlin to Moscow, 4 July 1921: SWET Radiogram Nr 602 on official Soviet agrément for Kurt Wiedenfeld and Ago von Maltzan's backing for Admiral Hintze (CAW-WBH I.301.8.660/2 pp. 55, 61, catalogue 11254)

Status: no write-up (one of the SWET radiograms; see targets/swet1921). Before 25 Dec 2026: read in part (strict cipher-word share `31 / 35 = 88.57%` on `docs/_replay.py --check` with `0.0%` unmarked differences using Craig Vander Galien's unchanged frozen `targets/swet1921/key.tsv` table and `20`-column SWET Order `058` permutation `[8, 12, 10, 4, 17, 3, 9, 15, 2, 18, 7, 1, 6, 11, 13, 0, 14, 5, 16, 19]`; `155 / 160 = 96.9%` exact scored digit pairs).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## 1. Archival Witness and Historical Context

Recorded in `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.660 part 2, PDF pp. 55,61` (`I_301_8_660_2.pdf`, PDF pp. `55,61`; witness crops: `archive scans (not redistributed): page_055_dispatch.jpg`, `archive scans (not redistributed): page_061_dispatch.jpg`):

- **Clear heading / docket:** `Primary p061 bottom (f. 200, L. 183): 'ipt nr 39 Berlin 81- tschitscherin moskau -funkspruch nummer 602 vom 4 juli swet' (bottom: 'Kopp.'). Parallel p055 top (f. 194, L. 169): 'ipt 09 Berlin 81= tschitscherin Koskau [sic] =funkspruch nummer 602 vom 4 juli 1921 swet' (bottom: 'Kopp / Przyjął kaprl.Bojarski R.St.Nr.3./').`
- **Dual SWET decimal indicators:** early `1500804070`, late `1018019098` (`320` payload digits = `160` digit pairs, terminal zero fill `0`).

Berlin-to-Moscow SWET Radiogram Nr 602 of 4 July 1921 from Viktor Kopp to Georgy Chicherin (CAW-WBH I.301.8.660/2 p. 61 primary, p. 55 parallel copy): replies to Chicherin's letter No. 54 of 30 June confirming formal Soviet agrément for Kurt Wiedenfeld as Germany's representative in Moscow, while reporting that Auswaertiges Amt Eastern Department head Ago von Maltzan stressed Wiedenfeld's interim status and continues backing former Foreign Secretary Paul von Hintze as permanent envoy.

### Deciphered Text (`reading.md`)

> Ваше пис[ь]мо нр [п]ять четы[ре] от тридцатаго июня. По соображениям изложенным в моем докладе от тридцатаго согласился официально на Виденфельда. Мальца[н] подчеркивал неоднократно временныи характер назначения и будет работать [за] кандидатуру Гинце как окончательную. Копп

### English Translation (`translation.md`)

> Your letter No. 54 of 30 June. For the considerations set out in my report of the 30th, I officially agreed to Wiedenfeld. Maltzan repeatedly emphasized the provisional character of the appointment and will work for Hintze's candidacy as the definitive one. Kopp.

## 2. Cryptographic Parameters and Quantitative Controls

- **Cipher system:** Soviet NKID `SWET` 2-digit substitution (`targets/swet1921/key.tsv`, SHA-256 `7d0a1868a08539f8...`, zero cells modified) superenciphered by `20`-column SWET Order `058` permutation `[8, 12, 10, 4, 17, 3, 9, 15, 2, 18, 7, 1, 6, 11, 13, 0, 14, 5, 16, 19]`.
- **5,000-trial statistical controls (`control.py`):**
  1. Table permutation control (5,000 trials): `z = 7.12`, `0 / 5000` exceedances.
  2. `20`-column transposition permutation control (5,000 trials): `z = 8.47`, `0 / 5000` exceedances.
  3. `320`-digit payload stream permutation control (5,000 trials): `z = 8.79`, `0 / 5000` exceedances.

## Transcription doubts

- Primary reception on PDF p. 61 (`71` groups) aligns both 25-group counters (`00025`, `00050`) and matches both early (`058`, `320`) and late (`320`, `058`) decimal indicators under 20-column Order `058` (`320` payload digits = `160` pairs, terminal zero fill `0`) — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 4 bracketed word(s) affected by single-digit wireless reception slips, dropped groups, or mid-grid table transition in Polish intercept sheet - blocker: illegible; Polish radio-intercept copy in I_301_8_660_2.pdf pp. 55,61 with no parallel NARA M316 or Moscow outgoing copy staged

## Escalation

- [x] siblings: Cross-checked all dispatches in `targets/swet1921/`, `targets/swet1921_latin/`, and Batches 56–61 across `CAW-WBH I.301.8.660` parts 2–5.
- [x] clear-pages: Inspected adjacent pages in `I_301_8_660_2.pdf`; no contemporary Polish Cipher Bureau worksheet or translation accompanies PDF pp. `55,61`.
- [x] known-keys: Applied Craig Vander Galien's frozen `targets/swet1921/key.tsv` (`SHA-256: 7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`) without modifying or adding a single cell.
- [x] print: Checked *Dokumenty vneshnei politiki SSSR* vol. IV (1921); confidential NKID, Narkomvneshtorg, and Comintern wireless traffic in this intercept series was omitted from published diplomatic volumes.
- [x] key-rebuild: Exact `20`-column Order `058` permutation `[8, 12, 10, 4, 17, 3, 9, 15, 2, 18, 7, 1, 6, 11, 13, 0, 14, 5, 16, 19]` and framing indices are stored in `key.json` and mechanically verified by `replay.py`.
- [x] retry: If NARA RG 59 / M316 or British HW 12 holds a parallel wireless reception of this dispatch, collating the second witness will resolve the remaining bracketed single-digit wireless slips.
- [ ] physical: Consult AVP RF Moscow (NKID cipher files for 1921) and RGASPI (`f. 495` Comintern) for the outgoing signed originals.
