# kopp1921no615: Viktor Kopp to Georgy Chicherin and Maxim Litvinov, Berlin to Moscow, 7 July 1921: SWET Radiogram Nr 615 warning against sending former German prize vessels to German ports and regulating Comintern diplomatic courier travel via Abramov (CAW-WBH I.301.8.660/2 p. 30, catalogue 8999)

Status: no write-up (one of the SWET radiograms; see targets/swet1921). Before 25 Dec 2026: read in part (strict cipher-word share `90 / 97 = 92.78%` on `docs/_replay.py --check` with `0.0%` unmarked differences using Craig Vander Galien's unchanged frozen `targets/swet1921/key.tsv` table and `30`-column SWET Order `050` permutation `[15, 0, 11, 4, 12, 21, 6, 29, 13, 28, 9, 16, 26, 19, 23, 3, 22, 1, 2, 5, 14, 18, 20, 25, 27, 17, 7, 8, 10, 24]`; `414 / 421 = 98.3%` exact scored digit pairs).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## 1. Archival Witness and Historical Context

Recorded in `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.660 part 2, PDF p. 30` (`I_301_8_660_2.pdf`, PDF pp. `30`; witness crops: `archive scans (not redistributed): page_030_dispatch.jpg`):

- **Clear heading / docket:** `nr 70 Berlin 1908 = tschitscherin moskau funkspruch nummer 615 vom 7 juli 1921 swet`
- **Dual SWET decimal indicators:** early `6531016022`, late `3322280560` (`842` payload digits = `421` digit pairs, terminal zero fill `3`).

Two-part Berlin-to-Moscow SWET Radiogram Nr 615 of 7 July 1921 from Viktor Kopp to Georgy Chicherin and Maxim Litvinov (30-column Order `050`, `180` raw groups, `842` payload digits): (1) urgently warns Moscow not to send former German ships into German ports prior to a formal intergovernmental settlement—even ships adjudicated by prize courts—citing intelligence that former German shipowners will win arrest injunctions; and (2) replies to Litvinov's Nr 311/4057/s requesting a Diplomatic Courier Department order confirming Kopp's directive to Alexander Abramov restricting unqueried Moscow travel exclusively to travellers carrying formal Comintern organ resolutions.

### Deciphered Text (`reading.md`)

> Повторяю свое предостережение не отправлять в Германию пока не [со]стоялось соглашение с [г]ермпра[в] бывшие немецкие [с]уда и распространяю его даже на те относительно которых состоялось призовое решение. Имею сведения что бывшие владельцы возбудят по прибытии етих судов в герм порты иски об аресте успех которых весьма возможен. Абзац. Для Литвинова. Ваш номер три один один дробь четыре ноль пять семь дробь с. Прошу подт[в]ердить соответствующим приказом по дипкуротделу мое распоряжение Абрамову чтобы им отправлялись без запроса в Моск[ву] толь[к]о те лица относительно которы[х] имеется постановление ответственных органов Коминтерна. Все прочие лица отправляются через полпреда в обычном порядке.

### English Translation (`translation.md`)

> I repeat my warning not to dispatch former German vessels to Germany before an agreement has been concluded with the German Government, and I extend it even to those regarding which a prize-court ruling has been rendered. I have information that upon the arrival of these vessels in German ports the former owners will file lawsuits for arrest, whose success is highly likely. Paragraph. For Litvinov. Your No. 311/4057/s. I ask you to confirm by an appropriate order to the Diplomatic Courier Department my instruction to Abramov that only those persons regarding whom there is a resolution by responsible organs of the Comintern may be dispatched by him without querying Moscow. All other persons are dispatched through the Plenipotentiary Representative in the usual procedure.

## 2. Cryptographic Parameters and Quantitative Controls

- **Cipher system:** Soviet NKID `SWET` 2-digit substitution (`targets/swet1921/key.tsv`, SHA-256 `7d0a1868a08539f8...`, zero cells modified) superenciphered by `30`-column SWET Order `050` permutation `[15, 0, 11, 4, 12, 21, 6, 29, 13, 28, 9, 16, 26, 19, 23, 3, 22, 1, 2, 5, 14, 18, 20, 25, 27, 17, 7, 8, 10, 24]`.
- **5,000-trial statistical controls (`control.py`):**
  1. Table permutation control (5,000 trials): `z = 9.18`, `0 / 5000` exceedances.
  2. `30`-column transposition permutation control (5,000 trials): `z = 14.98`, `0 / 5000` exceedances.
  3. `842`-digit payload stream permutation control (5,000 trials): `z = 15.03`, `0 / 5000` exceedances.

## Transcription doubts

- All six 25-group counters (`00025`..`00150`) align without a single dropped or duplicated group (`180` raw groups, `842` payload digits = `421` pairs, terminal zero fill `3` from `19000`) — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.
- Overtyped typewriter separators (`x`, `¢`, `/`) between adjacent 5-digit groups on PDF p. 30 do not affect digit counts, yielding near-100% clean Russian across all 421 pairs — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 7 bracketed word(s) affected by single-digit wireless reception slips, dropped groups, or mid-grid table transition in Polish intercept sheet - blocker: illegible; Polish radio-intercept copy in I_301_8_660_2.pdf pp. 30 with no parallel NARA M316 or Moscow outgoing copy staged

## Escalation

- [x] siblings: Cross-checked all dispatches in `targets/swet1921/`, `targets/swet1921_latin/`, and Batches 56–60 across `CAW-WBH I.301.8.660` parts 2–5.
- [x] clear-pages: Inspected adjacent pages in `I_301_8_660_2.pdf`; no contemporary Polish Cipher Bureau worksheet or translation accompanies PDF pp. `30`.
- [x] known-keys: Applied Craig Vander Galien's frozen `targets/swet1921/key.tsv` (`SHA-256: 7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`) without modifying or adding a single cell.
- [x] print: Checked *Dokumenty vneshnei politiki SSSR* vol. IV (1921); confidential NKID, Narkomvneshtorg, and Comintern wireless traffic in this intercept series was omitted from published diplomatic volumes.
- [x] key-rebuild: Exact `30`-column Order `050` permutation `[15, 0, 11, 4, 12, 21, 6, 29, 13, 28, 9, 16, 26, 19, 23, 3, 22, 1, 2, 5, 14, 18, 20, 25, 27, 17, 7, 8, 10, 24]` and framing indices are stored in `key.json` and mechanically verified by `replay.py`.
- [x] retry: If NARA RG 59 / M316 or British HW 12 holds a parallel wireless reception of this dispatch, collating the second witness will resolve the remaining bracketed single-digit wireless slips.
- [ ] physical: Consult AVP RF Moscow (NKID cipher files for 1921) and RGASPI (`f. 495` Comintern) for the outgoing signed originals.
