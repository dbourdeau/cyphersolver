# krestinsky1921no499: Nikolai Krestinsky (via Yuri Lutovinov) to Georgy Chicherin, Berlin to Moscow, 9 June 1921: SWET Radiogram Nr 499 declining a diplomatic appointment in favor of regional work in the Urals (CAW-WBH I.301.8.660/2 p. 83, catalogue 9193)

Status: no write-up (one of the SWET radiograms; see targets/swet1921). Before 25 Dec 2026: read in part (strict cipher-word share `62 / 74 = 83.78%` on `docs/_replay.py --check` with `0.0%` unmarked differences using Craig Vander Galien's unchanged frozen `targets/swet1921/key.tsv` table and independently recovered (matching Oranchak's 21 Dec 2026 Order 071) `20`-column SWET Order `071` permutation `[18, 1, 13, 2, 14, 15, 16, 8, 11, 5, 9, 19, 6, 7, 10, 12, 3, 17, 4, 0]` (broken from ciphertext alone); `298 / 311 = 95.8%` exact scored digit pairs).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## 1. Archival Witness and Historical Context

Recorded in `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.660 part 2, PDF p. 83` (`I_301_8_660_2.pdf`, PDF pp. `83`; witness crops: `archive scans (not redistributed): page_083_dispatch.jpg`):

- **Clear heading / docket:** `lutwinow nr 111 berlin w 146 10 .- | tschitscherin moaskau funkspruchnnumer 499 von9juni 1921 | swet | (手寫批註: 藍筆 Lwów 壓過首行、紅線槓除、x499、/20) | 結尾: Lutowinoff ar .-`
- **Dual SWET decimal indicators:** early `1917114188`, late `2421837281` (`628` payload digits = `314` digit pairs, terminal zero fill `2`).

Berlin-to-Moscow SWET Radiogram Nr 499 of 9 June 1921 transmitted by Yuri Lutovinov on behalf of Nikolai Krestinsky (then recuperating in Germany before his October 1921 appointment as Soviet envoy in Berlin) to Georgy Chicherin (CAW-WBH I.301.8.660/2 p. 83): expresses surprise at Chicherin's offer of the Berlin diplomatic post when Aaron Scheinmann, Grigory Sokolnikov, and Jan Berzin are available, declines the post so long as the Central Committee resolution assigning him to regional economic work in the Urals holds, and notes that only as an alternative to returning to Narkomfin in Moscow would he prefer Berlin. Recovers previously unbanked 20-column SWET Order `071` from ciphertext alone.

### Deciphered Text (`reading.md`)

> О[т] [К]рестинского. Удивляюсь вашему предложению при наличии бо[ле]е подходящ[и]х кандидатур Шеин[м]ана Сокольникова и Берзина. [М]ен[я] [же] все более тянет на местную хозяиственную и административную работу част[но]сти на Урал если постановление Ц.К. о разрешении мне после [от]пуска ехать на [У]рал оста[ет]ся однако в силе я ваше предложение категоричес[ки] от[к]л[о]няю. Если же мне придется работать в Москве в Наркомфине то я предпочитаю Берлин. Убед[и]тельн[о] прошу не выступать инициатором пересмотра вопро[са] о моеи поездке на Урал. Крестинскии

### English Translation (`translation.md`)

> From Krestinsky. I am surprised at your proposal given the availability of more suitable candidates: Scheinmann, Sokolnikov, and Berzin. For my part, I am increasingly drawn to local economic and administrative work, in particular in the Urals; if, however, the Central Committee resolution permitting me to go to the Urals after my leave remains in force, I categorically decline your proposal. If, on the other hand, I must work in Moscow at Narkomfin, then I prefer Berlin. I earnestly ask you not to act as the initiator of a review of the question of my trip to the Urals. Krestinsky.

## 2. Cryptographic Parameters and Quantitative Controls

- **Cipher system:** Soviet NKID `SWET` 2-digit substitution (`targets/swet1921/key.tsv`, SHA-256 `7d0a1868a08539f8...`, zero cells modified) superenciphered by independently recovered (matching Oranchak's 21 Dec 2026 Order 071) `20`-column SWET Order `071` permutation `[18, 1, 13, 2, 14, 15, 16, 8, 11, 5, 9, 19, 6, 7, 10, 12, 3, 17, 4, 0]` (broken from ciphertext alone).
- **5,000-trial statistical controls (`control.py`):**
  1. Table permutation control (5,000 trials): `z = 6.50`, `0 / 5000` exceedances.
  2. `20`-column transposition permutation control (5,000 trials): `z = 10.28`, `0 / 5000` exceedances.
  3. `628`-digit payload stream permutation control (5,000 trials): `z = 10.19`, `0 / 5000` exceedances.

## Transcription doubts

- Scan-verification pass (25 Dec 2026, 220 DPI crop of p. 83): `05992` has `1` overtyped on `2` (`05991`), resolving `кандидат[у]р` → `кандидатур` (62/74 exact words = 83.8%, 298/311 exact pairs = 95.8%) — read: overtyped `1`/`2` confirmed on scan; checked: image, decode.
- Both early (`071`, `628`) and late (`628`, `071`) decimal indicators match `628` payload digits (`314` pairs, terminal zero fill `2` from `14200`, raw index `15` `0326` padded as `?0326`) and independently recovered (matching Oranchak's 21 Dec 2026 Order 071) 20-column Order `071` permutation `[18, 1, 13, 2, 14, 15, 16, 8, 11, 5, 9, 19, 6, 7, 10, 12, 3, 17, 4, 0]` — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 12 bracketed word(s) affected by single-digit wireless reception slips, dropped groups, or mid-grid table transition in Polish intercept sheet - blocker: illegible; Polish radio-intercept copy in I_301_8_660_2.pdf pp. 83 with no parallel NARA M316 or Moscow outgoing copy staged

## Escalation

- [x] siblings: Cross-checked all dispatches in `targets/swet1921/`, `targets/swet1921_latin/`, and Batches 56–61 across `CAW-WBH I.301.8.660` parts 2–5.
- [x] clear-pages: Inspected adjacent pages in `I_301_8_660_2.pdf`; no contemporary Polish Cipher Bureau worksheet or translation accompanies PDF pp. `83`.
- [x] known-keys: Applied Craig Vander Galien's frozen `targets/swet1921/key.tsv` (`SHA-256: 7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`) without modifying or adding a single cell.
- [x] print: Checked *Dokumenty vneshnei politiki SSSR* vol. IV (1921); confidential NKID, Narkomvneshtorg, and Comintern wireless traffic in this intercept series was omitted from published diplomatic volumes.
- [x] key-rebuild: Exact `20`-column Order `071` permutation `[18, 1, 13, 2, 14, 15, 16, 8, 11, 5, 9, 19, 6, 7, 10, 12, 3, 17, 4, 0]` and framing indices are stored in `key.json` and mechanically verified by `replay.py`.
- [x] retry: If NARA RG 59 / M316 or British HW 12 holds a parallel wireless reception of this dispatch, collating the second witness will resolve the remaining bracketed single-digit wireless slips.
- [ ] physical: Consult AVP RF Moscow (NKID cipher files for 1921) and RGASPI (`f. 495` Comintern) for the outgoing signed originals.
