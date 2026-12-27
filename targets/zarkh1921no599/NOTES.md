# zarkh1921no599: Zarkh (via Viktor Kopp) to Andrey Lezhava and Boris Stomoniakov, Berlin to Moscow, 4 July 1921: SWET Radiogram Nr 599 on illicit sales of Soviet santonin in Reval, Riga, and Stockholm depressing export prices (CAW-WBH I.301.8.660/2 pp. 38-39, catalogue 9001)

Status: no write-up (one of the SWET radiograms; see targets/swet1921). Before 25 Dec 2026: read in part (strict cipher-word share `28 / 52 = 53.85%` on `docs/_replay.py --check` with `0.0%` unmarked differences using Craig Vander Galien's unchanged frozen `targets/swet1921/key.tsv` table and `26`-column SWET Order `011` permutation `[4, 12, 19, 23, 25, 10, 0, 14, 21, 1, 15, 7, 18, 24, 3, 11, 8, 9, 22, 6, 17, 16, 2, 5, 13, 20]`; `188 / 221 = 85.1%` exact scored digit pairs).

## 1. Archival Witness and Historical Context

Recorded in `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.660 part 2, PDF pp. 38-39` (`I_301_8_660_2.pdf`, PDF pp. `38-39`; witness crops: `archive scans (not redistributed): page_038_dispatch.jpg`, `archive scans (not redistributed): page_039_dispatch.jpg`):

- **Clear heading / docket:** `rpt nr 35 berlin w 109 = tschitscherin moskau = funkspruch nummer 599 vom 4 juli 1921. spt.`
- **Dual SWET decimal indicators:** early `7951108010`, late `2213084061` (`450` payload digits = `225` digit pairs, terminal zero fill `0`).

Berlin-to-Moscow SWET Radiogram Nr 599 of 4 July 1921 (internal Berlin Vneshtorg Nr 183/a of 2 July, signed Zarkh; 26-column Order `011`, `450` payload digits): alerts Andrey Lezhava and Boris Stomoniakov that Soviet-monopoly pharmaceutical export santonin is being sold regularly on the black market in Reval (Tallinn) and Riga and re-exported to Stockholm, undercutting official foreign-trade prices and pointing to systematic warehouse theft inside Soviet Russia.

### Deciphered Text (`reading.md`)

> Для [Ле]жавы копия Стомон[я]ко[в]у. [По] имеющимся достовер[ны]м сведениям в Ревеле [и] Риге [п]родается [р]е[г]улярно наш сантонин. В Стокгольме тоже получаю[т] рег[у]лярн[о] сантонин из Ревеля. Ето пони[ж]ает цены исключает во[з]можность правильнои выгод[но]и продажи [т]о[вара] [з]а[гр]а[ниц]е[и]. Предпо[ла]гаем [си]стематичес[ко]е [х]ищение с на[ших] складов просим принять срочн[ы]е [м]еры второг[о] ию[л]я нр сто восем[ьдеся]т [три] а Зарх

### English Translation (`translation.md`)

> For Lezhava, copy to Stomoniakov. According to reliable information in our possession, our santonin is being sold regularly in Reval [Tallinn] and Riga. In Stockholm they are also regularly receiving santonin from Reval. This depresses prices and precludes the possibility of regular, profitable sale of the commodity abroad. We suspect systematic pilfering from our warehouses and ask that urgent measures be taken. 2 July, No. 183/a. Zarkh.

## 2. Cryptographic Parameters and Quantitative Controls

- **Cipher system:** Soviet NKID `SWET` 2-digit substitution (`targets/swet1921/key.tsv`, SHA-256 `7d0a1868a08539f8...`, zero cells modified) superenciphered by `26`-column SWET Order `011` permutation `[4, 12, 19, 23, 25, 10, 0, 14, 21, 1, 15, 7, 18, 24, 3, 11, 8, 9, 22, 6, 17, 16, 2, 5, 13, 20]`.
- **5,000-trial statistical controls (`control.py`):**
  1. Table permutation control (5,000 trials): `z = 5.89`, `0 / 5000` exceedances.
  2. `26`-column transposition permutation control (5,000 trials): `z = 7.91`, `0 / 5000` exceedances.
  3. `450`-digit payload stream permutation control (5,000 trials): `z = 7.92`, `0 / 5000` exceedances.

## Transcription doubts

- Clear header indicator was written `spt.` (wireless slip for `swet`), and single-digit corruption in the first pair of the early/late order quintets (`811` / `611`) masked `011`, while the late length quintet (`450`) matches the exact `450`-digit payload (`225` pairs, terminal zero fill `0`) — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.
- Three 4-digit groups (`3456.` at `55`, `5064` at `70`, `3521` at `89`) each lack their trailing 5th digit on the handwritten sheet and are padded honestly with `?` — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 24 bracketed word(s) affected by single-digit wireless reception slips, dropped groups, or mid-grid table transition in Polish intercept sheet - blocker: illegible; Polish radio-intercept copy in I_301_8_660_2.pdf pp. 38-39 with no parallel NARA M316 or Moscow outgoing copy staged

## Escalation

- [x] siblings: Cross-checked all dispatches in `targets/swet1921/`, `targets/swet1921_latin/`, and Batches 56–60 across `CAW-WBH I.301.8.660` parts 2–5.
- [x] clear-pages: Inspected adjacent pages in `I_301_8_660_2.pdf`; no contemporary Polish Cipher Bureau worksheet or translation accompanies PDF pp. `38-39`.
- [x] known-keys: Applied Craig Vander Galien's frozen `targets/swet1921/key.tsv` (`SHA-256: 7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`) without modifying or adding a single cell.
- [x] print: Checked *Dokumenty vneshnei politiki SSSR* vol. IV (1921); confidential NKID, Narkomvneshtorg, and Comintern wireless traffic in this intercept series was omitted from published diplomatic volumes.
- [x] key-rebuild: Exact `26`-column Order `011` permutation `[4, 12, 19, 23, 25, 10, 0, 14, 21, 1, 15, 7, 18, 24, 3, 11, 8, 9, 22, 6, 17, 16, 2, 5, 13, 20]` and framing indices are stored in `key.json` and mechanically verified by `replay.py`.
- [x] retry: If NARA RG 59 / M316 or British HW 12 holds a parallel wireless reception of this dispatch, collating the second witness will resolve the remaining bracketed single-digit wireless slips.
- [ ] physical: Consult AVP RF Moscow (NKID cipher files for 1921) and RGASPI (`f. 495` Comintern) for the outgoing signed originals.
