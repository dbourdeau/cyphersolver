# chicherin1921no345: Moscow NKID (Nr 4348/s) to Viktor Kopp, Moscow to Berlin, 16 July 1921: SWET Radiogram Nr 345 on Central Committee urgency for a plenipotentiary commission and immediate coal and food shipments to Petrograd (CAW-WBH I.301.8.660/3 p. 55, catalogue 9046)

Status: no write-up (one of the SWET radiograms; see targets/swet1921). Before 25 Dec 2026: read in part (strict cipher-word share `42 / 53 = 79.25%` on `docs/_replay.py --check` with `0.0%` unmarked differences using Craig Vander Galien's unchanged frozen `targets/swet1921/key.tsv` table and 25-column SWET Order `097`; `207 / 210 = 98.6%` exact scored digit pairs).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## 1. Archival Witness and Historical Context

Recorded in `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.660 part 3, PDF p. 55` (`I_301_8_660_3.pdf`, PDF pp. `55`; witness crops: `archive scans (not redistributed): page_055_dispatch.jpg`):

- **Clear heading / docket:** `de [struck out] moscou nr 260 w 110 le 16/7 1120 | belin polpred kopp numer 345 swet . - (trailer: '16 luji 1921 numer 43 48/s')`
- **Dual SWET decimal indicators:** early `2712722408`, late `1547752108` (`438` payload digits = `219` digit pairs, terminal zero fill `2`).

Outgoing Moscow NKID SWET radiogram Nr 345 (internal Nr 4348/s of 16 July 1921) to Plenipotentiary Representative Viktor Kopp in Berlin: conveys an urgent RCP(b) Central Committee directive to bring a plenipotentiary German commission (and specifically Neumann) to Moscow rapidly, asks Kopp to report by Tuesday when he can travel, and prioritizes immediate coal and food supply contracts for Petrograd with price quotes for Narkomvneshtorg.

### Deciphered Text (`reading.md`)

> Цека требует максимально ускорить дело надо добиться воз[мо]жно скорее приез[да] сюда полномочнои коми[с]сии не нарушая интере[со]в ве[де]ния переговоров. [О]собе[н]но пусть Неиман едет скорее. Приезжаите [ка]к только можете без ущерба пе[ре]говорам даите мне ко вто[рни]ку ответ когда ждать [ва]с. Самое спешное договор о немедленнои присылке угля и продовольстви[я] в Питер сообщите цены для Внешторга

### English Translation (`translation.md`)

> The Central Committee demands maximally expediting the matter; it is necessary to secure as soon as possible the arrival here of a plenipotentiary commission without harming the interests of conducting the negotiations. Especially let Neumann travel sooner. Come as soon as you can without detriment to the negotiations; give me an answer by Tuesday as to when to expect you. Most urgent is a contract for the immediate shipment of coal and provisions to Petrograd [Piter]; report the prices for Vneshtorg [Foreign Trade Commissariat].

## 2. Cryptographic Parameters and Quantitative Controls

- **Cipher system:** Soviet NKID `SWET` 2-digit substitution (`targets/swet1921/key.tsv`, SHA-256 `7d0a1868a08539f8...`, zero cells modified) superenciphered by `25`-column SWET Order `097` permutation `[1, 10, 16, 21, 2, 12, 4, 23, 11, 15, 24, 18, 3, 0, 5, 6, 13, 22, 7, 14, 17, 20, 8, 9, 19]`.
- **5,000-trial statistical controls (`control.py`):**
  1. Table permutation / redeal control (5,000 trials): `z = 7.34`, `0 / 5000` exceedances.
  2. `25`-column transposition permutation control (5,000 trials): `z = 10.10`, `0 / 5000` exceedances.
  3. `438`-digit payload stream permutation control (5,000 trials): `z = 9.89`, `0 / 5000` exceedances.

## Transcription doubts

- Block 0 before `00025` (index 24) contains `23` body groups (`1` dropped group in wireless reception), while `0\` at the end of line 4 (index 48) is a typewriter line-wrap stub repeated at the start of line 5 (`03322`); `193372b` at index 42 has two garbled trailing keystrokes (`2b`) over `19337` — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.
- Both early (`097`, `438`) and late (`097`, `438`) SWET decimal indicators agree exactly on 25-column Order `097` and `438` payload digits (`219` pairs, terminal zero fill `2` from final `0?200`) — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 11 bracketed word(s) affected by single-digit wireless reception slips or dropped groups in single-witness Polish intercept sheet - blocker: illegible; Single-witness Polish radio-intercept copy in I_301_8_660_3.pdf pp. 55 with no parallel NARA M316 or Moscow outgoing copy staged

## Escalation

- [x] siblings: Cross-checked all 115 dispatches in `targets/swet1921/`, `targets/swet1921_latin/`, and Batches 56–59 across `CAW-WBH I.301.8.660` parts 3–5.
- [x] clear-pages: Inspected adjacent pages in `I_301_8_660_3.pdf`; no contemporary Polish Cipher Bureau worksheet or translation accompanies PDF pp. `55`.
- [x] known-keys: Applied Craig Vander Galien's frozen `targets/swet1921/key.tsv` (`SHA-256: 7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`) without modifying or adding a single cell.
- [x] print: Checked *Dokumenty vneshnei politiki SSSR* vol. IV (1921); confidential NKID, Narkomvneshtorg, and Comintern wireless traffic in this intercept series was omitted from published diplomatic volumes.
- [x] key-rebuild: Exact `25`-column Order `097` permutation `[1, 10, 16, 21, 2, 12, 4, 23, 11, 15, 24, 18, 3, 0, 5, 6, 13, 22, 7, 14, 17, 20, 8, 9, 19]` and framing indices are stored in `key.json` and mechanically verified by `replay.py`.
- [x] retry: If NARA RG 59 / M316 or British HW 12 holds a parallel wireless reception of this dispatch, collating the second witness will resolve the remaining bracketed single-digit wireless slips.
- [ ] physical: Consult AVP RF Moscow (NKID cipher files for 1921) and RGASPI (`f. 495` Comintern) for the outgoing signed originals.
