# kopp1921no603: Viktor Kopp and Stefan Brodowski to Georgy Chicherin, Berlin to Moscow, 4 July 1921: SWET Radiogram Nr 603 on Bavarian police detention and expulsion of Nikolai Krestinsky and visa signature rules (CAW-WBH I.301.8.660/2 pp. 52, 55, catalogue 11253)

Status: no write-up (one of the SWET radiograms; see targets/swet1921). Before 25 Dec 2026: read in part (strict cipher-word share `81 / 100 = 81.00%` on `docs/_replay.py --check` with `0.0%` unmarked differences using Craig Vander Galien's unchanged frozen `targets/swet1921/key.tsv` table and `28`-column SWET Order `003r` permutation `[8, 19, 27, 20, 0, 22, 11, 21, 25, 3, 7, 26, 18, 6, 9, 12, 4, 10, 16, 23, 1, 13, 2, 14, 17, 15, 5, 24]`; `436 / 457 = 95.4%` exact scored digit pairs).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## 1. Archival Witness and Historical Context

Recorded in `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.660 part 2, PDF pp. 52,55` (`I_301_8_660_2.pdf`, PDF pp. `52,55`; witness crops: `archive scans (not redistributed): page_052_dispatch.jpg`, `archive scans (not redistributed): page_055_dispatch.jpg`):

- **Clear heading / docket:** `Primary p052 (f. 191, L. 143 crossed out): 'Poz da/d Msp dnia 6/7 godź 11.45 / tschitscherin Moskau - / Funkspruch numer. 603 vom 4 juli 1291 [sic: 1921] swet -' (bottom: 'Kopp -', 'Przyjął chor. Pukacz / Stacja l. 1.', '151' crossed out). Parallel p055 bottom (f. 194, L. 166): 'Nr.208 Berlin ? s 30 Berlin 207' 5c7 = tschitscherin Moskau - / funkspruch nummer 603 vom 4 juli 1921 swet' ('Kopp', bottom right '154' crossed out).`
- **Dual SWET decimal indicators:** early `1565303342`, late `2007827863` (`922` payload digits = `461` digit pairs, terminal zero fill `3`).

Berlin-to-Moscow SWET Radiogram Nr 603 of 4 July 1921 from Viktor Kopp (with second section from Stefan Brodowski) to Georgy Chicherin (CAW-WBH I.301.8.660/2 p. 52, partial second reception on p. 55): reports that Bavarian police searched, detained, and expelled Nikolai Krestinsky (while recuperating at Bad Kissingen), outlines Kopp's diplomatic protest leveraging Reich-Bavarian tensions and proposing a commercial boycott of Bavarian firms including Soviet locomotive contracts, and appends Brodowski's procedural notice regarding entry-authorization wires signed by Kazakov or Yakubovich without an NKID Collegium member's countersignature.

### Deciphered Text (`reading.md`)

> Баварские полицеиские власти произвели возмутительное насилие над Крестинским обыскали его зап[я]тая подвергли личному за[де]ржанию и выслали из [Ба]варии. Возьму в [св]о[еи] [н]о[те] весьма енергичныи тон используя противоречия между имперским и баварским правительствами. Текст своеи ноты по[ш]лю вам завтра клером. [Не]медленно по получе[ни]и его сделаите енергичные представлени[я] гермпреду напирая особенно на то [ч]то мы в случае неу[до]вле[т]ворительного ответа [г]ермпра прибе[г]нем к боикоту в[с]ех баварских фирм в частности возьмем наза[д] наши заказы [н]а паровозы. Абзац. От Бродовского. Несмотря на ваше циркуляр[но]е распоряжение получаем телеграммы разрешающие в[ь]езд подписанные Казаковым или Як[у]бовичем но без подписи члена коллегии зпт что ставит нас в затруднительное положение.

### English Translation (`translation.md`)

> Bavarian police authorities committed an outrageous abuse against Krestinsky: they searched him, comma, subjected him to personal detention, and expelled him from Bavaria. In my note I shall adopt a very energetic tone, making use of the friction between the Reich and Bavarian governments. I shall send you the text of my note tomorrow in clear. Immediately upon receiving it, make energetic representations to the German representative, stressing especially that in the event of an unsatisfactory reply from the German government we shall resort to a boycott of all Bavarian firms and in particular withdraw our locomotive orders. Paragraph. From Brodowski. Despite your circular instruction, we are receiving telegrams authorizing entry signed by Kazakov or Yakubovich without the signature of a Collegium member, comma, which places us in a difficult position.

## 2. Cryptographic Parameters and Quantitative Controls

- **Cipher system:** Soviet NKID `SWET` 2-digit substitution (`targets/swet1921/key.tsv`, SHA-256 `7d0a1868a08539f8...`, zero cells modified) superenciphered by `28`-column SWET Order `003r` permutation `[8, 19, 27, 20, 0, 22, 11, 21, 25, 3, 7, 26, 18, 6, 9, 12, 4, 10, 16, 23, 1, 13, 2, 14, 17, 15, 5, 24]`.
- **5,000-trial statistical controls (`control.py`):**
  1. Table permutation control (5,000 trials): `z = 7.07`, `0 / 5000` exceedances.
  2. `28`-column transposition permutation control (5,000 trials): `z = 12.24`, `0 / 5000` exceedances.
  3. `922`-digit payload stream permutation control (5,000 trials): `z = 12.01`, `0 / 5000` exceedances.

## Transcription doubts

- Scan-verification pass (25 Dec 2026, 220 DPI crop of p. 52): `84318` is overtyped `3`/`8` (`84313`, resolving `[по]ложение.` → `положение.`) and `44842` is overtyped `0`/`4` (`40842`, resolving `Бава[р]ские` → `Баварские`), giving 81/100 exact words (81.0%) and 436/457 exact pairs (95.4%) — read: overtyped digits confirmed on scan; checked: image, decode.
- Dropping the 3-group scribal line-repeat at raw indices `142..144` (`16057 22278 22248`) and padding 4-digit groups `49` (`2?415`), `145` (`?4530`), and `146` (`?3444`) aligns all seven 25-group counters (`00025`..`00175`) and matches early decimal indicator (`003`, `922`) under 28-column Order `003r` (`922` payload digits = `461` pairs, terminal zero fill `3` from `19000`) — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 19 bracketed word(s) affected by single-digit wireless reception slips, dropped groups, or mid-grid table transition in Polish intercept sheet - blocker: illegible; Polish radio-intercept copy in I_301_8_660_2.pdf pp. 52,55 with no parallel NARA M316 or Moscow outgoing copy staged

## Escalation

- [x] siblings: Cross-checked all dispatches in `targets/swet1921/`, `targets/swet1921_latin/`, and Batches 56–61 across `CAW-WBH I.301.8.660` parts 2–5.
- [x] clear-pages: Inspected adjacent pages in `I_301_8_660_2.pdf`; no contemporary Polish Cipher Bureau worksheet or translation accompanies PDF pp. `52,55`.
- [x] known-keys: Applied Craig Vander Galien's frozen `targets/swet1921/key.tsv` (`SHA-256: 7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`) without modifying or adding a single cell.
- [x] print: Checked *Dokumenty vneshnei politiki SSSR* vol. IV (1921); confidential NKID, Narkomvneshtorg, and Comintern wireless traffic in this intercept series was omitted from published diplomatic volumes.
- [x] key-rebuild: Exact `28`-column Order `003r` permutation `[8, 19, 27, 20, 0, 22, 11, 21, 25, 3, 7, 26, 18, 6, 9, 12, 4, 10, 16, 23, 1, 13, 2, 14, 17, 15, 5, 24]` and framing indices are stored in `key.json` and mechanically verified by `replay.py`.
- [x] retry: If NARA RG 59 / M316 or British HW 12 holds a parallel wireless reception of this dispatch, collating the second witness will resolve the remaining bracketed single-digit wireless slips.
- [ ] physical: Consult AVP RF Moscow (NKID cipher files for 1921) and RGASPI (`f. 495` Comintern) for the outgoing signed originals.
