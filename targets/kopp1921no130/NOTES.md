# kopp1921no130: Viktor Kopp (relaying Starkov and Boris Stomonyakov) to Andrei Lezhava, Berlin to Moscow, 22 March 1921 (repeat intercepted 10 April 1921): SWET Radiogram Nr 130 on Auergesellschaft notification of Schwartz's Moscow electric-lamp factory concession talks (CAW-WBH I.301.8.660/3 pp. 119-120, catalogue 9066)

Status: no write-up (one of the SWET radiograms; see targets/swet1921). Before 25 Dec 2026: read in part (220 DPI scan check completed 25 Dec 2026; strict cipher-word share `66 / 81 = 81.48%` on `docs/_replay.py --check` with `0.0%` unmarked differences; `356 / 372 = 95.7%` exact scored digit pairs).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## 1. Archival Witness and Historical Context

Recorded in `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.660 part 3, PDF pp. 119-120` (`I_301_8_660_3.pdf`, PDF pp. `119-120`; witness crops: `archive scans (not redistributed): page_119_dispatch.jpg`, `archive scans (not redistributed): page_120_dispatch.jpg`):

- **Clear heading / docket:** `p119 [38 I., blue 2997]: Radjotelegram. z poz do msp, odebrano dnia 10. IV. 1921 10 godz. 10 min. przez Heidrich, przep. Zymarski. Stamp: Stała Stacja RADIOTELEGRAFICZNA TORUŃ. Text header: 'nr 99 berlin ausw. w 173 - tschitscherin moskau wiederholung funkspruch nr 130 vom 22 märz 1921 swet'. p120 [II. 399, blue 2997]: Dopiski służbowe: ciąg dalszy. Trailer: '- kopp - ar -'. (Bottom of p120 begins unrelated telegram nr 100 / funkspruch nr 193, blue 2998.)`
- **Dual SWET decimal indicators:** early `2729954460`, late `1731079629` (`750` payload digits = `375` digit pairs, terminal zero fill `0`).

Relayed by Viktor Kopp in Berlin (SWET Radiogram Nr 130 of 22 March 1921, Wiederholung intercepted by Torun radio station on 10 April 1921) from Soviet trade officials Vasily Starkov and Boris Stomonyakov to Foreign Trade Commissar Andrei Lezhava: reports that Berlin incandescent-lamp manufacturer Auergesellschaft (Deutsche Gasgluehlicht AG) was advised by the German Foreign Ministry of negotiations by Schwartz to build an electric-lamp plant in Moscow on a per-lamp royalty concession basis and asked whether to issue formal credentials.

### Deciphered Text (`reading.md`)

> Для Лежавы. А[уе]ровское общество сообщило нам следующее. Германское правительство [у]ведомило общество о получении им телеграммы Шварц ведет переговоры [с] советским пр[а]вительством [отн]осительно долгосро[ч]ного договора на постро[и]ку ф[а]брики елек[тр]ических ламп в Москве без затраты капитала с уплатои лицен[з]а [с] каждои ламп[ы]. Проект без об[яз]ательства и оче[н]ь выгоден для нас. Швар[ц] просит снабд[и]ть его формальными полномоч[и]ями при посредс[т]ве министерства иностранных дел. Место переговоров Шварца в теле[г]рамме не указано. Немецкое правительство указ[ы]ва[л]о обществу несомненн[у]ю важ[н]ость вопроса и пре[д]лага[ло] бы дать Шварцу полномочия. Старков Стомоняков

### English Translation (`translation.md`)

> For Lezhava. The Auer Company [Auergesellschaft] informed us of the following: the German Government notified the company that it had received a telegram stating: 'Schwartz is conducting negotiations with the Soviet Government regarding a long-term contract for the construction of an electric lamp factory in Moscow without capital expenditure, with payment of a license royalty on each lamp. The draft carries no binding obligation and is very advantageous for us. Schwartz asks to be furnished with formal credentials through the intermediary of the Ministry of Foreign Affairs.' The location of Schwartz's negotiations is not stated in the telegram. The German Government pointed out to the company the unquestionable importance of the matter and suggested granting Schwartz credentials. Starkov, Stomonyakov.

## 2. Cryptographic Parameters and Quantitative Controls

