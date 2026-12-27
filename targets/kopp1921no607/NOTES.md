# kopp1921no607: Viktor Kopp to Fyodorovsky at NKID Moscow, Berlin to Moscow, 6 July 1921: SWET Radiogram Nr 607 on Vneshtorg payment delays, Izvestia issues 4-5, and book shipments for Gosizdat (CAW-WBH I.301.8.660/2 p. 29, catalogue 8997)

Status: no write-up (one of the SWET radiograms; see targets/swet1921). Before 25 Dec 2026: read in part (strict cipher-word share `21 / 44 = 47.73%` on `docs/_replay.py --check` with `0.0%` unmarked differences using Craig Vander Galien's unchanged frozen `targets/swet1921/key.tsv` table and `19`-column SWET Order `053a` permutation `[1, 8, 4, 6, 12, 7, 13, 16, 0, 9, 10, 3, 2, 5, 14, 17, 11, 15, 18]`; `171 / 201 = 85.1%` exact scored digit pairs).

## 1. Archival Witness and Historical Context

Recorded in `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.660 part 2, PDF p. 29` (`I_301_8_660_2.pdf`, PDF pp. `29`; witness crops: `archive scans (not redistributed): page_029_dispatch.jpg`):

- **Clear heading / docket:** `poz do msp, dnia 8/VII godz 0920. L. 230. / Nr 56 s Berlin w 101 7/5 [7/6?] Tschitscherin Moskau.- Funkspruch nummer 607 vom 6 juli 1921 swet`
- **Dual SWET decimal indicators:** early `1400402278`, late `2237819093` (`408` payload digits = `204` digit pairs, terminal zero fill `2`).

Berlin-to-Moscow SWET Radiogram Nr 607 of 6 July 1921 from Viktor Kopp's mission to Fyodorovsky at NKID Moscow (19-column Order `053a`, `408` payload digits): protests that irregular disbursements from the Berlin Vneshtorg cashier are crippling publishing operations and requests independent credits, reports dispatching regular issues of scientific/technical bulletins, typesetting issues 4–5 of *Novosti*, and starting book shipments for Gosizdat, and asks Moscow to repeat garbled dispatch Nr 73 of 2 July from Osip Pyatnitsky.

### Deciphered Text (`reading.md`)

> Нар[ко]миндел для Федоров[с]кого вся на[ша] работа краине зат[р]уднена неакк[у]ратными [п]латежам[и] ка[с]сы Внешто[р]га. Просим до[б]и[т]ься само[ст]ояте[ль]ных кред[и]тов. Высланы о[че]редны[е] выпуски [Ве]ст[н]и[ка] и Успехов. Номера Новостеи четверт[ы]и и пятыи набраны. Начинае[м] от[с]ылку книг для [Го]сиздата. [Абз]а[ц] ва[ш] семь три от вто[ро]го и[ю]ля от Пя[т]ницк[о]го искажен [по]вторит[е]

### English Translation (`translation.md`)

> Narkomindel, for Fyodorovsky: all our work is extremely hampered by irregular payments from the Vneshtorg cash office. We ask you to secure independent credits. Regular issues of Vestnik [Herald] and Uspekhi [Advances] have been dispatched. Issues four and five of Novosti [News] have been typeset. We are beginning the shipment of books for Gosizdat [State Publishing House]. Paragraph: your No. 73 of 2 July from Pyatnitsky is garbled; please repeat.

## 2. Cryptographic Parameters and Quantitative Controls

- **Cipher system:** Soviet NKID `SWET` 2-digit substitution (`targets/swet1921/key.tsv`, SHA-256 `7d0a1868a08539f8...`, zero cells modified) superenciphered by `19`-column SWET Order `053a` permutation `[1, 8, 4, 6, 12, 7, 13, 16, 0, 9, 10, 3, 2, 5, 14, 17, 11, 15, 18]`.
- **5,000-trial statistical controls (`control.py`):**
  1. Table permutation control (5,000 trials): `z = 4.71`, `0 / 5000` exceedances.
  2. `19`-column transposition permutation control (5,000 trials): `z = 5.87`, `0 / 5000` exceedances.
  3. `408`-digit payload stream permutation control (5,000 trials): `z = 5.98`, `0 / 5000` exceedances.

## Transcription doubts

- Block 1 (`00025..00050`) contains a garbled wireless echo `98792 3.... 98792` (`40–42`, dropping `41–42` restores `25` groups), and Block 3 (`after 00075`) contains a consecutive single-digit wireless correction `44691 44681` (`82–83`, dropping `83` restores exact `408` payload digits with terminal zero fill `2` from `01900`) — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.
- Late indicator (`408`, `053`) and early length (`408`) identify 19-column Order `053` with tail pair `17` and `11`/`15` shifted (`[1, 8, 4, 6, 12, 7, 13, 16, 0, 9, 10, 3, 2, 5, 14, 17, 11, 15, 18]`), labeled `053a` — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 23 bracketed word(s) affected by single-digit wireless reception slips, dropped groups, or mid-grid table transition in Polish intercept sheet - blocker: illegible; Polish radio-intercept copy in I_301_8_660_2.pdf pp. 29 with no parallel NARA M316 or Moscow outgoing copy staged

## Escalation

- [x] siblings: Cross-checked all dispatches in `targets/swet1921/`, `targets/swet1921_latin/`, and Batches 56–60 across `CAW-WBH I.301.8.660` parts 2–5.
- [x] clear-pages: Inspected adjacent pages in `I_301_8_660_2.pdf`; no contemporary Polish Cipher Bureau worksheet or translation accompanies PDF pp. `29`.
- [x] known-keys: Applied Craig Vander Galien's frozen `targets/swet1921/key.tsv` (`SHA-256: 7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`) without modifying or adding a single cell.
- [x] print: Checked *Dokumenty vneshnei politiki SSSR* vol. IV (1921); confidential NKID, Narkomvneshtorg, and Comintern wireless traffic in this intercept series was omitted from published diplomatic volumes.
- [x] key-rebuild: Exact `19`-column Order `053a` permutation `[1, 8, 4, 6, 12, 7, 13, 16, 0, 9, 10, 3, 2, 5, 14, 17, 11, 15, 18]` and framing indices are stored in `key.json` and mechanically verified by `replay.py`.
- [x] retry: If NARA RG 59 / M316 or British HW 12 holds a parallel wireless reception of this dispatch, collating the second witness will resolve the remaining bracketed single-digit wireless slips.
- [ ] physical: Consult AVP RF Moscow (NKID cipher files for 1921) and RGASPI (`f. 495` Comintern) for the outgoing signed originals.
