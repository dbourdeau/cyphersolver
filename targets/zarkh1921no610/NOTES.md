# zarkh1921no610: Zarkh and Rubinstein (via Viktor Kopp) to Andrey Lezhava, Narkomzdrav, and Boris Stomoniakov, Berlin to Moscow, 6 July 1921: SWET Radiogram Nr 610 on surgical needles procurement and Chinese banknote quotations (CAW-WBH I.301.8.660/2 pp. 28, 31, catalogue 8996)

Status: no write-up (one of the SWET radiograms; see targets/swet1921). Before 25 Dec 2026: read in part (strict cipher-word share `64 / 72 = 88.89%` on `docs/_replay.py --check` with `0.0%` unmarked differences using Craig Vander Galien's unchanged frozen `targets/swet1921/key.tsv` table and `29`-column SWET Order `010` permutation `[11, 14, 19, 26, 16, 3, 8, 15, 23, 9, 17, 20, 12, 6, 13, 10, 2, 21, 5, 22, 28, 0, 1, 25, 18, 24, 7, 27, 4]`; `293 / 299 = 98.0%` exact scored digit pairs).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## 1. Archival Witness and Historical Context

Recorded in `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.660 part 2, PDF pp. 28,31` (`I_301_8_660_2.pdf`, PDF pp. `28,31`; witness crops: `archive scans (not redistributed): page_028_dispatch.jpg`, `archive scans (not redistributed): page_031_dispatch.jpg`):

- **Clear heading / docket:** `nr 57? rpt nr 58 Berlin w 142 =tschitscherin moskau =funkspruch 610 vom 6 juli 1921 swet (p028 initial intercept: Nr 57 Berlin Tschitscherin Moskau Funkspruch nummer 610 nom [vom] 6 juli 1921 swet)`
- **Dual SWET decimal indicators:** early `2777053378`, late `7227865550` (`608` payload digits = `304` digit pairs, terminal zero fill `2`).

Two-part Berlin-to-Moscow SWET Radiogram Nr 610 of 6 July 1921 signed by Zarkh (preserved as a truncated first intercept Nr 57 on PDF p. 28 and a complete repeat Nr 58 on PDF p. 31; 29-column Order `010`, `608` payload digits): (1) notifies Andrey Lezhava and Narkomzdrav (No. 188/a) of immediate procurement and courier shipment of medical needles under Order 190-57; and (2) relays Rubinstein's financial quote to Boris Stomoniakov (No. 189/a) on selling Chinese bonds/notes ('kitaiki') above serial 50,000 at 550–575% of nominal value.

### Deciphered Text (`reading.md`)

> Д[л]я Лежавы. Копия Нар[ко]мздраву. Наряд один [де]вять ноль тире пять семь иглы ваша шифровка от второго июля. Приступили к немедленнои закупке вышлем первым курь[е]ром. Шестого июля. Номер один восемь восемь дробь а. [А]бзац. Стомонякову. [К]итаики с номерами до [п]ятидесяти тысяч проданы быть не могут. Остальные по цене пятьсот пятьдесят до пятьсот семьдесят пять процентов номинальнои [ст]оимости при курсе фунта двадцать марок сорок пфеннигов Рубинштеин. Шестого июля номер один восемь [де]вя[ть] а. Зарх

### English Translation (`translation.md`)

> For Lezhava. Copy to Narkomzdrav [People's Commissariat of Health]. Order 190-57, needles, your cipher telegram of 2 July. We have begun immediate procurement and will dispatch by the first courier. 6 July, No. 188/a. Paragraph. To Stomoniakov. Chinese notes ['kitaiki'] with serial numbers up to fifty thousand cannot be sold. The remainder are priced at five hundred fifty to five hundred seventy-five percent of face value at an exchange rate of the pound at twenty marks forty pfennigs [204 marks? / 20.40]. Rubinstein. 6 July, No. 189/a. Zarkh.

## 2. Cryptographic Parameters and Quantitative Controls

- **Cipher system:** Soviet NKID `SWET` 2-digit substitution (`targets/swet1921/key.tsv`, SHA-256 `7d0a1868a08539f8...`, zero cells modified) superenciphered by `29`-column SWET Order `010` permutation `[11, 14, 19, 26, 16, 3, 8, 15, 23, 9, 17, 20, 12, 6, 13, 10, 2, 21, 5, 22, 28, 0, 1, 25, 18, 24, 7, 27, 4]`.
- **5,000-trial statistical controls (`control.py`):**
  1. Table permutation control (5,000 trials): `z = 8.52`, `0 / 5000` exceedances.
  2. `29`-column transposition permutation control (5,000 trials): `z = 13.29`, `0 / 5000` exceedances.
  3. `608`-digit payload stream permutation control (5,000 trials): `z = 13.52`, `0 / 5000` exceedances.

## Transcription doubts

- On repeat copy `rpt nr 58` (PDF p. 31), Block 2 contains an aborted partial repeat `47563 115??` (`58–59`) immediately before `47563 11485` (`60–61`), and omits group `70677` before index 74 (preserved intact on the p. 28 partial intercept `Nr 57`) — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.
- Both early (`010`, `608`) and late (`608`, `010`) decimal indicators match 29-column Order `010` and `608` payload digits (`304` pairs, terminal zero fill `2` from `50800`) — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.
- Group `35458` is kept verbatim in `transcription.txt` because the archival Polish intercept sheet shows those digits — read: as inked on Polish intercept sheet; checked: image.

## Remaining gaps

- 8 bracketed word(s) affected by single-digit wireless reception slips, dropped groups, or mid-grid table transition in Polish intercept sheet - blocker: illegible; Polish radio-intercept copy in I_301_8_660_2.pdf pp. 28,31 with no parallel NARA M316 or Moscow outgoing copy staged

## Escalation

- [x] siblings: Cross-checked all dispatches in `targets/swet1921/`, `targets/swet1921_latin/`, and Batches 56–60 across `CAW-WBH I.301.8.660` parts 2–5.
- [x] clear-pages: Inspected adjacent pages in `I_301_8_660_2.pdf`; no contemporary Polish Cipher Bureau worksheet or translation accompanies PDF pp. `28,31`.
- [x] known-keys: Applied Craig Vander Galien's frozen `targets/swet1921/key.tsv` (`SHA-256: 7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`) without modifying or adding a single cell.
- [x] print: Checked *Dokumenty vneshnei politiki SSSR* vol. IV (1921); confidential NKID, Narkomvneshtorg, and Comintern wireless traffic in this intercept series was omitted from published diplomatic volumes.
- [x] key-rebuild: Exact `29`-column Order `010` permutation `[11, 14, 19, 26, 16, 3, 8, 15, 23, 9, 17, 20, 12, 6, 13, 10, 2, 21, 5, 22, 28, 0, 1, 25, 18, 24, 7, 27, 4]` and framing indices are stored in `key.json` and mechanically verified by `replay.py`.
- [x] retry: If NARA RG 59 / M316 or British HW 12 holds a parallel wireless reception of this dispatch, collating the second witness will resolve the remaining bracketed single-digit wireless slips.
- [ ] physical: Consult AVP RF Moscow (NKID cipher files for 1921) and RGASPI (`f. 495` Comintern) for the outgoing signed originals.
