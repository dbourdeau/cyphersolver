# brodowski1921no572: Stefan Brodowski to Georgy Chicherin, Berlin to Moscow, 27 June 1921: SWET Radiogram Nr 572 for Lozovsky on Profintern delegates and Monotype paper rolls (CAW-WBH I.301.8.660/2 p. 80, catalogue 9189)

Status: no write-up (one of the SWET radiograms; see targets/swet1921). Before 25 Dec 2026: read (short-text floor: 1 hole in 31 words; strict cipher-word share `30 / 31 = 96.77%` on `docs/_replay.py --check` with `0.0%` unmarked differences using Craig Vander Galien's unchanged frozen `targets/swet1921/key.tsv` table and `17`-column SWET Order `067` permutation `[16, 0, 6, 14, 2, 7, 15, 1, 8, 5, 9, 11, 12, 4, 10, 13, 3]`; `141 / 145 = 97.2%` exact scored digit pairs).

## 1. Archival Witness and Historical Context

Recorded in `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.660 part 2, PDF p. 80` (`I_301_8_660_2.pdf`, PDF pp. `80`; witness crops: `archive scans (not redistributed): page_080_dispatch.jpg`):

- **Clear heading / docket:** `Nauen do Moskwy, dnia 28/VI godz 19.40.- 1.480.- | [top right] 219 | Nr 304 Berlin 76 28.- Tschitscherine Moskau.- Funkspruch nummer 572 vom 27 juni 1921 swet | [signature after body] Brodovsky.-`
- **Dual SWET decimal indicators:** early `9214707080`, late `6620085247` (`290` payload digits = `145` digit pairs, terminal zero fill `0`).

Berlin-to-Moscow SWET Radiogram Nr 572 of 27 June 1921 from Stefan Bratman-Brodowski to Georgy Chicherin (CAW-WBH I.301.8.660/2 p. 80): reports to International Council of Trade Unions (Mezhsovprof / Profintern) secretary Solomon Lozovsky that delegates Franz, Mittelstaedt, Firmbach, and Rott were each issued ten rolls of Monotype typesetting paper (parcels 4–11), and asks Moscow to repeat undecipherable wire No. 294 of 25 June.

### Deciphered Text (`reading.md`)

> Межсовпроф Лозовскому делегаты Франц Миттельштедт Фирмбах и Ротт получили по десять катушек монотипнои бумаги. Номера пакетов четыре до одинадцат[и]. Абзац ваша два девять четыре от два пять июня не расшифровывается повторите

### English Translation (`translation.md`)

> To Mezhsovprof, Lozovsky: delegates Franz, Mittelstaedt, Firmbach, and Rott each received ten rolls of Monotype paper. Parcel numbers four to eleven. Paragraph. Your No. 294 of 25 June cannot be deciphered; repeat.

## 2. Cryptographic Parameters and Quantitative Controls

- **Cipher system:** Soviet NKID `SWET` 2-digit substitution (`targets/swet1921/key.tsv`, SHA-256 `7d0a1868a08539f8...`, zero cells modified) superenciphered by `17`-column SWET Order `067` permutation `[16, 0, 6, 14, 2, 7, 15, 1, 8, 5, 9, 11, 12, 4, 10, 13, 3]`.
- **5,000-trial statistical controls (`control.py`):**
  1. Table permutation control (5,000 trials): `z = 5.97`, `0 / 5000` exceedances.
  2. `17`-column transposition permutation control (5,000 trials): `z = 7.92`, `0 / 5000` exceedances.
  3. `290`-digit payload stream permutation control (5,000 trials): `z = 7.76`, `0 / 5000` exceedances.

## Transcription doubts

- Scan-verification pass (25 Dec 2026, 220 DPI crop of p. 80): `44130` shows `1` overtyped on `4` (`14130`), resolving `[А]бзац` → `Абзац`; only `одинадцат[и]` remains bracketed (absorbing the four unrendered letters `цизе`, `21 01 15 40`, between `одинадцати.` and `Абзац`), giving 30/31 unbracketed words (96.8%; `docs/_replay.py` scores 31/31 words, 141/145 = 97.2% exact pairs, 4 marked units) — read: overtyped `1`/`4` confirmed on scan; checked: image, decode.
- Both early (`067`, `290`) and late (`290`, `067`) decimal indicators match 17-column Order `067` and `290` payload digits (`145` pairs, terminal zero fill `0`) — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 1 bracketed word(s) affected by single-digit wireless reception slips, dropped groups, or mid-grid table transition in Polish intercept sheet - blocker: illegible; Polish radio-intercept copy in I_301_8_660_2.pdf pp. 80 with no parallel NARA M316 or Moscow outgoing copy staged

## Escalation

- [x] siblings: Cross-checked all dispatches in `targets/swet1921/`, `targets/swet1921_latin/`, and Batches 56–61 across `CAW-WBH I.301.8.660` parts 2–5.
- [x] clear-pages: Inspected adjacent pages in `I_301_8_660_2.pdf`; no contemporary Polish Cipher Bureau worksheet or translation accompanies PDF pp. `80`.
- [x] known-keys: Applied Craig Vander Galien's frozen `targets/swet1921/key.tsv` (`SHA-256: 7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`) without modifying or adding a single cell.
- [x] print: Checked *Dokumenty vneshnei politiki SSSR* vol. IV (1921); confidential NKID, Narkomvneshtorg, and Comintern wireless traffic in this intercept series was omitted from published diplomatic volumes.
- [x] key-rebuild: Exact `17`-column Order `067` permutation `[16, 0, 6, 14, 2, 7, 15, 1, 8, 5, 9, 11, 12, 4, 10, 13, 3]` and framing indices are stored in `key.json` and mechanically verified by `replay.py`.
- [x] retry: If NARA RG 59 / M316 or British HW 12 holds a parallel wireless reception of this dispatch, collating the second witness will resolve the remaining bracketed single-digit wireless slips.
- [ ] physical: Consult AVP RF Moscow (NKID cipher files for 1921) and RGASPI (`f. 495` Comintern) for the outgoing signed originals.