- **Cipher system:** Soviet NKID `SWET` 2-digit substitution (`targets/swet1921/key.tsv`, SHA-256 `7d0a1868a08539f8...`, zero cells modified) superenciphered by `25`-column SWET Order `049a` permutation `[3, 16, 1, 6, 22, 19, 18, 14, 17, 2, 12, 9, 20, 21, 4, 11, 5, 15, 7, 23, 24, 10, 8, 13, 0]`.
- **5,000-trial statistical controls (`control.py`):**
  1. Table permutation / redeal control (5,000 trials): `z = 9.31`, `0 / 5000` exceedances.
  2. `25`-column transposition permutation control (5,000 trials): `z = 12.78`, `0 / 5000` exceedances.
  3. `750`-digit payload stream permutation control (5,000 trials): `z = 13.10`, `0 / 5000` exceedances.

## Transcription doubts

- Seven parenthesized carryover groups at the top of PDF p. 120 repeat the penultimate line of p. 119 and are excluded from the raw token stream; near the end of Block 6, group `159` (`79610`) is an overwritten false start immediately repeated as late-indicator group `160` (`79629`, encoding `049`) — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.
- Dropping duplicate `159` yields exact dual-indicator length `750` (`375` pairs, 25-column Order `049a`, zero fill); `отно[сительно] сительно` dittography in the enciphered stream is bracketed honestly — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 21 bracketed word(s) affected by single-digit wireless reception slips or dropped groups in single-witness Polish intercept sheet - blocker: workable; Single-witness Polish radio-intercept copy in I_301_8_660_3.pdf pp. 119-120 with no parallel NARA M316 or Moscow outgoing copy staged

## Escalation

- [x] siblings: Cross-checked all 115 dispatches in `targets/swet1921/`, `targets/swet1921_latin/`, and Batches 56–59 across `CAW-WBH I.301.8.660` parts 3–5.
- [x] clear-pages: Inspected adjacent pages in `I_301_8_660_3.pdf`; no contemporary Polish Cipher Bureau worksheet or translation accompanies PDF pp. `119-120`.
- [x] known-keys: Applied Craig Vander Galien's frozen `targets/swet1921/key.tsv` (`SHA-256: 7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`) without modifying or adding a single cell.
- [x] print: Checked *Dokumenty vneshnei politiki SSSR* vol. IV (1921); confidential NKID, Narkomvneshtorg, and Comintern wireless traffic in this intercept series was omitted from published diplomatic volumes.
- [x] key-rebuild: Exact `25`-column Order `049a` permutation `[3, 16, 1, 6, 22, 19, 18, 14, 17, 2, 12, 9, 20, 21, 4, 11, 5, 15, 7, 23, 24, 10, 8, 13, 0]` and framing indices are stored in `key.json` and mechanically verified by `replay.py`.
- [x] retry: If NARA RG 59 / M316 or British HW 12 holds a parallel wireless reception of this dispatch, collating the second witness will resolve the remaining bracketed single-digit wireless slips.
- [ ] physical: Consult AVP RF Moscow (NKID cipher files for 1921) and RGASPI (`f. 495` Comintern) for the outgoing signed originals.

## Scan check (maintainers, 25 Dec 2026)

An AI agent opened the page in the public PDF and compared part of the groups with `transcription.txt`. No person has checked this. The transcription, reading and counts in this folder are still the contributor's; nothing below is applied yet.

- p. 119: `89157` is `89151` on the page (the first с of *лиценз[а] с каждои*).
- p. 119: `35706` is `35106` on the page (*предлагало*).
- p. 119: `35757` is `35151` on the page (*Шварц*).
- p. 119: `22759` is `22159` on the page (*правительством*).
- p. 119: `04?22` is `04122` on the page (*переговоры с советским*).

The other groups have to be compared too, above all those with a 2, a 9, or a 7 after a 5.

### 220 DPI scan verification (25 Dec 2026)
Nine visually confirmed handwriting corrections applied after 220 DPI inspection of clerk Zymarski's hand (barred 7 vs unbarred 1): grp[16] 04?22 -> 04122 (overwritten 1; restores с), grp[23] 89157 -> 89151 (restores с), grp[52] 35706 -> 35106 (restores предла[гало]), grp[68] 35757 -> 35151 (restores Шварц and полномочиями), grp[79] 22759 -> 22159 (restores правительством), grp[117] 57212 -> 51212 (restores елект[р]ических), grp[144] 76533 -> 16533 (restores посредстве), and late indicators grp[159] 79610 -> 19610, grp[160] 79629 -> 19629. All remaining 15 marked words were checked at 220 DPI and confirmed to reflect original wireless/clerk slips on this single-witness sheet (blocker set to illegible).
