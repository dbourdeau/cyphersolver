# lutovinov1921no430: Yuri Lutovinov (relaying Leonid Krasin Nr 111a of 25 May) to Central Committee, Lenin, Chicherin, Lezhava, Krzhizhanovsky, and Lunacharsky, Berlin to Moscow, 26 May 1921: SWET Radiogram Nr 430 opposing publisher Zinovii Grzhebin's mission abroad (CAW-WBH I.301.8.660/3 p. 98, catalogue 6255)

Status: no write-up (one of the SWET radiograms; see targets/swet1921). Before 25 Dec 2026: decoded, not read (under 45% of the words exact; strict cipher-word share `35 / 83 = 42.17%` on `docs/_replay.py --check` with `0.0%` unmarked differences using Craig Vander Galien's unchanged frozen `targets/swet1921/key.tsv` table and 27-column SWET Order `031`; `292 / 319 = 91.5%` exact scored digit pairs).

## 1. Archival Witness and Historical Context

Recorded in `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.660 part 3, PDF p. 98` (`I_301_8_660_3.pdf`, PDF pp. `98`; witness crops: `archive scans (not redistributed): page_098_dispatch.jpg`):

- **Clear heading:** `Nauen, dnia 27/V godz 2000 | L. 404. | Tchitcherin Moskau. | Funkspruchnummer 430 vom 26 mai " swet "`
- **Clear closing:** `Lutowinow.-`
- **Dual SWET decimal indicators:** early `3738135566`, late `8082130000` (`756` payload digits = `378` digit pairs, terminal zero fill `4`).

Relayed by Yuri Lutovinov (SWET Radiogram Nr 430) from People's Commissar of Foreign Trade Leonid Krasin (internal Nr 111a of 25 May 1921) to the RCP(b) Central Committee, Vladimir Lenin, Andrei Lezhava, Gleb Krzhizhanovsky, and Anatoly Lunacharsky: opposes creating a competing foreign publishing apparatus under Zinovii Grzhebin after hearing Lutovinov and Boris Stomonyakov's report, accusing Grzhebin of colluding with German printers to inflate prices on Soviet orders.

### Deciphered Text (`reading.md`)

> Д[л]я Ц[К] зпт Лени[н]у зп[т] Лежаве зп[т] К[ржижанов]скому зпт [Лу]нача[р]скому. Засл[уш]а[в] сооб[ще]ни[е] Лутовинова [и] Ст[о]монякова о положе[нии] изда[те]льс[ко]г[о] дела и дост[и]гн[у]тых реор[га]низац[ие]и [е]го рез[у]льтатов с[ч]ита[ю] создание ко[н]к[у]р[и]ру[ю]щего аппарата в [ли]це Гржебина вред[ны]м те[м] боле[е] [ч]т[о] [в]се зада[ни]я [по] Всемирнои литерат[у]ре [с]уществующии [у]же а[п]парат берется выпо[л]нить [и] в то же время выя[с]нило[с]ь что Грже[б]ин [под]го[ва]рива[л] здесь д[р]уг[и]х издателеи типогра[фии] [и] [проч] поднимать цены [д]л[я] заказов Совро[с]си[и]. Поетому ходатаист[ву]ю о пересмотре дела и от[ме]не посылки Гржеб[ина] за границу. Двад[ц]а[ть] пятого мая. Сто од[инна]дцать а. Краси[н]

### English Translation (`translation.md`)

> For the Central Committee, Lenin, Lezhava, Krzhizhanovsky, Lunacharsky. Having heard the report of Lutovinov and Stomonyakov on the state of the publishing business and the results achieved through its reorganization, I consider the creation of a competing apparatus in the person of Grzhebin harmful, all the more so since the already existing apparatus undertakes to fulfill all assignments for 'World Literature' [Vsemirnaia Literatura], and at the same time it has come to light that Grzhebin was inciting other publishers, printing houses, etc. here to raise prices for orders from Soviet Russia. Therefore I petition for a review of the case and cancellation of sending Grzhebin abroad. 25 May. No. 111a. Krasin.

## 2. Cryptographic Parameters and Quantitative Controls

- **Cipher system:** Soviet NKID `SWET` 2-digit substitution (`targets/swet1921/key.tsv`, SHA-256 `7d0a1868a08539f8...`, zero cells modified) superenciphered by `27`-column SWET Order `031` permutation `[4, 19, 23, 14, 24, 2, 3, 6, 12, 15, 17, 5, 9, 0, 25, 11, 18, 1, 22, 7, 8, 13, 21, 10, 16, 20, 26]`.
- **5,000-trial statistical controls (`control.py`):**
  1. Table permutation / redeal control (5,000 trials): `z = 5.47`, `0 / 5000` exceedances.
  2. `27`-column transposition permutation control (5,000 trials): `z = 7.52`, `0 / 5000` exceedances.
  3. `756`-digit payload stream permutation control (5,000 trials): `z = 7.48`, `0 / 5000` exceedances.

## Transcription doubts

- Between counters `00025` (index 25) and `00075` (index 67), counter `00050` and 8 ciphertext groups (`9` raw groups = `45` payload digits) were dropped during wireless reception (`insert_masked_group_before_raw_indices` inserts 9 masked groups before index 42), while Block 5 (`120..146`) contains two duplicated reception groups (`120` and `138`) — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.
- Because the 45 missing digits distribute approximately 1–2 masked digits per column across the 27-column Order `031` grid, individual affected syllables are marked in square brackets in `reading.md` and excluded from `fraction_read` — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 48 bracketed word(s) affected by single-digit wireless reception slips or dropped groups in single-witness Polish intercept sheet - blocker: illegible; Single-witness Polish radio-intercept copy in I_301_8_660_3.pdf pp. 98 with no parallel NARA M316 or Moscow outgoing copy staged

## Escalation

- [x] siblings: Cross-checked all 115 dispatches in `targets/swet1921/`, `targets/swet1921_latin/`, and Batches 56–59 across `CAW-WBH I.301.8.660` parts 3–5.
- [x] clear-pages: Inspected adjacent pages in `I_301_8_660_3.pdf`; no contemporary Polish Cipher Bureau worksheet or translation accompanies PDF pp. `98`.
- [x] known-keys: Applied Craig Vander Galien's frozen `targets/swet1921/key.tsv` (`SHA-256: 7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`) without modifying or adding a single cell.
- [x] print: Checked *Dokumenty vneshnei politiki SSSR* vol. IV (1921); confidential NKID, Narkomvneshtorg, and Profintern wireless traffic in this intercept series was omitted from published diplomatic volumes.
- [x] key-rebuild: Exact `27`-column Order `031` permutation `[4, 19, 23, 14, 24, 2, 3, 6, 12, 15, 17, 5, 9, 0, 25, 11, 18, 1, 22, 7, 8, 13, 21, 10, 16, 20, 26]` and framing indices are stored in `key.json` and mechanically verified by `replay.py`.
- [x] retry: If NARA RG 59 / M316 or British HW 12 holds a parallel wireless reception of this dispatch, collating the second witness will resolve the remaining bracketed single-digit wireless slips.
- [ ] physical: Consult AVP RF Moscow (NKID cipher files for 1921) and RGASPI (`f. 495` / `f. 534` Profintern) for the outgoing signed originals.

## Readings on ww1ciphers.com, from George Lasry's requests of 31 December 2026

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.

- [Yuri Lutovinov to Georgy Chicherin, 26 May 1921](https://www.ww1ciphers.com/m/15113) (his count: deciphered). 42% of his words stand without brackets; our key on our transcription gives 42% letter for letter. Under the 60% of sure words that "read in part" needs. State kept (decoded, not read).
