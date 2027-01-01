# kopp1921count168: Viktor Kopp and Zarkh to Georgy Chicherin and Leonid Krasin, Berlin to Moscow, 2 August 1921: SWET Radiogram Nr 733 on German minesweeping off the Murman coast and stalled barter currency transfers (CAW-WBH I.301.8.660/2 pp. 72-73, catalogue 9183)

Status: no write-up (one of the SWET radiograms; see targets/swet1921). Before 25 Dec 2026: read in part (strict cipher-word share `65 / 83 = 78.31%` on `docs/_replay.py --check` with `0.0%` unmarked differences using Craig Vander Galien's unchanged frozen `targets/swet1921/key.tsv` table and `28`-column SWET Order `032` permutation `[1, 13, 26, 6, 16, 17, 14, 0, 7, 15, 18, 5, 8, 11, 19, 22, 4, 24, 2, 3, 12, 21, 23, 9, 25, 10, 20, 27]`; `330 / 357 = 92.4%` exact scored digit pairs).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## 1. Archival Witness and Historical Context

Recorded in `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.660 part 2, PDF pp. 72-73` (`I_301_8_660_2.pdf`, PDF pp. `72-73`; witness crops: `archive scans (not redistributed): page_072_dispatch.jpg`, `archive scans (not redistributed): page_073_dispatch.jpg`):

- **Clear heading / docket:** `Stała Stacja Radjotelegraf. Grudziądz. L.dz. 2222 | [top right] 211 (underlined), red I (underlined), Przyjęto 3/4 sierpnia 1921r. | Berlin nr. 22 w 168 Tschitscherin Moscou funkspruch nr. 733 vom 2 august 1921 swet: | [p072 bottom right] 170 | [p073 top right] red II (underlined), 212 | [signature after body] (nr. 23 Berlin) Kopp przyjął sierż. Wierzcholski`
- **Dual SWET decimal indicators:** early `2?75228218`, late `5442865592` (`728` payload digits = `364` digit pairs, terminal zero fill `2`).

Berlin-to-Moscow SWET Radiogram Nr 733 (word count 168; the next wire on p. 73 is Nr 734) of 2 August 1921 from Viktor Kopp to Georgy Chicherin (CAW-WBH I.301.8.660/2 pp. 72–73): replies to Moscow cipher No. 2042 explaining that German vessels off the Murman coast were sweeping naval mines under Entente treaty obligations and were unaware of Soviet coastal rules, followed by an urgent message of 1 August (No. 215-a) from trade official Zarkh to Foreign Trade Commissar Leonid Krasin warning that commodity-exchange procurement orders remain stalled for lack of foreign currency.

### Deciphered Text (`reading.md`)

> Ваш [шиф]р номер два ноль четыре два. Г[е]рманские судна на Мурманском побережьи были за[н]яты выла[в]ливанием мин [с]о[г]ласно об[я]зательству [наложе]н[но]му ими Антан[то]и. Несо[б]людение ими наших правил об[ьясн]яется те[м] зпт что они их не знают о чем вам телеграфировали и писали подробно. А[б]зац. Наркомвнешторг [К]расину. Касается то[в]арооб[ме]на. Все наши настоичивы[е] телеграммы и запросы ввиду указаннои необходимости быст[р]ого исполнения безре[з]ультатны валюты все еще нет к заказам не приступ[ле]но. Такое невозможное положение принуждает настоичиво [п]росить ваших срочных распоряжении. Первого августа. Номер два [о]дин пять тире а. Зарх.

### English Translation (`translation.md`)

> Your cipher No. 2042. The German vessels off the Murman coast were engaged in sweeping mines pursuant to the obligation imposed on them by the Entente. Their non-observance of our regulations is explained by the fact, comma, that they do not know them, about which we telegraphed and wrote to you in detail. Paragraph. To Narkomvneshtorg, Krasin. Concerns commodity exchange. All our urgent telegrams and inquiries, in view of the stated necessity of rapid execution, have been without result; foreign currency is still lacking and orders have not been started. Such an impossible situation compels us urgently to request your immediate instructions. First of August. Number 215-a. Zarkh.

## 2. Cryptographic Parameters and Quantitative Controls

- **Cipher system:** Soviet NKID `SWET` 2-digit substitution (`targets/swet1921/key.tsv`, SHA-256 `7d0a1868a08539f8...`, zero cells modified) superenciphered by `28`-column SWET Order `032` permutation `[1, 13, 26, 6, 16, 17, 14, 0, 7, 15, 18, 5, 8, 11, 19, 22, 4, 24, 2, 3, 12, 21, 23, 9, 25, 10, 20, 27]`.
- **5,000-trial statistical controls (`control.py`):**
  1. Table permutation control (5,000 trials): `z = 10.25`, `0 / 5000` exceedances.
  2. `28`-column transposition permutation control (5,000 trials): `z = 13.74`, `0 / 5000` exceedances.
  3. `728`-digit payload stream permutation control (5,000 trials): `z = 13.57`, `0 / 5000` exceedances.

## Transcription doubts

- Scan-verification pass (25 Dec 2026, 220 DPI crop of p. 72): `61805` has a handwritten `6` with an ink blot near the top of the loop (`61865`), resolving `вал[ю]ты` → `валюты` (65/83 exact words = 78.3%, 330/357 exact pairs = 92.4%) — read: blotted `6` confirmed on scan; checked: image, decode.
- Block 1 has `23` body groups (`1` dropped group before raw index `2`), raw index `30` (`3848`) lacks `1` leading digit (`?3848`), and raw index `108` (`618255`) carries a single inserted digit (`61255`); late indicator (`728`, `032`) matches `728` payload digits (`364` pairs, terminal zero fill `2` from `38000`) under 28-column Order `032` — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 18 bracketed word(s) affected by single-digit wireless reception slips, dropped groups, or mid-grid table transition in Polish intercept sheet - blocker: illegible; Polish radio-intercept copy in I_301_8_660_2.pdf pp. 72-73 with no parallel NARA M316 or Moscow outgoing copy staged

## Escalation

- [x] siblings: Cross-checked all dispatches in `targets/swet1921/`, `targets/swet1921_latin/`, and Batches 56–61 across `CAW-WBH I.301.8.660` parts 2–5.
- [x] clear-pages: Inspected adjacent pages in `I_301_8_660_2.pdf`; no contemporary Polish Cipher Bureau worksheet or translation accompanies PDF pp. `72-73`.
- [x] known-keys: Applied Craig Vander Galien's frozen `targets/swet1921/key.tsv` (`SHA-256: 7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`) without modifying or adding a single cell.
- [x] print: Checked *Dokumenty vneshnei politiki SSSR* vol. IV (1921); confidential NKID, Narkomvneshtorg, and Comintern wireless traffic in this intercept series was omitted from published diplomatic volumes.
- [x] key-rebuild: Exact `28`-column Order `032` permutation `[1, 13, 26, 6, 16, 17, 14, 0, 7, 15, 18, 5, 8, 11, 19, 22, 4, 24, 2, 3, 12, 21, 23, 9, 25, 10, 20, 27]` and framing indices are stored in `key.json` and mechanically verified by `replay.py`.
- [x] retry: If NARA RG 59 / M316 or British HW 12 holds a parallel wireless reception of this dispatch, collating the second witness will resolve the remaining bracketed single-digit wireless slips.
- [ ] physical: Consult AVP RF Moscow (NKID cipher files for 1921) and RGASPI (`f. 495` Comintern) for the outgoing signed originals.
