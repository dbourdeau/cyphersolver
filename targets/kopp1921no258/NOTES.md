# kopp1921no258: Viktor Kopp to Grigory Zinoviev, Mikhail Kobetsky, and Karl Radek, Berlin to Moscow, 19 April 1921: SWET Radiogram Nr 258 relaying American Bureau New York reports on unification of the Communist Party of America and United Communist Party (CAW-WBH I.301.8.660/3 pp. 135-137, catalogue 9067)

Status: no write-up (one of the SWET radiograms; see targets/swet1921). Before 25 Dec 2026: read in part (strict cipher-word share `87 / 99 = 87.88%` on `docs/_replay.py --check` with `0.0%` unmarked differences using Craig Vander Galien's unchanged frozen `targets/swet1921/key.tsv` table and 30-column SWET Order `007`; `395 / 407 = 97.1%` exact scored digit pairs).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## 1. Archival Witness and Historical Context

Recorded in `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.660 part 3, PDF pp. 135-137` (`I_301_8_660_3.pdf`, PDF pp. `135-137`; witness crops: `archive scans (not redistributed): page_135_dispatch.jpg`, `archive scans (not redistributed): page_136_dispatch.jpg`, `archive scans (not redistributed): page_137_dispatch.jpg`):

- **Clear heading / docket:** `p135 [I. 414, blue 3151/3157]: Radjotelegram. z poz do msp, odebrano dnia 22. 4. 1921 09 godz. 25 min. przez Heidrich, przep. Zymarski. Text header: 'nr 289 berlin w 185 - tschitscherin moskau - funkspruch nr 258 vom 19 april 1921 - swet'. p136 [II. 415, blue 3151/3157]: ciąg dalszy. p137 [III. 416, blue 3151/3157]: ciąg dalszy. Trailer on p137 L2: '- kopp - ar -'.`
- **Dual SWET decimal indicators:** early `3783716064`, late `3943427857` (`814` payload digits = `407` digit pairs, terminal zero fill `1`).

Relayed via Viktor Kopp in Berlin (SWET Radiogram Nr 258 of 19 April 1921) to Comintern leaders Grigory Zinoviev, Mikhail Kobetsky, and Karl Radek: transmits an urgent transatlantic cable from the Comintern's American Agency/Bureau in New York ahead of the May 1921 Woodstock unity convention, reporting that the United Communist Party (UCP) accepted the full unification plan while the Communist Party of America (CPA) accepted only convention parity and protested to Moscow that the Bureau exceeded its mandate, requesting immediate telegraphic ECCI endorsement.

### Deciphered Text (`reading.md`)

> З[и]новьеву. Кобецкому. Радеку. [Я] послал вам два доклада и о[д]ну телеграмму относительно обединения п[а]ртии в Соед. Штат. Другая телеграмма от [А]мериканского бюро в Нью Иорке извещает меня что Коммунистическая пар[ти]я приняла часть плана обединения касающуюся равного представительства пар[т]ии на обе[д]иненном конгрессе. Краине необходимо чтобы наш план был принят целиком. Обединенная ком. партия прин[я]ла етот план Ком. же партия обратилась к вам с протестом что бюро вышло из границ прав данных ему вами. Я получил по кабелю инструкции запросить вашего одобрения нашему п[ла]ну по телеграфу так чтобы ваш ответ можно было протелег[ра]фировать в Нью Иорк [е]то ускорит обединение про[д] след.

### English Translation (`translation.md`)

> To Zinoviev, Kobetsky, Radek. I have sent you two reports and one telegram regarding the unification of the parties in the United States. Another telegram from the American Bureau in New York informs me that the Communist Party [of America] has accepted the part of the unification plan concerning equal representation of the parties at the unity convention. It is extremely necessary that our plan be accepted in its entirety. The United Communist Party has accepted this plan, whereas the Communist Party has appealed to you with a protest claiming that the Bureau exceeded the limits of the powers granted to it by you. I received instructions by cable to request your approval of our plan by telegraph so that your reply can be telegraphed to New York; this will expedite unification. Continuation follows.

## 2. Cryptographic Parameters and Quantitative Controls

- **Cipher system:** Soviet NKID `SWET` 2-digit substitution (`targets/swet1921/key.tsv`, SHA-256 `7d0a1868a08539f8...`, zero cells modified) superenciphered by `30`-column SWET Order `007` permutation `[1, 6, 12, 9, 11, 23, 25, 7, 0, 2, 15, 22, 24, 26, 27, 4, 14, 17, 20, 8, 16, 21, 5, 10, 19, 3, 13, 29, 28, 18]`.
- **5,000-trial statistical controls (`control.py`):**
  1. Table permutation / redeal control (5,000 trials): `z = 7.16`, `0 / 5000` exceedances.
  2. `30`-column transposition permutation control (5,000 trials): `z = 11.98`, `0 / 5000` exceedances.
  3. `814`-digit payload stream permutation control (5,000 trials): `z = 11.59`, `0 / 5000` exceedances.

## Transcription doubts

- Block 2 (`00050..00075`) contains exact consecutive duplicate `94119 94119` (`67–68`), and Block 5 (`00125..00150`) contains wavy-underlined `57087` (`144`) corrected immediately to `57067` (`145`) — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.
- Dropping duplicates `67` and `144` restores exact 25-group blocks throughout and matches both early (`007`, `814`) and late (`814`, `007`) decimal indicators (`814` payload digits = `407` pairs, 30-column Order `007`, terminal zero fill `1`) — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 12 bracketed word(s) affected by single-digit wireless reception slips or dropped groups in single-witness Polish intercept sheet - blocker: illegible; Single-witness Polish radio-intercept copy in I_301_8_660_3.pdf pp. 135-137 with no parallel NARA M316 or Moscow outgoing copy staged

## Escalation

- [x] siblings: Cross-checked all 115 dispatches in `targets/swet1921/`, `targets/swet1921_latin/`, and Batches 56–59 across `CAW-WBH I.301.8.660` parts 3–5.
- [x] clear-pages: Inspected adjacent pages in `I_301_8_660_3.pdf`; no contemporary Polish Cipher Bureau worksheet or translation accompanies PDF pp. `135-137`.
- [x] known-keys: Applied Craig Vander Galien's frozen `targets/swet1921/key.tsv` (`SHA-256: 7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`) without modifying or adding a single cell.
- [x] print: Checked *Dokumenty vneshnei politiki SSSR* vol. IV (1921); confidential NKID, Narkomvneshtorg, and Comintern wireless traffic in this intercept series was omitted from published diplomatic volumes.
- [x] key-rebuild: Exact `30`-column Order `007` permutation `[1, 6, 12, 9, 11, 23, 25, 7, 0, 2, 15, 22, 24, 26, 27, 4, 14, 17, 20, 8, 16, 21, 5, 10, 19, 3, 13, 29, 28, 18]` and framing indices are stored in `key.json` and mechanically verified by `replay.py`.
- [x] retry: If NARA RG 59 / M316 or British HW 12 holds a parallel wireless reception of this dispatch, collating the second witness will resolve the remaining bracketed single-digit wireless slips.
- [ ] physical: Consult AVP RF Moscow (NKID cipher files for 1921) and RGASPI (`f. 495` Comintern) for the outgoing signed originals.
