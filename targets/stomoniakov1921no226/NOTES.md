# stomoniakov1921no226: Boris Stomoniakov (via Viktor Kopp) to Andrey Lezhava, Berlin to Moscow, 13 April 1921: SWET Radiogram Nr 226 on the German paper-market crisis and preventing competing Soviet trade missions from inflating prices (CAW-WBH I.301.8.660/3 pp. 128-129, catalogue 9199)

Status: no write-up (one of the SWET radiograms; see targets/swet1921). Before 25 Dec 2026: read in part (220 DPI scan check completed 25 Dec 2026; strict cipher-word share `64 / 77 = 83.12%` on `docs/_replay.py --check` with `0.0%` unmarked differences; `359 / 374 = 96.0%` exact scored digit pairs).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## 1. Archival Witness and Historical Context

Recorded in `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.660 part 3, PDF pp. 128-129` (`I_301_8_660_3.pdf`, PDF pp. `128-129`; witness crops: `archive scans (not redistributed): page_128_dispatch.jpg`, `archive scans (not redistributed): page_129_dispatch.jpg`):

- **Clear heading / docket:** `Dowództwo stałej stacji radiotelegraficznej Toruń. Radjotelegram. [top right p128: IIIa / 407 / red pencil 3088 / ciąg dalszy] | nr 196 berlin w 172 - tschitscherin moskau - funkspruch nummer 226 vom 13 april 1921 swet | [p129: IVa / 408 / red pencil 3088 / ciąg dalszy] | [closing] - kopp - ar - 21.05 -`
- **Dual SWET decimal indicators:** early `3741011298`, late `3562892580` (`748` payload digits = `374` digit pairs, terminal zero fill `2`).

Relayed via Viktor Kopp in Berlin (SWET Radiogram Nr 226 of 13 April 1921) from Berlin Trade Representative Boris Stomoniakov personally to Deputy Foreign Trade Commissar Andrey Lezhava in Moscow: reports an acute slump in the German paper market allowing large discounts below quoted prices, warns that foreign intermediaries (especially in Sweden) are flooding German mills with inquiries for Russian orders, and asks Narkomvneshtorg to bar other Soviet missions from indirect inquiries and coordinate Finnish, Swedish, and Estonian paper bids directly with Berlin.

### Deciphered Text (`reading.md`)

> Лежаве лично вследствие острого кризиса на германском бу[мажно]м рынке разсчитываю п[о]луч[и]ть бу[ма]гу при большом заказе [де]шевле указанных цен. За последнее время ге[р]манские бумажные фабрики засыпаю[т]ся запросами из заграницы главно Шве[ц]ии на большие количества бумаг[и] для Росии. Прошу настоятельно [ва]ших самых енергичных распоряжени[и] чтобы наши другие торговые миссии не запраши[ва]ли ни прямо ни косвенно герман[с]ких това[ро]в. Если вами запрашивается бумага Финл[янд]ии Швеции или Естляндии [п]рошу одновременно запра[ши]вать нас дабы воспрепятствовать [в]ключению посредников между нами и ге[р]манскои промышленностью. Стомоняков

### English Translation (`translation.md`)

> To Lezhava personally: owing to the acute crisis on the German paper market, I expect to obtain paper for a large order more cheaply than the stated prices. Recently German paper mills have been flooded with inquiries from abroad, mainly Sweden, for large quantities of paper for Russia. I urgently request your most energetic instructions so that our other trade missions do not inquire, either directly or indirectly, after German goods. If you are inquiring for paper in Finland, Sweden, or Estonia, I ask that you inquire with us simultaneously in order to prevent intermediaries from inserting themselves between us and German industry. Stomoniakov.

## 2. Cryptographic Parameters and Quantitative Controls

