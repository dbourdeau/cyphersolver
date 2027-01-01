# kopp1921no712: Viktor Kopp to Georgy Chicherin, Berlin to Moscow, 29 July 1921: SWET Radiogram Nr 712 on departure with Neumann (Oskar von Niedermayer), German consortium and Schlesinger travel schedule, film crew from Stettin to Petrograd, and stalled Petrograd provisioning talks (CAW-WBH I.301.8.660/1 pp. 128-129, catalogue 11246)

Status: no write-up (one of the SWET radiograms; see targets/swet1921). Read in part (updated 29 Dec 2026 on issue #4946 from 73/100 = 73.0%: strict unbracketed cipher-word share `75 / 100 = 75.00%`; `docs/_replay.py --check` reproduces with `0.0%` unmarked differences, `417 / 438 = 95.2%` exact scored digit pairs, using Craig Vander Galien's unchanged frozen `targets/swet1921/key.tsv` table and novel `30`-column SWET Order `037` permutation `[21, 12, 3, 9, 18, 24, 26, 13, 27, 4, 16, 25, 1, 2, 10, 5, 7, 14, 17, 28, 8, 6, 15, 19, 0, 20, 23, 29, 11, 22]`).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## 1. Archival Witness and Historical Context

Recorded in `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.660 part 1, PDF pp. 128–129, Funkspruch Nr 712` (https://web.archive.org/web/20200703132533id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_1.pdf#page=128; archive scans not redistributed):

- **Clear heading / docket:** `Nr 368 Berlin w 200 30.7. 5h. | Tschitscherin Moskau funkspruch Nr 712 vom 29 Juli 1921 swet | [closing p. 129] stop Kopp ar | poz v msp - 31.7.21.`
- **Dual SWET decimal indicators:** early `2775779692 (037 / 892)`, late `3308283327 (892 / 037; terminal 33000 gives fill=3; 1 dropped group between 00075 and 00100 masked before raw index 90)` (`892` payload digits = `446` digit pairs, terminal zero fill `3`).

Berlin-to-Moscow SWET Radiogram Nr 712 of 29 July 1921 from Viktor Kopp to Georgy Chicherin (CAW-WBH I.301.8.660/1 pp. 128–129, catalogue 11246 — direct 8-day sequel to Nr 681): announces that Kopp and Oskar von Niedermayer ('Neumann') leave Berlin for Moscow via Riga on 30 July, followed on 6–10 August by German consortium delegates with semi-official envoy Moritz Schlesinger and a three-man film team (Franz Bartels, Alfred Zawadzki, Walter Wienert) sailing from Stettin to Petrograd; protests that Moscow's silence on Report No. 8 has stalled Petrograd food-provisioning negotiations.

### Deciphered Text (`reading.md`)

> Сообщаю программу рабо[т.] В субботу тридцатого июля выезжаю с "Не[и]маном" в Москву через Ригу. Межд[у] шестым и де[ся]тым авг[у]ста предполо[житель]н от"езд [п]редставителеи концерна [в] сопрово[ж]дени[и] официо[з]ного представителя гермпра по всеи вероят[но]сти "[Ш]лезингера". Око[ло] того же времени выедут из Ште[т]тина в Петроград "[Ф]ранц Бартельс" зпт "А[ль]фред Завадскии" и "Вальтер Винерт" с ки[но]апп[а]рат[а]ми киноматериалами для работы по изго[то]влению фильм как ето было [у]словлено [на]ми с "Неиманом" абзац. Ввиду непо[л]учения [от] вас каких либо положительных сведении по сущест[ву] моего доклада нр восемь переговоры о снабжении Петрограда остановились на мертвои точке [.] Краине изумлен таким отно[ш]ением к вопросу спешность которого вами так настоятельно подчерки[ва]лась. "Копп"

### English Translation (`translation.md`)

> Reporting the work program. On Saturday 30 July I am departing with 'Neumann' [Oskar von Niedermayer] for Moscow via Riga. Between 6 and 10 August the departure of the consortium's representatives is tentatively scheduled, accompanied by a semi-official representative of the German government, in all likelihood 'Schlesinger' [Moritz Schlesinger]. Around the same time, 'Franz Bartels', 'Alfred Zawadzki', and 'Walter Wienert' will depart from Stettin for Petrograd with motion-picture cameras and film stock to work on producing films, as agreed by us with 'Neumann'. Paragraph. Having received no positive information from you on the substance of my Report No. 8, negotiations on provisioning Petrograd have stalled at a dead stop. I am extremely astonished at such an attitude toward a matter whose urgency you so insistently emphasized. 'Kopp'

## 2. Cryptographic Parameters, Framing Repair, and Quantitative Controls

- **Cipher system:** Soviet NKID `SWET` 2-digit substitution (`targets/swet1921/key.tsv`, SHA-256 `7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`, zero cells modified) superenciphered by novel `30`-column SWET Order `037` permutation `[21, 12, 3, 9, 18, 24, 26, 13, 27, 4, 16, 25, 1, 2, 10, 5, 7, 14, 17, 28, 8, 6, 15, 19, 0, 20, 23, 29, 11, 22]`.
- **Block 3 lost-group repair in `key.json` (`transcription.txt` unchanged):** Block 3 (`00075..00100`, raw `78..101`) holds `24` body groups (`1` lost group). Shifting `insert_masked_group_before_raw_indices` from `[89]` to `[90]` (after `59141`, before `27447`) aligns all five digits of `59141` with the required first digits of `58 = ва` (`подчерки[ва]лась`, where the second digit is `7`, giving `57 = мо`), `93 = п` (`программу`), `14 = т` (`субботу`), `40 = е` (`выезжаю`), and `12 = с` (`Москву`), making four words exact while shifting the lost-group mask onto `межд[у]`, `авг[у]ста`, `[п]редставителеи`, `[в]`, and `официо[з]ного` (net `+2` exact words, `73 -> 75`, as `авг[у]ста` and `[в]` lose their coincidental digits from `59141`). Exhaustive sweep over all 25 slots in Block 3 (`raw 78..102`): best is **`raw 90`** (`75 / 100` `docs/_replay.py` exact words, `417 / 438` units, `312.40` Russian lexicon+4-gram segmentation score, `-2.9989` disjoint RU 3-gram mean log-prob); next best is **`raw 91`** on both language models (`73 / 100` exact words, `414 / 438` units, `308.60` lexicon+4-gram, `-3.0114` RU 3-gram) and prior **`raw 89`** on exact units (`73 / 100` exact words, `415 / 438` units, `305.00` lexicon+4-gram, `-3.0373` RU 3-gram).
- **5,000-trial statistical controls (`control.py`, disjoint Russian Cyrillic 3-gram corpus from non-SWET `targets/*/NOTES.md`, 955 words / 5,380 chars):**
  1. 96-cell table-permutation control (5,000 trials): `z = 9.79`, `0 / 5000` exceedances.
  2. `30`-column transposition permutation control (5,000 trials): `z = 13.82`, `0 / 5000` exceedances.
  3. `892`-digit payload stream permutation control (5,000 trials): `z = 13.47`, `0 / 5000` exceedances.

## Transcription doubts

- `51863`, `55317`, `61451`, `36751`, `08984` (pp. 128–129 of I_301_8_660_1.pdf) - read: `51863`, `55317`, `61451`, `36751`, `08984`; checked: image, decode; 4521x5990 renders distinguish clerk Wierzcholski's crossed `7` from uncrossed `1` and `4`, resolving five 1-pass misreads.
- `6523` (p. 129, raw index 149) and `009913` (p. 128, raw index 74) - read: `?6523` and `09913`; checked: image, decode; the handwritten log drops the leading digit of `6523` (aligned with `?` to preserve downstream column phase) and writes a stray leading `0` on `009913`.
- Missing group between `00075` and `00100` (p. 128, raw index 90, before `27447`) - read: `?????` (masked missing group repair in `key.json`); checked: image, decode; only 24 groups stand between counters `00075` and `00100` (instead of 25), and masking before raw index 90 (shifted from 89 on 29 Dec 2026) restores exact *программу*, *субботу*, *выезжаю*, and *Москву* while preserving full Order `037` alignment across the sheet.

## Remaining gaps

- 25 bracketed word(s) affected by 1 dropped group between `00075` and `00100`, 1 four-digit group `?6523`, and scattered handwritten single-digit slips - blocker: illegible; single-witness Polish handwritten intercept log (CAW-WBH I.301.8.660/1 pp. 128–129) with no parallel NARA or Moscow copy located.

## Escalation

- [x] siblings: checked neighbouring CAW-WBH I.301.8.660 volumes, NARA M316 roll 44, and held-out `#9023` (`kopp1921no637`, which independently confirms the exact same 30-column Order `037` with zero free parameters); no duplicate intercept of Nr 712 found.
- [x] clear-pages: inspected pp. 128–129 of `I_301_8_660_1.pdf`; only clear radio header/footer (`Nr 368 Berlin ... funkspruch Nr 712 vom 29 Juli 1921 swet ... stop Kopp ar`) appears, no contemporary decipherment.
- [x] known-keys: verified unchanged frozen `targets/swet1921/key.tsv` and checked all published SWET orders before recovering novel 30-column Order `037`.
- [x] print: checked *Dokumenty vneshnei politiki SSSR* vol. IV and David Oranchak's SWET table (where `#11246` is explicitly marked `not read`); no prior solution exists.
- [x] key-rebuild: recovered full 30-column Order `037` from `#11246` ciphertext alone and confirmed all 30 columns blindly on held-out `#9023` (`kopp1921no637`, `z > 20`).
- [x] retry: re-examined every doubtful digit in 4521x5990 crops of pp. 128–129; remaining bracketed letters stem from the missing group, 4-digit group, and verbatim handwritten reception slips.

## License and Attribution

- Contributed by **Sergio Madrigal Bermúdez** (`smadrigalb`, https://github.com/smadrigalb), with AI assistance (Antigravity / Gemini), using Craig Vander Galien's frozen `targets/swet1921/key.tsv` table; Block 3 framing correction (raw `89` -> `90`, 29 Dec 2026, issue `#4946`) by `vandergalien` (AI-assisted).
- Text, transcription, reading, and translation: **CC BY 4.0**. Verification scripts (`replay.py`, `control.py`): **MIT**.
