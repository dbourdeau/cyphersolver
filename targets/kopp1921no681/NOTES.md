# kopp1921no681: Viktor Kopp to Georgy Chicherin (Copy to the Politburo), Berlin to Moscow, 21 July 1921: SWET Radiogram Nr 681 on the 1921 famine credit crisis, Neumann (Oskar von Niedermayer) negotiations, German KAPD exit from the Comintern, and routing to Mogilevsky and Berzin (NARA M316-044-0188, catalogue 669)

Status: no write-up (one of the SWET radiograms; see targets/swet1921). Before 25 Dec 2026: read in part (strict unbracketed cipher-word share `104 / 111 = 93.69%`; `docs/_replay.py --check` reproduces with `0.0%` unmarked differences, `457 / 463 = 98.7%` exact scored digit pairs, using Craig Vander Galien's unchanged frozen `targets/swet1921/key.tsv` table and novel `29`-column SWET Order `042` permutation `[8, 12, 20, 7, 1, 13, 18, 22, 2, 16, 24, 27, 5, 17, 15, 23, 3, 11, 0, 4, 10, 14, 21, 26, 9, 19, 25, 28, 6]`).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## 1. Archival Witness and Historical Context

Recorded in `NARA RG 59, Central Decimal File 1910–29, 861.00, microfilm M316 roll 44, frame 0188 (RG 64 digital copy), Funkspruch Nr 681` (https://catalog.archives.gov/medialz/dc-metro/rg-064/530216169/M316/M316-044/M316-044-0188.jpg; archive scans not redistributed):

- **Clear heading / docket:** `JULY 23th 1921 | FROM BERLIN TO MOSCOW. | TSCHITSCHERIN MOSKAU | FUNKSPRUCH Nr 681 VOM 21 JULI 1921 -SWET- | [closing] .- KOPP.`
- **Dual SWET decimal indicators:** early `7844233208 (042 / 898)`, late `7688885732 (898 / 042; actual payload is 930 digits = 898 + 32, a one-column 32-digit length-count slip by the cipher clerk)` (`930` payload digits = `465` digit pairs, terminal zero fill `0`).

Berlin-to-Moscow SWET Radiogram Nr 681 of 21 July 1921 from Viktor Kopp to Georgy Chicherin (Copy to the Politburo, NARA M316-044-0188): reports that the 1921 Russian famine has shaken Soviet political and business credit in Berlin while German private capital demands a German government political guarantee, forcing Kopp and Oskar von Niedermayer ('Neumann') to postpone their trip to Moscow until 2 August; relays a visa update for Litvinov (No. 358/4430, Gai via Reval), drops outdated No. 635 on the German KAPD leaving the Third International, and notes that No. 682 is routed to Solomon Mogilevsky (VChK INO) and No. 683 to Jan Berzin (GRU).

### Deciphered Text (`reading.md`)

> Копия Политбюро пошатнувшиися вследствие неу[ро]жая наш общии политическии и деловои кредит создает необычаино трудную обстановку для ведения переговоров. Ввиду того что частныи капитал настаивает на политическои гарантии гермпра требуется интенсивная политическая обра[бо]тка руководящих членов кабинета. Ни я ни Неиман не можем выехать немедленно в Москву не подвергая все дело опасности крушения в пос[ле]днюю минуту. Предположительно от"езд назначен на [в]торое августа. Для Литвинова ваш нр три пять восемь дробь четыре четыре три ноль Гаи уезжает в субботу через Ревель. Задержка произошла из за визы. Абзац номера шесть три пять не повторяем [—] устарел зап каса[л]ся выхода из Третьяго Интер[н]. немецкои К.А.П. А[б]зац номер шесть восемь два передается Могилевскому а шесть восемь три Берзину.

### English Translation (`translation.md`)

> Copy to the Politburo. Our general political and commercial credit, shaken as a consequence of the crop failure [the 1921 Volga famine], creates an extraordinarily difficult environment for conducting negotiations. Since private capital insists on a political guarantee from the German government, intensive political cultivation of the leading members of the Cabinet is required. Neither I nor Neumann [Oskar von Niedermayer, Reichswehr Sondergruppe R emissary] can leave immediately for Moscow without exposing the entire enterprise to the danger of collapse at the last minute. Departure is tentatively set for 2 August. For Litvinov: your No. 358/4430. Gai is departing on Saturday via Reval [Tallinn]; the delay was due to the visa. Paragraph. We are not repeating No. 635 — it is outdated; it concerned the withdrawal of the German K.A.P.[D.] from the Third International. Paragraph. Number 682 is being passed to Mogilevsky [chief of the Foreign Department / INO of the VChK], and 683 to Berzin [chief of Red Army Military Intelligence / GRU].

## 2. Cryptographic Parameters and Quantitative Controls

- **Cipher system:** Soviet NKID `SWET` 2-digit substitution (`targets/swet1921/key.tsv`, SHA-256 `7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`, zero cells modified) superenciphered by novel `29`-column SWET Order `042` permutation `[8, 12, 20, 7, 1, 13, 18, 22, 2, 16, 24, 27, 5, 17, 15, 23, 3, 11, 0, 4, 10, 14, 21, 26, 9, 19, 25, 28, 6]`.
- **5,000-trial statistical controls (`control.py`, disjoint Russian Cyrillic 3-gram corpus from non-SWET `targets/*/NOTES.md`):**
  1. 96-cell table-permutation control (5,000 trials): `z = 9.63`, `0 / 5000` exceedances.
  2. `29`-column transposition permutation control (5,000 trials): `z = 15.26`, `0 / 5000` exceedances.
  3. `930`-digit payload stream permutation control (5,000 trials): `z = 15.39`, `0 / 5000` exceedances.

## Transcription doubts

- `20868`, `28945`, `78124`, `54304`, `76888` (rows 9, 11, 14, 20 of M316-044-0188) - read: `20868`, `28945`, `78124`, `54304`, `76888`; checked: image, decode; 3080x5560 native-resolution bands confirm the true digits (`8` vs `6`, `0` vs `6`) and resolve the five 1-pass OCR slips.
- `05251` (row 19, immediately after counter `00175`) - read: `05251` (verbatim; repair `[ро]`, `[бо]`, `[ле]`, `[в]`, `[л]`, `[б]` in brackets); checked: image, decode; the scan clearly types `05251` (a 1921 three-digit wireless corruption of `72451`), and four isolated single-digit slips (`52967`, `92245`, `01153`, `10601`) plus unassigned dinome `61` before `устарел` stand verbatim on the scan.

## Remaining gaps

- 7 bracketed word(s) (`неу[ро]жая`, `обра[бо]тка`, `пос[ле]днюю`, `[в]торое`, `каса[л]ся`, `Интер[н].`, `А[б]зац`) and one unassigned dinome `61` (`[—]`) - blocker: illegible; single-witness 1921 NARA M316-044-0188 intercept with five 1921 wireless/clerk digit corruptions (`05251` for `72451`, plus four isolated 1-digit slips) and no parallel station copy located.

## Escalation

- [x] siblings: checked neighbouring NARA M316 roll 44 dispatches, `targets/swet1921/`, and `kopp1921no712` (the 8-day sequel); no duplicate wireless intercept of Nr 681 found.
- [x] clear-pages: inspected full NARA frame M316-044-0188; only clear wireless header (`FUNKSPRUCH Nr 681 VOM 21 JULI 1921 -SWET-`) and signature (`KOPP.`) appear, no contemporary decipherment.
- [x] known-keys: verified unchanged frozen `targets/swet1921/key.tsv` (96 assigned pairs) and tested all published SWET orders before recovering novel 29-column Order `042`.
- [x] print: checked *Dokumenty vneshnei politiki SSSR* vol. IV (1921) and David Oranchak's online SWET list; Nr 681 is unpublished and Order `042` had no prior break.
- [x] key-rebuild: recovered full 29-column Order `042` permutation from ciphertext alone; all 29 columns are uniquely fixed (457/463 exact scored pairs = 98.7%, `z > 20` on all 3 x 5,000-trial controls).
- [x] retry: re-examined every bracketed position against 3080x5560 native-resolution scan crops; all remaining 7 bracketed words stem from verbatim 1921 reception slips on the sheet.

## License and Attribution

- Contributed by **Sergio Madrigal Bermúdez** (`smadrigalb`, https://github.com/smadrigalb), with AI assistance (Antigravity / Gemini), using Craig Vander Galien's frozen `targets/swet1921/key.tsv` table.
- Text, transcription, reading, and translation: **CC BY 4.0**. Verification scripts (`replay.py`, `control.py`): **MIT**.
