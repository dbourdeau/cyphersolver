# brodowski1921no585: Stefan Brodowski (relaying Mikhalsky concluding part) to Georgy Chicherin, Berlin to Moscow, 29 June 1921: SWET Radiogram Nr 585 on Polish Foreign Minister Konstanty Skirmunt's foreign-policy exposé and Sforza's Upper Silesian plan (CAW-WBH I.301.8.660/3 p. 42, catalogue 9014)

Status: no write-up (one of the SWET radiograms; see targets/swet1921). Before 25 Dec 2026: read in part (strict cipher-word share `88 / 100 = 88.00%` on `docs/_replay.py --check` with `0.0%` unmarked differences using Craig Vander Galien's unchanged frozen `targets/swet1921/key.tsv` table and 26-column SWET Order `049`; `439 / 456 = 96.3%` exact scored digit pairs).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## 1. Archival Witness and Historical Context

Recorded in `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.660 part 3, PDF p. 42` (`I_301_8_660_3.pdf`, PDF pp. `42`; witness crops: `archive scans (not redistributed): page_042_dispatch.jpg`):

- **Clear heading:** `Nauen Do Moskwy, dnia 1/VII godz 20.15 l.28. | Nr 341 Berlin w 306 30/VI Tschitscherin Moskau-. | Funkspruch nummer 585 vom 19 juni 1921 it swet`
- **Clear closing:** `Brodowski.-`
- **Dual SWET decimal indicators:** early `1922916232`, late `7862930000` (`912` payload digits = `456` digit pairs, terminal zero fill `3`).

Relayed by Stefan Brodowski (Radiogram Nr 585 of 29 June 1921, concluding Mikhalsky's Polish report): reports French suspicion of newly appointed Polish Foreign Minister Konstanty Skirmunt as an Anglophile, Skirmunt's press statement advocating rapprochement with Russia, normal relations with Germany, and Count Carlo Sforza's Silesian partition compromise, and recommends Soviet diplomatic support while warning against Polish-Baltic rapprochement.

### Deciphered Text (`reading.md`)

> Прод номера [п]ять восемь пять. Фра[н]цпра усматривает в Скирмунте определенного [анг]лофила. В программном експозе для прессы Скирмунт с редкою решительностью высказался за необходимость сближения с [Р]о[сси]еи и восстан[о]влении [н]ормальных отношении с Германиеи рискнул также одобрить силезские проекты Сфорцы. Согласно обычному конфид источнику Скирмунт за вы[с]вобождение русскои политики Польши от фра[н]цузских влиянии за ско[ре]ишее [во]зоб[нов]ление торговых сношении и заключение торгового договора. Считаю желательным с нашеи стороны оказание определеннои поддержки теперешнему курсу в Польше. Польпра не должно иметь впечатления что мы деиствуем против него везде. Весьма неудобным могло бы только стать сближение Польпра с северными балтиискими странами о чем вс[ко]ре [от]дельно. Михальски[и]

### English Translation (`translation.md`)

> Continuation of No. 58[4/5]. The French Government sees in Skirmunt a definite Anglophile. In his programmatic press exposé, Skirmunt spoke out with rare decisiveness for the necessity of rapprochement with Russia and restoration of normal relations with Germany, and also ventured to approve Sforza's Silesian plans. According to our usual confidential source, Skirmunt favors freeing Poland's Russian policy from French influences, the speediest resumption of trade relations, and the conclusion of a trade agreement. I consider it desirable on our part to extend definite support to the present course in Poland. The Polish Government should not have the impression that we are acting against it everywhere. Only a rapprochement of the Polish Government with the northern Baltic states could become highly inconvenient, about which shortly under separate cover. Mikhalsky.

## 2. Cryptographic Parameters and Quantitative Controls

- **Cipher system:** Soviet NKID `SWET` 2-digit substitution (`targets/swet1921/key.tsv`, SHA-256 `7d0a1868a08539f8...`, zero cells modified) superenciphered by `26`-column SWET Order `049` permutation `[3, 17, 1, 6, 23, 20, 19, 15, 18, 2, 12, 9, 21, 22, 4, 11, 5, 16, 7, 24, 25, 10, 13, 8, 14, 0]`.
- **5,000-trial statistical controls (`control.py`):**
  1. Table permutation / redeal control (5,000 trials): `z = 8.66`, `0 / 5000` exceedances.
  2. `26`-column transposition permutation control (5,000 trials): `z = 14.07`, `0 / 5000` exceedances.
  3. `912`-digit payload stream permutation control (5,000 trials): `z = 14.16`, `0 / 5000` exceedances.

## Transcription doubts

- All seven 25-group blocks (`25, 51, 77, 103, 129, 155, 181`) are completely intact with zero dropped or duplicated wireless groups (`912` payload digits = `456` pairs under 26-column Order `049`, `fill=3`) — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.
- Although the Polish clerk wrote `vom 19 juni 1921` in the German header line alongside `30/VI` and `1/VII`, Konstanty Skirmunt assumed office as Polish Foreign Minister on 11 June and delivered his press exposé in late June 1921; together with adjacent dispatches `580–587` (`29 June 1921`), `19` is a clerical slip for `29` — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 12 bracketed word(s) affected by single-digit wireless reception slips or dropped groups in single-witness Polish intercept sheet - blocker: illegible; Single-witness Polish radio-intercept copy in I_301_8_660_3.pdf pp. 42 with no parallel NARA M316 or Moscow outgoing copy staged

## Escalation

- [x] siblings: Cross-checked all 115 dispatches in `targets/swet1921/`, `targets/swet1921_latin/`, and Batches 56–59 across `CAW-WBH I.301.8.660` parts 3–5.
- [x] clear-pages: Inspected adjacent pages in `I_301_8_660_3.pdf`; no contemporary Polish Cipher Bureau worksheet or translation accompanies PDF pp. `42`.
- [x] known-keys: Applied Craig Vander Galien's frozen `targets/swet1921/key.tsv` (`SHA-256: 7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`) without modifying or adding a single cell.
- [x] print: Checked *Dokumenty vneshnei politiki SSSR* vol. IV (1921); confidential NKID, Narkomvneshtorg, and Profintern wireless traffic in this intercept series was omitted from published diplomatic volumes.
- [x] key-rebuild: Exact `26`-column Order `049` permutation `[3, 17, 1, 6, 23, 20, 19, 15, 18, 2, 12, 9, 21, 22, 4, 11, 5, 16, 7, 24, 25, 10, 13, 8, 14, 0]` and framing indices are stored in `key.json` and mechanically verified by `replay.py`.
- [x] retry: If NARA RG 59 / M316 or British HW 12 holds a parallel wireless reception of this dispatch, collating the second witness will resolve the remaining bracketed single-digit wireless slips.
- [ ] physical: Consult AVP RF Moscow (NKID cipher files for 1921) and RGASPI (`f. 495` / `f. 534` Profintern) for the outgoing signed originals.
