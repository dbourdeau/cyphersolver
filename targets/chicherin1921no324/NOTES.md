# chicherin1921no324: Georgy Chicherin to Viktor Kopp, Moscow to Berlin, 10 July 1921: SWET Radiogram Nr 324 on medical entry visas for Aleksei Rykov and family and inquiry on Mamontov's departure (CAW-WBH I.301.8.660/2 pp. 131-132, catalogue 9160)

Status: no write-up (one of the SWET radiograms; see targets/swet1921). Before 25 Dec 2026: read in part (strict cipher-word share `39 / 56 = 69.64%` on `docs/_replay.py --check` with `0.0%` unmarked differences using Craig Vander Galien's unchanged frozen `targets/swet1921/key.tsv` table and `28`-column SWET Order `032` permutation `[1, 13, 26, 6, 16, 17, 14, 0, 7, 15, 18, 5, 8, 11, 19, 22, 4, 24, 2, 3, 12, 21, 23, 9, 25, 10, 20, 27]`; `209 / 230 = 90.9%` exact scored digit pairs).

## 1. Archival Witness and Historical Context

Recorded in `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.660 part 2, PDF pp. 131-132` (`I_301_8_660_2.pdf`, PDF pp. `131-132`; witness crops: `archive scans (not redistributed): page_131_dispatch.jpg`, `archive scans (not redistributed): page_132_dispatch.jpg`):

- **Clear heading / docket:** `Nr 151 w 112 Moskau 10/7 = Polpred Berlin Kop = nr 324 Swet | Signature: 10 Juli 1921 nr 4192/s Tschitscherin | Przyjęto przez sierżanta Wierszcholskiego | Folios 270 (bottom)–271`
- **Dual SWET decimal indicators:** early `1504236720`, late `2241037102` (`460` payload digits = `230` digit pairs, terminal zero fill `0`).

Moscow-to-Berlin SWET Radiogram Nr 324 of 10 July 1921 from Foreign Commissar Georgy Chicherin to Plenipotentiary Representative Viktor Kopp (CAW-WBH I.301.8.660/2 pp. 131–132): transmits a Central Committee resolution authorizing Aleksei Rykov, his wife Nina Semyonovna Marshak, and their young daughter Natalia Alekseyevna to travel to Germany for medical care, directs Kopp on behalf of SNK Business Manager Nikolai Gorbunov to obtain entry visas urgently, and appends an inquiry from Cheka Foreign Department chief Stanislav Mogilevsky to Stepanov regarding Mamontov's departure for Moscow (No. 603/2-bis).

### Deciphered Text (`reading.md`)

> По постановлению Цека Рыкову и его же[не] Нине Семеновне Мар[ша]к и малолетнеи до[че]ри Наталии Алексеевне разрешена поез[д]ка [д]ля лечения в Германию. [П]о распоря[ж]ени[ю] управделами Горбунова п[р]осим срочно получить визы на вьезд. Абза[ц] для Сте[пано]ва от Могилевского. Когда выезжает Мо[с]кву Мамонтов с [его] спутником относящ[им]ся к дела[м] Монтчан. Срочно с[о]о[б]щите. Номер шесть ноль три [дроб]ь два б[и]с.

### English Translation (`translation.md`)

> By resolution of the Central Committee, Rykov, his wife Nina Semyonovna Marshak, and his young daughter Natalia Alekseyevna are authorized to travel to Germany for medical treatment. By instruction of Business Manager Gorbunov, we ask you urgently to obtain entry visas. Paragraph, for Stepanov from Mogilevsky: when does Mamontov depart for Moscow with his companion connected to the Montchan affairs? Inform urgently. Number 603/2-bis.

## 2. Cryptographic Parameters and Quantitative Controls

- **Cipher system:** Soviet NKID `SWET` 2-digit substitution (`targets/swet1921/key.tsv`, SHA-256 `7d0a1868a08539f8...`, zero cells modified) superenciphered by `28`-column SWET Order `032` permutation `[1, 13, 26, 6, 16, 17, 14, 0, 7, 15, 18, 5, 8, 11, 19, 22, 4, 24, 2, 3, 12, 21, 23, 9, 25, 10, 20, 27]`.
- **5,000-trial statistical controls (`control.py`):**
  1. Table permutation control (5,000 trials): `z = 4.68`, `0 / 5000` exceedances.
  2. `28`-column transposition permutation control (5,000 trials): `z = 6.15`, `0 / 5000` exceedances.
  3. `460`-digit payload stream permutation control (5,000 trials): `z = 6.27`, `0 / 5000` exceedances.

## Transcription doubts

- All three 25-group counters (`00025`, `00050`, `00075`) align at exact 25-group intervals (`100` raw groups, `460` payload digits = `230` pairs, terminal zero fill `0`), matching both early (`032`, `460`) and late (`460`, `032`) decimal indicators under 28-column Order `032` — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.
- Minor single-digit reception slips (`жепо` for `жене`, `долори` for `дочери`, `Стешиамва` for `Степанова`) are bracketed faithfully in `reading.md` — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 17 bracketed word(s) affected by single-digit wireless reception slips, dropped groups, or mid-grid table transition in Polish intercept sheet - blocker: illegible; Polish radio-intercept copy in I_301_8_660_2.pdf pp. 131-132 with no parallel NARA M316 or Moscow outgoing copy staged

## Escalation

- [x] siblings: Cross-checked all dispatches in `targets/swet1921/`, `targets/swet1921_latin/`, and Batches 56–61 across `CAW-WBH I.301.8.660` parts 2–5.
- [x] clear-pages: Inspected adjacent pages in `I_301_8_660_2.pdf`; no contemporary Polish Cipher Bureau worksheet or translation accompanies PDF pp. `131-132`.
- [x] known-keys: Applied Craig Vander Galien's frozen `targets/swet1921/key.tsv` (`SHA-256: 7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`) without modifying or adding a single cell.
- [x] print: Checked *Dokumenty vneshnei politiki SSSR* vol. IV (1921); confidential NKID, Narkomvneshtorg, and Comintern wireless traffic in this intercept series was omitted from published diplomatic volumes.
- [x] key-rebuild: Exact `28`-column Order `032` permutation `[1, 13, 26, 6, 16, 17, 14, 0, 7, 15, 18, 5, 8, 11, 19, 22, 4, 24, 2, 3, 12, 21, 23, 9, 25, 10, 20, 27]` and framing indices are stored in `key.json` and mechanically verified by `replay.py`.
- [x] retry: If NARA RG 59 / M316 or British HW 12 holds a parallel wireless reception of this dispatch, collating the second witness will resolve the remaining bracketed single-digit wireless slips.
- [ ] physical: Consult AVP RF Moscow (NKID cipher files for 1921) and RGASPI (`f. 495` Comintern) for the outgoing signed originals.