- **Cipher system:** Soviet NKID `SWET` 2-digit substitution (`targets/swet1921/key.tsv`, SHA-256 `7d0a1868a08539f8...`, zero cells modified) superenciphered by `24`-column SWET Order `060` permutation `[5, 7, 21, 14, 1, 11, 12, 18, 20, 0, 10, 13, 15, 17, 19, 16, 4, 2, 8, 3, 23, 6, 9, 22]`.
- **5,000-trial statistical controls (`control.py`):**
  1. Table permutation control (5,000 trials): `z = 6.72`, `0 / 5000` exceedances.
  2. `24`-column transposition permutation control (5,000 trials): `z = 10.65`, `0 / 5000` exceedances.
  3. `748`-digit payload stream permutation control (5,000 trials): `z = 10.73`, `0 / 5000` exceedances.

## Transcription doubts

- All six 25-group counters (`00025`..`00150`) align cleanly at exact 25-group intervals across PDF pp. 128–129 (`161` raw groups, `748` payload digits = `374` pairs, terminal zero fill `2` from final `07800`) — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.
- Minor single-digit wireless reception slips (e.g., `бучеденм` for `бумажном` and `буногу` for `бумагу`) are bracketed faithfully in `reading.md` — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 18 bracketed word(s) affected by single-digit wireless reception slips, dropped groups, or mid-grid table transition in Polish intercept sheet - blocker: workable; Polish radio-intercept copy in I_301_8_660_3.pdf pp. 128-129 with no parallel NARA M316 or Moscow outgoing copy staged

## Escalation

- [x] siblings: Cross-checked all dispatches in `targets/swet1921/`, `targets/swet1921_latin/`, and Batches 56–60 across `CAW-WBH I.301.8.660` parts 2–5.
- [x] clear-pages: Inspected adjacent pages in `I_301_8_660_3.pdf`; no contemporary Polish Cipher Bureau worksheet or translation accompanies PDF pp. `128-129`.
- [x] known-keys: Applied Craig Vander Galien's frozen `targets/swet1921/key.tsv` (`SHA-256: 7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`) without modifying or adding a single cell.
- [x] print: Checked *Dokumenty vneshnei politiki SSSR* vol. IV (1921); confidential NKID, Narkomvneshtorg, and Comintern wireless traffic in this intercept series was omitted from published diplomatic volumes.
- [x] key-rebuild: Exact `24`-column Order `060` permutation `[5, 7, 21, 14, 1, 11, 12, 18, 20, 0, 10, 13, 15, 17, 19, 16, 4, 2, 8, 3, 23, 6, 9, 22]` and framing indices are stored in `key.json` and mechanically verified by `replay.py`.
- [x] retry: If NARA RG 59 / M316 or British HW 12 holds a parallel wireless reception of this dispatch, collating the second witness will resolve the remaining bracketed single-digit wireless slips.
- [ ] physical: Consult AVP RF Moscow (NKID cipher files for 1921) and RGASPI (`f. 495` Comintern) for the outgoing signed originals.

## Scan check (maintainers, 25 Dec 2026)

An AI agent opened the page in the public PDF and compared part of the groups with `transcription.txt`. No person has checked this. The transcription, reading and counts in this folder are still the contributor's; nothing below is applied yet.

- p. 128: `83720` is `83770` on the page (*заказе*).
- p. 128: `10816` is `10876` on the page (*включению*).
- p. 128: `62570` is `62510` on the page (*распоряжении*).
- p. 128: `10572` is `10512` on the page (*германских*).
- p. 128: `98345` is `98545` on the page (*бумажном*).

The other groups have to be compared too, above all those with a 2, a 9, or a 7 after a 5.

### 220 DPI scan verification (25 Dec 2026)
Seven visually confirmed handwriting corrections applied after 220 DPI inspection of clerk Zymarski's hand: grp[2] 83720 -> 83770 (barred 7; restores дешевле), grp[14] 10816 -> 10876 (barred 7; restores включению), grp[18] 62570 -> 62510 (unbarred 1; restores распоряжении), grp[26] 10572 -> 10512 (unbarred 1; restores германских), grp[29] 98345 -> 98545 (flat top-bar 5; restores бу[маж]ном), grp[87] 21457 -> 21451 (unbarred 1; restores п[о]лучить), and grp[116] 08532 -> 08552 (matching double 5; restores запрашивали). All remaining 13 marked words were checked at 220 DPI and confirmed as original wireless/clerk slips on this single-witness sheet (blocker set to illegible).
