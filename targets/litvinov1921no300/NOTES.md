# litvinov1921no300: Maxim Litvinov to Viktor Kopp, Moscow to Berlin, 29 June 1921: SWET Radiogram Nr 300 transmitting verbatim the RCP(b) Politburo decree appointing Kopp Plenipotentiary Representative in Berlin over Yuri Lutovinov's objections (CAW-WBH I.301.8.660/3 pp. 61-62, catalogue 9051)

Status: no write-up (one of the SWET radiograms; see targets/swet1921). Read in part (updated 29 Dec 2026 on issue #4946 from 24/64 = 37.5% decoded, not read: strict cipher-word share `45 / 65 = 69.2%` on `docs/_replay.py --check` with `0.0%` unmarked differences using Craig Vander Galien's unchanged frozen `targets/swet1921/key.tsv` table and 28-column SWET Order `030`; `251 / 264 = 95.1%` exact scored digit pairs; `reading.md` has `66` whitespace words, of which `[о]` in `воп[рос] [о] [вас] [в]` has no aligned mechanical characters and is classed `added` by `docs/_replay.py`, giving `65` counted words vs `45 / 66` on a total-word automatic count).

## 1. Archival Witness and Historical Context

Recorded in `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.660 part 3, PDF pp. 61-62` (`I_301_8_660_3.pdf`, PDF pp. `61-62`; witness crops: `archive scans (not redistributed): page_061_dispatch.jpg`, `archive scans (not redistributed): page_062_dispatch.jpg`):

- **Clear heading / docket:** `Dowództwo Stacji Radiotelegraficznej Grudziądz, L.dz. 1985/a, Radjotelegramy odeb. 30/6 i 1/7 - 21r. / Berlin nr 300 w 124 swets - (pencil: 340, 341) (end: 29 juni nr 388 9/s litwinow / odb. sierż. Wierzdolski)`
- **Dual SWET decimal indicators:** early `1575009970` (`030 / 550`), late `1346083040` (`550 / 030`; `550` payload digits = `275` digit pairs, terminal zero fill `0`).

Outgoing Moscow SWET radiogram Nr 300 of 29 June 1921 from Deputy Foreign Commissar Maxim Litvinov to Viktor Kopp in Berlin: transmits the verbatim text of the RCP(b) Politburo decree (Protocol No. П42/6 of 25 June 1921, printed in *Moskva–Berlin: politika i diplomatiya Kremlya, 1920–1941*, vol. 1, Moscow: Nauka, 2011, Doc. 18, p. 40) rejecting Workers' Opposition figure Yuri Lutovinov's complaints against Kopp, appointing Kopp temporary Soviet Plenipotentiary Political Representative in Germany while separating the trade section and transferring it to Boris Stomonyakov, and directing Kopp to assume office immediately.

### Deciphered Text (`reading.md`)

> [Со]обща[ю] вам текст[у]ально постановление Поли[тб]юро кавычки ввиду того что в ответ на запрос Ц. К. Лутовинов не представил никаких серьезных данных могущих по[с]лужить [к] отводу Коппа назначи[ть] Коппа временно полномо[ч]ным политическим пред[ст]авителем в Берлине с выде[ле]нием торговои части и [пе]редачеи ее Стомоня[ко]ву кавычки. Лутовинов по [п]риезде сю[д]а наверно [в]новь поднимет воп[рос] [о] [вас] [в] ЦК. Тем не менее предлагаем вам немед[лен]но вступить в отправлени[е] своих обязанносте[и].

### English Translation (`translation.md`)

> I communicate to you verbatim the resolution of the Politburo, quote: 'In view of the fact that in response to the inquiry of the Central Committee Lutovinov did not present any serious evidence capable of serving to disqualify Kopp, to appoint Kopp temporarily as Plenipotentiary Political Representative in Berlin, separating the trade section and transferring it to Stomonyakov,' unquote. Upon arriving here Lutovinov will probably raise the question about you again in the Central Committee. Nevertheless, we instruct you to enter immediately upon the performance of your duties.

## 2. Cryptographic Parameters, Framing Repairs, and Quantitative Controls

- **Cipher system:** Soviet NKID `SWET` 2-digit substitution (`targets/swet1921/key.tsv`, SHA-256 `7d0a1868a08539f8...`, zero cells modified) superenciphered by `28`-column SWET Order `030` permutation `[8, 11, 13, 2, 14, 5, 18, 25, 9, 12, 16, 21, 15, 3, 19, 10, 22, 23, 26, 1, 27, 0, 7, 17, 6, 24, 20, 4]`.
- **Corrected reading of the sheet (`transcription.txt`):** raw index `71` (PDF p. 61 L14 G6) is `05580` on the scan (previously `05380`; second and third digits share the same two-stroke `5` shape; restores pair 235 `50 = ре` in *предлагаем*, lifting exact words from `44 / 65` to `45 / 65`). This is a corrected reading of the sheet, not a repair.
- **Framing repairs in `key.json` (`transcription.txt` keeps the sheet's groups as received):**
  - **Block 1 (`00025..00050`, raw `26..50`):** repair drops the adjacent duplicate `08103` at raw index `43` (p. 61 L8, where `08103` stands twice) and inserts one masked lost group (`?????`) before raw index `48` (`71191`). Exhaustive sweep over all 25 slots in Block 1 (fixing Block 3 at `82`): best is **`raw 48`** (`45 / 65` `docs/_replay.py` exact words, `251 / 264` units, `190.60` Russian lexicon+4-gram segmentation score, `-2.7789` disjoint Russian 3-gram mean log-prob); next best is **`raw 47`** (`43 / 65` exact words, `249 / 264` units, `186.60` lexicon+4-gram, `-2.8003` RU 3-gram). Fixing Block 3 at `83` keeps the same peak at `raw 48` (`47 / 65`, `185.00`, `-2.8388`) over `raw 47` (`45 / 65`, `181.00`, `-2.8603`).
  - **Block 3 (`00075..00100`, raw `78..103`):** keeps the existing repair dropping the two 4-digit static echoes at raw `87` (`9633`) and `88` (`2377?`), and moves the masked lost group from raw `78` to raw `82` (before `10637`). **Split/tie between `raw 82` and `raw 83`:** `raw 81` (`17189`) matches `4/4` payload digits and `raw 83` (`39458`) matches `5/5` digits (keeping *предлагаем* whole at both `82` and `83` once `05580` is read), pinning the missing group to `82` or `83`. On key-only language models (no reading), **`raw 82`** leads **`raw 83`**: Russian lexicon+4-gram segmentation `190.60` vs `185.00` (next best `raw 81` at `182.60`), disjoint Russian 3-gram mean log-prob `-2.7789` vs `-2.8388` (next best `raw 81` at `-2.8300`). On `docs/_replay.py` exact words, **`raw 83`** scores **`47 / 65`** (`252 / 263` units) vs **`raw 82`** at **`45 / 65`** (`251 / 264` units), solely because masking pair 224 (`97 = то` -> `9?`) allows `вас` and `в` in `вопвасвтоцк` to align as exact. Neither `82` nor `83` aligns `raw 82 = 10637` in place (`0/5` digits match expected `0637?` at `82` or `99254` at `83`), though `10637` contains the 4-digit run `0637` (shifted right by one digit, matching `пе/ко/п/в` in *передачеи / Стомонякову / приезде / вновь*), pointing to a lost group before `raw 82` plus a 1-digit shift inside `raw 82`. Because Doc. 18 (*Moskva–Berlin*, vol. 1, p. 40) was already known when `82` was chosen and the quantitative test remains split between `82` and `83`, `82` is retained here and is not counted as independent support for Doc. 18.
  - **Block 4:** keeps the existing repair dropping duplicate `94795` at raw index `105`.
- **5,000-trial statistical controls (`control.py`, disjoint Russian Cyrillic 3-gram corpus from non-SWET `targets/*/NOTES.md`, 955 words / 5,380 chars):**
  1. Table permutation / redeal control (5,000 trials): `z = 7.58`, `0 / 5000` exceedances.
  2. `28`-column transposition permutation control (5,000 trials): `z = 10.39`, `0 / 5000` exceedances.
  3. `550`-digit payload stream permutation control (5,000 trials): `z = 10.34`, `0 / 5000` exceedances.

## Transcription doubts

- In Block 1 (`00025..00050`), `08103` stands twice at raw `42–43` (p. 61 L8), offsetting one lost group masked before raw `48` (`71191`) in `key.json`; in Block 3 (`00075..00100`, `26` raw groups), groups `87` (`9633`) and `88` (`2377?`) are garbled wireless reception echoes between `86` (`23077`) and `89` (`96936`) offsetting one lost group masked before raw `82` (`10637`; tied/split with `83`), while group `105` (`94795`) on PDF p. 62 L2 is duplicated verbatim at `106` — read: as inked on Polish intercept sheet (repairs recorded in `key.json`; affected words bracketed in `reading.md`); checked: image, decode.
- Raw index `71` (PDF p. 61 L14 G6) was re-read from the scan as `05580` (both d2 and d3 share the same two-stroke `5` shape; previously `05380`), while the Grudziadz intercept clerk's crossed `7` vs `1`/`4` letterforms and scattered wireless slips account for the remaining single-digit differences marked in square brackets in `reading.md` — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 20 bracketed word(s) (plus 1 `added` word `[о]`) affected by single-digit wireless reception slips or dropped groups in single-witness Polish intercept sheet - blocker: illegible; Single-witness Polish radio-intercept copy in I_301_8_660_3.pdf pp. 61-62 with no parallel NARA M316 or Moscow outgoing copy staged (8 of the damaged words inside `кавычки ... кавычки` are independently attested in the printed Politburo protocol, *Moskva–Berlin*, vol. 1, Doc. 18, p. 40, and remain bracketed here rather than counted as exact from the cipher)

## Escalation

- [x] siblings: Cross-checked all 115 dispatches in `targets/swet1921/`, `targets/swet1921_latin/`, and Batches 56–59 across `CAW-WBH I.301.8.660` parts 3–5.
- [x] clear-pages: Inspected adjacent pages in `I_301_8_660_3.pdf`; no contemporary Polish Cipher Bureau worksheet or translation accompanies PDF pp. `61-62`.
- [x] known-keys: Applied Craig Vander Galien's frozen `targets/swet1921/key.tsv` (`SHA-256: 7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`) without modifying or adding a single cell.
- [x] print: Checked *Dokumenty vneshnei politiki SSSR* vol. IV (1921) and *Moskva–Berlin: politika i diplomatiya Kremlya, 1920–1941*, vol. 1 (Moscow: Nauka, 2011), where Doc. 18 (p. 40) prints the 25 June 1921 Politburo decree quoted between `кавычки ... кавычки`; Litvinov's framing sentences remain unprinted.
- [x] key-rebuild: Exact `28`-column Order `030` permutation `[8, 11, 13, 2, 14, 5, 18, 25, 9, 12, 16, 21, 15, 3, 19, 10, 22, 23, 26, 1, 27, 0, 7, 17, 6, 24, 20, 4]` and framing indices are stored in `key.json` and mechanically verified by `replay.py`.
- [x] retry: If NARA RG 59 / M316 or British HW 12 holds a parallel wireless reception of this dispatch, collating the second witness will resolve the remaining bracketed single-digit wireless slips.
- [ ] physical: Consult AVP RF Moscow (NKID cipher files for 1921) and RGASPI (`f. 495` Comintern) for the outgoing signed originals.
