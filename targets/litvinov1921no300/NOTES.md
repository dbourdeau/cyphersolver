# litvinov1921no300: Maxim Litvinov to Viktor Kopp, Moscow to Berlin, 29 June 1921: SWET Radiogram Nr 300 transmitting verbatim the RCP(b) Politburo decree appointing Kopp Plenipotentiary Representative in Berlin over Yuri Lutovinov's objections (CAW-WBH I.301.8.660/3 pp. 61-62, catalogue 9051)

Status: no write-up (one of the SWET radiograms; see targets/swet1921). Before 25 Dec 2026: decoded, not read (under 45% of the words exact; strict cipher-word share `24 / 64 = 37.50%` on `docs/_replay.py --check` with `0.0%` unmarked differences using Craig Vander Galien's unchanged frozen `targets/swet1921/key.tsv` table and 28-column SWET Order `030`; `215 / 267 = 80.5%` exact scored digit pairs).

## 1. Archival Witness and Historical Context

Recorded in `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.660 part 3, PDF pp. 61-62` (`I_301_8_660_3.pdf`, PDF pp. `61-62`; witness crops: `archive scans (not redistributed): page_061_dispatch.jpg`, `archive scans (not redistributed): page_062_dispatch.jpg`):

- **Clear heading / docket:** `Dowództwo Stacji Radiotelegraficznej Grudziądz, L.dz. 1985/a, Radjotelegramy odeb. 30/6 i 1/7 - 21r. / Berlin nr 300 w 124 swets - (pencil: 340, 341) (end: 29 juni nr 388 9/s litwinow / odb. sierż. Wierzdolski)`
- **Dual SWET decimal indicators:** early `1575009940`, late `1946083040` (`550` payload digits = `275` digit pairs, terminal zero fill `0`).

Outgoing Moscow SWET radiogram Nr 300 of 29 June 1921 from Deputy Foreign Commissar Maxim Litvinov to Viktor Kopp in Berlin: transmits the verbatim text of the RCP(b) Politburo decree rejecting Workers' Opposition figure Yuri Lutovinov's complaints against Kopp, appointing Kopp temporary Soviet Plenipotentiary Political Representative in Germany while placing the Berlin trade mission under Boris Stomonyakov, and directing Kopp to assume office immediately.

### Deciphered Text (`reading.md`)

> [Со]обща[ю] вам те[к]стуально [по]становление Поли[т]б[юро] кавычки в[вид]у того что в ответ на зап[росы] Ц. К. Л[у]товинов не пре[д]ставил ни[ка]ких серьез[н]ых данны[х] могущих [пос]лужи[ть] [к] отводу Копп[а] назна[чить] Коппа време[н]но пол[номоч]ным политиче[с]ким пре[дст]авителем в Бе[р]лине с вы[деле]нием торгово[и] части [в] [в]е[дени]е [С]то[мо]н[яко]в[а] кавычки. [Лу]товинов [по] [п]риезде сю[да] наверно [в]новь подниме[т] воп[рос] [о] [вас] [в] ЦК. Тем не ме[не]е п[ре]дл[а]гаем вам не[ме]д[лен]но всту[пи]ть в отправ[ле]ни[е] своих [о]бязанност[еи].

### English Translation (`translation.md`)

> I communicate to you verbatim the resolution of the Politburo, quote: 'In view of the fact that in response to the inquiries of the Central Committee Lutovinov did not present any serious evidence capable of serving to disqualify Kopp, to appoint Kopp temporarily as Plenipotentiary Political Representative in Berlin, separating the trade section under the authority of Stomonyakov,' unquote. Upon arriving here Lutovinov will probably raise the question about you again in the Central Committee. Nevertheless, we instruct you to enter immediately upon the performance of your duties.

## 2. Cryptographic Parameters and Quantitative Controls

- **Cipher system:** Soviet NKID `SWET` 2-digit substitution (`targets/swet1921/key.tsv`, SHA-256 `7d0a1868a08539f8...`, zero cells modified) superenciphered by `28`-column SWET Order `030` permutation `[8, 11, 13, 2, 14, 5, 18, 25, 9, 12, 16, 21, 15, 3, 19, 10, 22, 23, 26, 1, 27, 0, 7, 17, 6, 24, 20, 4]`.
- **5,000-trial statistical controls (`control.py`):**
  1. Table permutation / redeal control (5,000 trials): `z = 3.85`, `0 / 5000` exceedances.
  2. `28`-column transposition permutation control (5,000 trials): `z = 5.32`, `0 / 5000` exceedances.
  3. `550`-digit payload stream permutation control (5,000 trials): `z = 5.44`, `0 / 5000` exceedances.

## Transcription doubts

- In Block 3 (`00075..00100`, `26` raw groups), groups `87` (`9633`) and `88` (`2377?`) are garbled wireless reception echoes between `86` (`23077`) and `89` (`96936`) offsetting 1 dropped group earlier in the block, while group `105` (`94795`) on PDF p. 62 L2 is duplicated verbatim at `106` — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.
- The Grudziadz intercept clerk's crossed `7` vs `1`/`4` letterforms account for localized single-digit differences marked in square brackets in `reading.md` — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 40 bracketed word(s) affected by single-digit wireless reception slips or dropped groups in single-witness Polish intercept sheet - blocker: illegible; Single-witness Polish radio-intercept copy in I_301_8_660_3.pdf pp. 61-62 with no parallel NARA M316 or Moscow outgoing copy staged

## Escalation

- [x] siblings: Cross-checked all 115 dispatches in `targets/swet1921/`, `targets/swet1921_latin/`, and Batches 56–59 across `CAW-WBH I.301.8.660` parts 3–5.
- [x] clear-pages: Inspected adjacent pages in `I_301_8_660_3.pdf`; no contemporary Polish Cipher Bureau worksheet or translation accompanies PDF pp. `61-62`.
- [x] known-keys: Applied Craig Vander Galien's frozen `targets/swet1921/key.tsv` (`SHA-256: 7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`) without modifying or adding a single cell.
- [x] print: Checked *Dokumenty vneshnei politiki SSSR* vol. IV (1921); confidential NKID, Narkomvneshtorg, and Comintern wireless traffic in this intercept series was omitted from published diplomatic volumes.
- [x] key-rebuild: Exact `28`-column Order `030` permutation `[8, 11, 13, 2, 14, 5, 18, 25, 9, 12, 16, 21, 15, 3, 19, 10, 22, 23, 26, 1, 27, 0, 7, 17, 6, 24, 20, 4]` and framing indices are stored in `key.json` and mechanically verified by `replay.py`.
- [x] retry: If NARA RG 59 / M316 or British HW 12 holds a parallel wireless reception of this dispatch, collating the second witness will resolve the remaining bracketed single-digit wireless slips.
- [ ] physical: Consult AVP RF Moscow (NKID cipher files for 1921) and RGASPI (`f. 495` Comintern) for the outgoing signed originals.
