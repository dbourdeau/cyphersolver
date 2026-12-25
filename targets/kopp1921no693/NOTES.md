# kopp1921no693: Viktor Kopp to Georgy Chicherin, Berlin to Moscow, 23 July 1921: SWET Radiogram Nr 693 on Oberleutnant Guenther Voigt's recruitment for service in Afghanistan and salary terms (CAW-WBH I.301.8.660/2 pp. 11-12, catalogue 6335)

Status: no write-up (one of the SWET radiograms; see targets/swet1921). Before 25 Dec 2026: read in part (strict cipher-word share `51 / 74 = 68.92%` on `docs/_replay.py --check` with `0.0%` unmarked differences using Craig Vander Galien's unchanged frozen `targets/swet1921/key.tsv` table and independently recovered (matching David Oranchak's 21 Dec 2026 order) `21`-column SWET Order `078` permutation `[6, 20, 4, 2, 18, 11, 5, 10, 1, 3, 9, 12, 0, 13, 16, 8, 14, 17, 19, 15, 7]` (broken from ciphertext alone); `260 / 277 = 93.9%` exact scored digit pairs).

## 1. Archival Witness and Historical Context

Recorded in `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.660 part 2, PDF pp. 11-12` (`I_301_8_660_2.pdf`, PDF pp. `11-12`; witness crops: `archive scans (not redistributed): page_011_dispatch.jpg`, `archive scans (not redistributed): page_012_dispatch.jpg`):

- **Clear heading / docket:** `[p011 sheet 150 / L. 705] Msp de Poz dnia 24/7 godzina 1930 | pr 280 Berlin w 145 /143 24 12,30 s tschitscherin moskau - funkspruch nummer 693 vom 23 juli 1921 swet | [p012 sheet 151 / L. 710] Msp de Poz dnia 24/7 godzina 1945 | Berlin 135/143 24 12 r 30 s - tschitscherin mokau - funkspruch nummer 693 vom 23 juli 1921 swet | [closing] Kopp`
- **Dual SWET decimal indicators:** early `2781864588`, late `2514885548` (`568` payload digits = `284` digit pairs, terminal zero fill `2`).

Berlin-to-Moscow SWET Radiogram Nr 693 of 23 July 1921 from Plenipotentiary Representative Viktor Kopp to Georgy Chicherin (preserved in two Polish intercepts on PDF pp. 11–12): reports interviewing German officer Oberleutnant Guenther Voigt (recommended by Neumann) for Soviet service in Afghanistan at 2,500 German marks per month plus travel expenses, and requests repetition of the garbled tail of Voikov's Vneshtorg message Nr 1670 inside Moscow dispatch Nr 331/4261 of 12 July. Recovers previously unrecovered 21-column SWET Order `078` from ciphertext alone.

### Deciphered Text (`reading.md`)

> Обер леитна[н]т Гюнтер Фохт [ре]комендованныи Не[и]маном дл[я] работы в Афганистане представился мне сегодня. Он производит выгодное впечатление запятая готов выехать в [Мо]скву через [две] недели после нашего те[ле]графного вызова. Его тре[б]ова[ни]я две с полови[но]и т[ы]сячи гер[м] ма[р]ок [в] месяц и путевы[е] расхо[д]ы абзац [со]общите срочно ре[ш]ение. Абзац ва[ш] нор три три од[ин] дробь четыре два шесть один от один два и[ю]ля конец [те]легр. от Воикова для Вне[ш]торга за номером один шесть сем[ь] ноль повторите.

### English Translation (`translation.md`)

> Oberleutnant Guenther Voigt, recommended by Neumann for work in Afghanistan, reported to me today. He makes a favorable impression, and is ready to depart for Moscow two weeks after our telegraphic summons. His terms: two and a half thousand German marks per month plus travel expenses. Paragraph. Communicate your decision urgently. Paragraph. In your No. 331/4261 of 12 July, repeat the end of the telegram from Voikov for Vneshtorg under No. 1670.

## 2. Cryptographic Parameters and Quantitative Controls

- **Cipher system:** Soviet NKID `SWET` 2-digit substitution (`targets/swet1921/key.tsv`, SHA-256 `7d0a1868a08539f8...`, zero cells modified) superenciphered by independently recovered (matching David Oranchak's 21 Dec 2026 order) `21`-column SWET Order `078` permutation `[6, 20, 4, 2, 18, 11, 5, 10, 1, 3, 9, 12, 0, 13, 16, 8, 14, 17, 19, 15, 7]` (broken from ciphertext alone).
- **5,000-trial statistical controls (`control.py`):**
  1. Table permutation control (5,000 trials): `z = 7.15`, `0 / 5000` exceedances.
  2. `21`-column transposition permutation control (5,000 trials): `z = 10.01`, `0 / 5000` exceedances.
  3. `568`-digit payload stream permutation control (5,000 trials): `z = 9.89`, `0 / 5000` exceedances.

## Transcription doubts

- First body group (`6322` at raw index 1) lacks its trailing 5th digit on the intercept sheet, and Block 2 (`00050..00075`) has `24` body groups (`1` dropped group before raw index 73) — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.
- Both early (`078`, `568`) and late (`568`, `078`) decimal indicators agree on `568` payload digits (`284` pairs, terminal zero fill `2` from `59200`) and independently recovered (matching David Oranchak's 21 Dec 2026 order) 21-column Order `078` permutation `[6, 20, 4, 2, 18, 11, 5, 10, 1, 3, 9, 12, 0, 13, 16, 8, 14, 17, 19, 15, 7]` — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 23 bracketed word(s) affected by single-digit wireless reception slips, dropped groups, or mid-grid table transition in Polish intercept sheet - blocker: illegible; Polish radio-intercept copy in I_301_8_660_2.pdf pp. 11-12 with no parallel NARA M316 or Moscow outgoing copy staged

## Escalation

- [x] siblings: Cross-checked all dispatches in `targets/swet1921/`, `targets/swet1921_latin/`, and Batches 56–60 across `CAW-WBH I.301.8.660` parts 2–5.
- [x] clear-pages: Inspected adjacent pages in `I_301_8_660_2.pdf`; no contemporary Polish Cipher Bureau worksheet or translation accompanies PDF pp. `11-12`.
- [x] known-keys: Applied Craig Vander Galien's frozen `targets/swet1921/key.tsv` (`SHA-256: 7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`) without modifying or adding a single cell.
- [x] print: Checked *Dokumenty vneshnei politiki SSSR* vol. IV (1921); confidential NKID, Narkomvneshtorg, and Comintern wireless traffic in this intercept series was omitted from published diplomatic volumes.
- [x] key-rebuild: Exact `21`-column Order `078` permutation `[6, 20, 4, 2, 18, 11, 5, 10, 1, 3, 9, 12, 0, 13, 16, 8, 14, 17, 19, 15, 7]` and framing indices are stored in `key.json` and mechanically verified by `replay.py`.
- [x] retry: If NARA RG 59 / M316 or British HW 12 holds a parallel wireless reception of this dispatch, collating the second witness will resolve the remaining bracketed single-digit wireless slips.
- [ ] physical: Consult AVP RF Moscow (NKID cipher files for 1921) and RGASPI (`f. 495` Comintern) for the outgoing signed originals.
