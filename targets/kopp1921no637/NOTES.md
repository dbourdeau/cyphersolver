# kopp1921no637: Viktor Kopp to Georgy Chicherin, Berlin to Moscow, 12 July 1921: SWET Radiogram Nr 637 (Stomonyakov to Lezhava on coke / ARCOS, Nr 636 routed to Berzin, and report of Boris Savinkov's headquarters moving to Kovno) (CAW-WBH I.301.8.660/3 p. 49, catalogue 9023)

Status: no write-up (one of the SWET radiograms; see targets/swet1921). Before 25 Dec 2026: read in part (strict unbracketed cipher-word share `58 / 74 = 78.38%`; `docs/_replay.py --check` reproduces with `0.0%` unmarked differences, `306 / 323 = 94.7%` exact scored digit pairs, using Craig Vander Galien's unchanged frozen `targets/swet1921/key.tsv` table and novel `30`-column SWET Order `037` permutation `[21, 12, 3, 9, 18, 24, 26, 13, 27, 4, 16, 25, 1, 2, 10, 5, 7, 14, 17, 28, 8, 6, 15, 19, 0, 20, 23, 29, 11, 22]`).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## 1. Archival Witness and Historical Context

Recorded in `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.660 part 3, PDF p. 49 (lower dispatch), Funkspruch Nr 637` (https://web.archive.org/web/20200703190748id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_3.pdf#page=49; archive scans not redistributed):

- **Clear heading / docket:** `nr 124 Berlin w 151 13/7 -tschitscherin moskau-funkspruch nummer 637 vom 12 juli 1921 swet | [closing] Kopp`
- **Dual SWET decimal indicators:** early `7559724446 (337 [1-digit slip for 037] / 646)`, late `5893627757 (646 / 037; terminal 10000 gives fill=4; duplicate typed group 57333 before 56333 at raw index 101 dropped)` (`646` payload digits = `323` digit pairs, terminal zero fill `4`).

Berlin-to-Moscow SWET Radiogram Nr 637 of 12 July 1921 from Viktor Kopp to Georgy Chicherin (CAW-WBH I.301.8.660/3 p. 49, catalogue 9023 — blind zero-free-parameter confirmation of novel 30-column Order 037 recovered on #11246): relays Stomonyakov's trade message to Lezhava on urgent coke procurement via ARCOS in London, notes that No. 636 is routed to Jan Berzin (GRU), and warns Chicherin of unverified intelligence that Boris Savinkov's headquarters is relocating to Kaunas (Kovno).

### Deciphered Text (`reading.md`)

> Для "Лежавы" "Стомонякову". Ваша от шестого [и]юля номер два четыре ш[е]сть один дроб[ь] четыре но[ль] во[се]мь девять. Приняты сро[ч]ные меры. Получи[ть] [в] Германии " надежды мало запятая запросили "Аркос". Телеграфируите какои кокс для каких целеи требуется. Один два июля. Номер [д]ва ноль три дробь а. "[Шварц]". Абзац. Номер шесть три шесть передается "Берзину". Абзац Чичер[и]ну. По н[е]проверенным пока сведениям штабквартира Савинкова переносится в Ковно. Прошу прин[я]ть [с]рочные м[е]ры для проверки етого слуха [че]рез наше литпредставительство.

### English Translation (`translation.md`)

> For 'Lezhava' [from] 'Stomonyakov': Your dispatch of 6 July No. 2461/4089. Urgent measures have been taken. There is little hope of obtaining [it] in Germany, comma, we have inquired with 'ARCOS' [London]. Telegraph what kind of coke is required and for what purposes. 12 July. No. 203/a. ['Schwartz'?]. Paragraph. Number 636 is being passed to 'Berzin' [Jan Berzin, GRU]. Paragraph. To Chicherin: According to as yet unverified reports, Boris Savinkov's headquarters is being relocated to Kovno [Kaunas, Lithuania]. Please take urgent measures to verify this rumor through our mission in Lithuania.

## 2. Cryptographic Parameters and Quantitative Controls

- **Cipher system:** Soviet NKID `SWET` 2-digit substitution (`targets/swet1921/key.tsv`, SHA-256 `7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`, zero cells modified) superenciphered by novel `30`-column SWET Order `037` permutation `[21, 12, 3, 9, 18, 24, 26, 13, 27, 4, 16, 25, 1, 2, 10, 5, 7, 14, 17, 28, 8, 6, 15, 19, 0, 20, 23, 29, 11, 22]`.
- **5,000-trial statistical controls (`control.py`, disjoint Russian Cyrillic 3-gram corpus from non-SWET `targets/*/NOTES.md`):**
  1. 96-cell table-permutation control (5,000 trials): `z = 9.10`, `0 / 5000` exceedances.
  2. `30`-column transposition permutation control (5,000 trials): `z = 13.83`, `0 / 5000` exceedances.
  3. `646`-digit payload stream permutation control (5,000 trials): `z = 13.53`, `0 / 5000` exceedances.

## Transcription doubts

- `58095`, `03257`, `09273`, `26240`, `03205` (p. 49 of I_301_8_660_3.pdf) - read: `58095`, `03257`, `09273`, `26240`, `03205`; checked: image, decode; 4167x6584 crops of the faint purple-ribbon typescript confirm each digit against neighbouring strokes and restore clean Russian words under blind Order `037`.
- `57333` before `56333` (p. 49, raw index 101) - read: mistyped duplicate dropped before `56333`; checked: image, decode; 26 groups appear between counters `00075` and `00100` (instead of 25), and dropping `57333` restores exact 25-group spacing and continuous Russian across the entire dispatch.
- `74 26 03 04 84` (`шзарся"`, closing signature of Stomonyakov trade subsection) - read: `[Шварц]` (tentative); checked: image, decode; digits stand clearly on the typescript and yield literal `шзарся"` (likely a 2-digit slip on a Berlin trade official's surname).

## Remaining gaps

- 16 bracketed word(s) affected by isolated 1921 wireless/typing single-digit slips (including `шзарся"` glossed `[Шварц]`) - blocker: illegible; single-witness faint purple-ribbon Polish typescript intercept (CAW-WBH I.301.8.660/3 p. 49) with no parallel copy located.

## Escalation

- [x] siblings: checked neighbouring CAW-WBH I.301.8.660 dispatches and paired directly with `#11246` (`kopp1921no712`), from which novel 30-column Order `037` was recovered and applied blindly here with zero free parameters.
- [x] clear-pages: inspected full p. 49 of `I_301_8_660_3.pdf`; only clear radio header (`nr 124 Berlin w 151 13/7 ... funkspruch nummer 637 vom 12 juli 1921 swet`) and closing `Kopp` appear, no contemporary decipherment.
- [x] known-keys: applied unchanged frozen `targets/swet1921/key.tsv` and novel 30-column Order `037` recovered from `#11246` (`kopp1921no712`).
- [x] print: checked *Dokumenty vneshnei politiki SSSR* vol. IV and David Oranchak's SWET table (where `#9023` is explicitly marked `not read`); no prior solution exists.
- [n/a] key-rebuild: exact 30-column Order `037` from `#11246` was applied completely unchanged with zero refitting so `#9023` serves as a strict blind held-out confirmation.
- [x] retry: re-examined every doubtful digit in 4167x6584 crops of p. 49; all remaining 13 bracketed words reflect verbatim reception/typing slips on the single witness.

## License and Attribution

- Contributed by **Sergio Madrigal Bermúdez** (`smadrigalb`, https://github.com/smadrigalb), with AI assistance (Antigravity / Gemini), using Craig Vander Galien's frozen `targets/swet1921/key.tsv` table.
- Text, transcription, reading, and translation: **CC BY 4.0**. Verification scripts (`replay.py`, `control.py`): **MIT**.
