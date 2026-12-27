# lutovinov1921no566: Yuri Lutovinov to Georgy Chicherin, Berlin to Moscow, 24 June 1921: SWET Radiogram Nr 566 (continuing Nr 565) on Polish National Democratic coalition pressure on Wincenty Witos and strife in the Popular National Union (CAW-WBH I.301.8.660/3 pp. 90-92, catalogue 9061)

Status: no write-up (one of the SWET radiograms; see targets/swet1921). Before 25 Dec 2026: read in part (strict cipher-word share `79 / 110 = 71.82%` on `docs/_replay.py --check` with `0.0%` unmarked differences using Craig Vander Galien's unchanged frozen `targets/swet1921/key.tsv` table and 26-column SWET Order `006p`; `457 / 490 = 93.3%` exact scored digit pairs).

## 1. Archival Witness and Historical Context

Recorded in `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.660 part 3, PDF pp. 90-92` (`I_301_8_660_3.pdf`, PDF pp. `90-92`; witness crops: `archive scans (not redistributed): page_090_dispatch.jpg`, `archive scans (not redistributed): page_091_dispatch.jpg`, `archive scans (not redistributed): page_092_dispatch.jpg`):

- **Clear heading / docket:** `Berlin nr 280 w 222 25/6 3,50 Tschitscherin Moskau - funkspruch no. 566 24. Juni 1921 swet -`
- **Dual SWET decimal indicators:** early `8078620508`, late `2076892486` (`988` payload digits = `494` digit pairs, terminal zero fill `2`).

Berlin-to-Moscow SWET radiogram Nr 566 of 24 June 1921 from Yuri Lutovinov to Georgy Chicherin (continuing Nr 565): analyzes the Polish cabinet crisis, reporting how the National Democrats (Endecja) and the French legation in Warsaw pressed for early elections and issued an ultimatum to Prime Minister Wincenty Witos to broaden the cabinet, how Witos survived as Finance Minister Jan Kanty Steczkowski withdrew his resignation, and how internal conflict intensified within the Popular National Union against former Premier Leopold Skulski's left faction.

### Deciphered Text (`reading.md`)

> Прод нр. пять шесть пять. На[ц]иона[л] демок[ратам] правому крылу нацио[на]льно на[р]о[д]ного [об]единени[я] [п]риходится начать от[к]р[ы]тую борь[бу] чтобы обезпечить за со[бо]ю участье во власти во время выбо[ро]в но в ос[об]енности спас[ти] франко польскии союз как реальную основу польскои [по]литики. Безотрадное финан[сово]е положение в послед[не]е время несколько уси[ли]ло в[ли]яние [п]равых партии которые те[п]ерь [в]месте с франц посольс[т]вом домогаются ускорения выбо[р]ов. Воспользо[вав]шис[ь] [у]ходом ряда минист[ро]в национал демократы увлекли за собою ряд мелких [п]равых п[а]ртии и наци[о]нально народное [об]еди[не]ние поставившее Витосу ультимативное требование расширения базы коалиции. На етот раз [Ви]тосу с трудом удалось спасти положение. В результате Стечковскии взял отставку обратно а в национ на[ро]дном обединении обострилась бор[ь]ба между левои фракциеи Скульского прод сл

### English Translation (`translation.md`)

> Continuation of No. 565. The National Democrats — the right wing of the Popular National Union [Zwiazek Ludowo-Narodowy] — are forced to begin an open struggle in order to secure for themselves participation in power during the elections, and especially to save the Franco-Polish alliance as the real foundation of Polish policy. The bleak financial situation has recently somewhat strengthened the influence of the right-wing parties, which now, together with the French legation, are pressing for early elections. Taking advantage of the departure of several ministers, the National Democrats drew behind them a number of minor right-wing parties and the Popular National Union, presenting Witos with an ultimatum demanding expansion of the coalition's base. This time Witos barely managed to save the situation. As a result, Steczkowski withdrew his resignation, while inside the Popular National Union the struggle has sharpened between the left faction of Skulski [and the right] — continuation follows.

## 2. Cryptographic Parameters and Quantitative Controls

- **Cipher system:** Soviet NKID `SWET` 2-digit substitution (`targets/swet1921/key.tsv`, SHA-256 `7d0a1868a08539f8...`, zero cells modified) superenciphered by `26`-column SWET Order `006p` permutation `[1, 2, 9, 22, 4, 16, 8, 12, 11, 6, 23, 13, 21, 14, 3, 20, 18, 15, 17, 19, 0, 5, 7, 10, 24, 25]`.
- **5,000-trial statistical controls (`control.py`):**
  1. Table permutation / redeal control (5,000 trials): `z = 5.98`, `0 / 5000` exceedances.
  2. `26`-column transposition permutation control (5,000 trials): `z = 11.00`, `0 / 5000` exceedances.
  3. `988`-digit payload stream permutation control (5,000 trials): `z = 11.12`, `0 / 5000` exceedances.

## Transcription doubts

- Four of the eight 25-group counters were garbled by single digits during wireless reception (`00030` at 51 for `00050`, `10075` at 77 for `00075`, `90150` at 156 for `00150`, and `00157` at 183 for `00175`), while exact consecutive duplicate groups appear at `105–106` (`41407`) and `166–167` (`36599`) — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.
- Skipping all eight counters and both verbatim duplicates restores exact dual-indicator length `988` (`494` pairs, 26-column Order `006p`, terminal zero fill `2` from `50700`) — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 31 bracketed word(s) affected by single-digit wireless reception slips or dropped groups in single-witness Polish intercept sheet - blocker: illegible; Single-witness Polish radio-intercept copy in I_301_8_660_3.pdf pp. 90-92 with no parallel NARA M316 or Moscow outgoing copy staged

## Escalation

- [x] siblings: Cross-checked all 115 dispatches in `targets/swet1921/`, `targets/swet1921_latin/`, and Batches 56–59 across `CAW-WBH I.301.8.660` parts 3–5.
- [x] clear-pages: Inspected adjacent pages in `I_301_8_660_3.pdf`; no contemporary Polish Cipher Bureau worksheet or translation accompanies PDF pp. `90-92`.
- [x] known-keys: Applied Craig Vander Galien's frozen `targets/swet1921/key.tsv` (`SHA-256: 7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`) without modifying or adding a single cell.
- [x] print: Checked *Dokumenty vneshnei politiki SSSR* vol. IV (1921); confidential NKID, Narkomvneshtorg, and Comintern wireless traffic in this intercept series was omitted from published diplomatic volumes.
- [x] key-rebuild: Exact `26`-column Order `006p` permutation `[1, 2, 9, 22, 4, 16, 8, 12, 11, 6, 23, 13, 21, 14, 3, 20, 18, 15, 17, 19, 0, 5, 7, 10, 24, 25]` and framing indices are stored in `key.json` and mechanically verified by `replay.py`.
- [x] retry: If NARA RG 59 / M316 or British HW 12 holds a parallel wireless reception of this dispatch, collating the second witness will resolve the remaining bracketed single-digit wireless slips.
- [ ] physical: Consult AVP RF Moscow (NKID cipher files for 1921) and RGASPI (`f. 495` Comintern) for the outgoing signed originals.
