# fedorovsky1921no498: Fedorovsky (Berlin Mission) to Anikst (Narkomtrud) via Georgy Chicherin, Berlin to Moscow, 9 June 1921: SWET Radiogram Nr 498 on families of German workers Pode, Fuegmann, Bans, and Schuetze (CAW-WBH I.301.8.660/2 pp. 81-83, catalogue 9192)

Status: no write-up (one of the SWET radiograms; see targets/swet1921). Before 25 Dec 2026: read in part (strict cipher-word share `31 / 42 = 73.81%` on `docs/_replay.py --check` with `0.0%` unmarked differences using Craig Vander Galien's unchanged frozen `targets/swet1921/key.tsv` table and `20`-column SWET Order `072` permutation `[14, 15, 5, 4, 8, 7, 10, 18, 3, 11, 6, 1, 16, 0, 13, 2, 9, 19, 17, 12]`; `166 / 179 = 92.7%` exact scored digit pairs).

## 1. Archival Witness and Historical Context

Recorded in `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.660 part 2, PDF pp. 81-83` (`I_301_8_660_2.pdf`, PDF pp. `81-83`; witness crops: `archive scans (not redistributed): page_081_dispatch.jpg`, `archive scans (not redistributed): page_082_dispatch.jpg`, `archive scans (not redistributed): page_083_dispatch.jpg`):

- **Clear heading / docket:** `Berlin nr 110 91 10/6 | Tschitscherin moskau funkspruch numer 498 vom 9 juni 1921.- | [p081 bottom right] 179 | [p082 reverse blank sheet with 'Szt. gen.' handwritten] | [p083 top right] 95, 222 | [end of msg on p083] lutwinow`
- **Dual SWET decimal indicators:** early `2717204410`, late `0907565542` (`360` payload digits = `180` digit pairs, terminal zero fill `5`).

Berlin-to-Moscow SWET Radiogram Nr 498 of 9 June 1921 (internal date 8 June, No. 207) signed by immigration representative Nikolai Fedorovsky for Deputy Labor Commissar Abraham Anikst at Narkomtrud (CAW-WBH I.301.8.660/2 pp. 81–83): reports that eight family members of German emigrant workers Pode, Fuegmann, Bans, and Schuetze wish to join them in Moscow, notes that Bans and Schuetze are missing from Berlin's departure rolls, and asks whether they arrived on the April transport before dispatching the families.

### Deciphered Text (`reading.md`)

> Наркомтруд Аниксту семьи Поде Фюгман Банс и Шютце всего восемь человек желают выехать в Мос[к]ву. Банс [и] [Ш]ютце в списках отправле[н]н[ы]х не числятся. Сообщите при[ех]али ли они с апрельским тра[нс]порто[м] [и] отправить ли ети [се]мь[и]. Июня во[с]ьмого номер два но[ль] семь. Федоров[с]кии.

### English Translation (`translation.md`)

> To Narkomtrud, Anikst: the families of Pode, Fuegmann, Bans, and Schuetze, eight persons in all, wish to depart for Moscow. Bans and Schuetze do not appear on the lists of those dispatched. Inform whether they arrived with the April transport and whether to send these families. June eighth, number 207. Fedorovsky.

## 2. Cryptographic Parameters and Quantitative Controls

- **Cipher system:** Soviet NKID `SWET` 2-digit substitution (`targets/swet1921/key.tsv`, SHA-256 `7d0a1868a08539f8...`, zero cells modified) superenciphered by `20`-column SWET Order `072` permutation `[14, 15, 5, 4, 8, 7, 10, 18, 3, 11, 6, 1, 16, 0, 13, 2, 9, 19, 17, 12]`.
- **5,000-trial statistical controls (`control.py`):**
  1. Table permutation control (5,000 trials): `z = 6.15`, `0 / 5000` exceedances.
  2. `20`-column transposition permutation control (5,000 trials): `z = 8.22`, `0 / 5000` exceedances.
  3. `360`-digit payload stream permutation control (5,000 trials): `z = 8.40`, `0 / 5000` exceedances.

## Transcription doubts

- Early (`072`, `360`) and late (`?`, `072`) decimal indicators match 20-column Order `072` and `360` payload digits (`180` pairs, terminal zero fill `5` where final pad group `28174` is a garbled `00000`) — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 11 bracketed word(s) affected by single-digit wireless reception slips, dropped groups, or mid-grid table transition in Polish intercept sheet - blocker: illegible; Polish radio-intercept copy in I_301_8_660_2.pdf pp. 81-83 with no parallel NARA M316 or Moscow outgoing copy staged

## Escalation

- [x] siblings: Cross-checked all dispatches in `targets/swet1921/`, `targets/swet1921_latin/`, and Batches 56–61 across `CAW-WBH I.301.8.660` parts 2–5.
- [x] clear-pages: Inspected adjacent pages in `I_301_8_660_2.pdf`; no contemporary Polish Cipher Bureau worksheet or translation accompanies PDF pp. `81-83`.
- [x] known-keys: Applied Craig Vander Galien's frozen `targets/swet1921/key.tsv` (`SHA-256: 7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`) without modifying or adding a single cell.
- [x] print: Checked *Dokumenty vneshnei politiki SSSR* vol. IV (1921); confidential NKID, Narkomvneshtorg, and Comintern wireless traffic in this intercept series was omitted from published diplomatic volumes.
- [x] key-rebuild: Exact `20`-column Order `072` permutation `[14, 15, 5, 4, 8, 7, 10, 18, 3, 11, 6, 1, 16, 0, 13, 2, 9, 19, 17, 12]` and framing indices are stored in `key.json` and mechanically verified by `replay.py`.
- [x] retry: If NARA RG 59 / M316 or British HW 12 holds a parallel wireless reception of this dispatch, collating the second witness will resolve the remaining bracketed single-digit wireless slips.
- [ ] physical: Consult AVP RF Moscow (NKID cipher files for 1921) and RGASPI (`f. 495` Comintern) for the outgoing signed originals.
