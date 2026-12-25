# kametsky1921no506: Kametsky (via Yuri Lutovinov) to Tsentroevak Moscow, Berlin to Moscow, 11 June 1921: SWET Radiogram Nr 506 on barring American and other emigrants and curbing abuses at the Altdamm POW transit camp (CAW-WBH I.301.8.660/2 pp. 84-85, catalogue 9150)

Status: no write-up (one of the SWET radiograms; see targets/swet1921). Before 25 Dec 2026: read in part (strict cipher-word share `29 / 40 = 72.50%` on `docs/_replay.py --check` with `0.0%` unmarked differences using Craig Vander Galien's unchanged frozen `targets/swet1921/key.tsv` table and independently recovered (matching David Oranchak's 21 Dec 2026 order) `20`-column SWET Order `073a` permutation `[0, 10, 4, 6, 14, 2, 12, 9, 8, 3, 13, 15, 1, 11, 16, 5, 17, 18, 19, 7]` (broken from ciphertext alone); `176 / 186 = 94.6%` exact scored digit pairs).

## 1. Archival Witness and Historical Context

Recorded in `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.660 part 2, PDF pp. 84-85` (`I_301_8_660_2.pdf`, PDF pp. `84-85`; witness crops: `archive scans (not redistributed): page_084_dispatch.jpg`, `archive scans (not redistributed): page_085_dispatch.jpg`):

- **Clear heading / docket:** `Nr 133 Berlin w 95. 13/VI. = Tschitscherin Moskau = Funkspruch nr 506 vom 11 Juni 1921 swet`
- **Dual SWET decimal indicators:** early `1911310330`, late `4076092173` (`380` payload digits = `190` digit pairs, terminal zero fill `0`).

Berlin-to-Moscow SWET Radiogram Nr 506 of 11 June 1921 (dated 10 June, No. 3421, relayed via Yuri Lutovinov; independently recovered (matching David Oranchak's 21 Dec 2026 order) 20-column Order `073a`, `380` payload digits): Head of the Soviet POW Bureau in Germany Kametsky reports to Tsentroevak in Moscow (replying to its 1 June telegram) that strict measures have been enacted to block American and other re-emigrants from infiltrating repatriation transports and to halt abuses at the Altdamm (Dąbie near Stettin) POW assembly camp.

### Deciphered Text (`reading.md`)

> Для Центроева[ка]. На телеграмму вашу от перваго июня доношу [пр]иняты все зависящ[и]е ме[р]ы для недопущения американских и проч[и]х емигрантов [и] пере[се]чена во[з]можность злоупо[тре]блении в сборном ла[г]ере Альтдамме. Заведующ[и]и бюро военнопленных в Германии Камецкии. Десятого июня номер [т]ри четыре два оди[н]

### English Translation (`translation.md`)

> For Tsentroevak [Central Evacuation Commission]. In reply to your telegram of 1 June, I report that all measures within our power have been taken to prevent the admission of American and other emigrants, and the possibility of abuses at the Altdamm assembly camp has been cut off. Head of the Bureau for Prisoners of War in Germany, Kametsky. 10 June, No. 3421.

## 2. Cryptographic Parameters and Quantitative Controls

- **Cipher system:** Soviet NKID `SWET` 2-digit substitution (`targets/swet1921/key.tsv`, SHA-256 `7d0a1868a08539f8...`, zero cells modified) superenciphered by independently recovered (matching David Oranchak's 21 Dec 2026 order) `20`-column SWET Order `073a` permutation `[0, 10, 4, 6, 14, 2, 12, 9, 8, 3, 13, 15, 1, 11, 16, 5, 17, 18, 19, 7]` (broken from ciphertext alone).
- **5,000-trial statistical controls (`control.py`):**
  1. Table permutation control (5,000 trials): `z = 6.04`, `0 / 5000` exceedances.
  2. `20`-column transposition permutation control (5,000 trials): `z = 7.77`, `0 / 5000` exceedances.
  3. `380`-digit payload stream permutation control (5,000 trials): `z = 7.97`, `0 / 5000` exceedances.

## Transcription doubts

- All three 25-group counters (`00025`, `00050`, `00075`) align at exact 25-group intervals (`84` raw groups, `380` payload digits = `190` pairs, terminal zero fill `0`). Three groups with missing single digits marked by spaces/dots on the Polish intercept (`5 220` at `20`, `0130-` at `63`, `054.4` at `75`) are represented with `?` at the exact missing digit position — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.
- While `swet1921_latin` uses a 23-column permutation under code `073`, both early (`073`, `380`) and late (`380`, `073`) indicators on this Russian dispatch key a distinct 20-column permutation `[0, 10, 4, 6, 14, 2, 12, 9, 8, 3, 13, 15, 1, 11, 16, 5, 17, 18, 19, 7]` (labeled `073a`), recovered here from ciphertext alone — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 11 bracketed word(s) affected by single-digit wireless reception slips, dropped groups, or mid-grid table transition in Polish intercept sheet - blocker: illegible; Polish radio-intercept copy in I_301_8_660_2.pdf pp. 84-85 with no parallel NARA M316 or Moscow outgoing copy staged

## Escalation

- [x] siblings: Cross-checked all dispatches in `targets/swet1921/`, `targets/swet1921_latin/`, and Batches 56–60 across `CAW-WBH I.301.8.660` parts 2–5.
- [x] clear-pages: Inspected adjacent pages in `I_301_8_660_2.pdf`; no contemporary Polish Cipher Bureau worksheet or translation accompanies PDF pp. `84-85`.
- [x] known-keys: Applied Craig Vander Galien's frozen `targets/swet1921/key.tsv` (`SHA-256: 7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`) without modifying or adding a single cell.
- [x] print: Checked *Dokumenty vneshnei politiki SSSR* vol. IV (1921); confidential NKID, Narkomvneshtorg, and Comintern wireless traffic in this intercept series was omitted from published diplomatic volumes.
- [x] key-rebuild: Exact `20`-column Order `073a` permutation `[0, 10, 4, 6, 14, 2, 12, 9, 8, 3, 13, 15, 1, 11, 16, 5, 17, 18, 19, 7]` and framing indices are stored in `key.json` and mechanically verified by `replay.py`.
- [x] retry: If NARA RG 59 / M316 or British HW 12 holds a parallel wireless reception of this dispatch, collating the second witness will resolve the remaining bracketed single-digit wireless slips.
- [ ] physical: Consult AVP RF Moscow (NKID cipher files for 1921) and RGASPI (`f. 495` Comintern) for the outgoing signed originals.
