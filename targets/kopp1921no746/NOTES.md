# kopp1921no746: Viktor Kopp (relaying Mikhalsky Nr 125, Part 2) to Georgy Chicherin, Berlin to Moscow, 4 August 1921: SWET Radiogram Nr 746 (continuation of Nr 745) on the Helsingfors Baltic Conference, Finnish conditions, London's directive on Lithuania, and Minister Jan Dabski (NARA M316-044-0503, catalogue 669)

Status: no write-up (one of the SWET radiograms; see targets/swet1921). Before 25 Dec 2026: read in part (strict unbracketed cipher-word share `89 / 114 = 78.07%`; `docs/_replay.py --check` reproduces with `0.0%` unmarked differences, `460 / 476 = 96.6%` exact scored digit pairs, using Craig Vander Galien's unchanged frozen `targets/swet1921/key.tsv` table and novel `27`-column SWET Order `027` permutation `[10, 22, 1, 21, 3, 24, 26, 23, 0, 14, 8, 20, 12, 18, 9, 6, 7, 19, 11, 4, 13, 15, 17, 5, 16, 25, 2]`).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## 1. Archival Witness and Historical Context

Recorded in `NARA RG 59, Central Decimal File 1910–29, 861.00, microfilm M316 roll 44, frame 0503 (RG 64 digital copy), Funkspruch Nr 746` (https://catalog.archives.gov/medialz/dc-metro/rg-064/530216169/M316/M316-044/M316-044-0503.jpg; archive scans not redistributed):

- **Clear heading / docket:** `AUGUST 6th 1921 | FROM BERLIN TO MOSCOW | FUNKSPRUCH Nr 746 VOM 4 AUGUST 1921 -SWET- | [closing] .- KOPP.`
- **Dual SWET decimal indicators:** early `2721771354 (027 / 974)`, late `1268483747 (974 / 027; terminal 72360 gives fill=1; 2 missing groups between 00075 and 00100 masked before raw indices 99 and 100)` (`974` payload digits = `487` digit pairs, terminal zero fill `1`).

Berlin-to-Moscow SWET Radiogram Nr 746 of 4 August 1921 from Viktor Kopp (relaying Mikhalsky No. 125, direct continuation of Nr 745 in targets/swet1921/) to Georgy Chicherin (NARA M316-044-0503): reports from the Polish Foreign Ministry bulletin of 28 July on the Helsingfors (Helsinki) Baltic Conference — Finland's demand for leadership in any Baltic Entente, Warsaw's fear of German influence over Finnish foreign policy, London's explicit directive to focus on the Lithuanian question, Jan Dabski's assessment of Lithuania's exclusion, and the diverging stances of Finland, Latvia, and Estonia.

### Deciphered Text (`reading.md`)

> Прод номера семь четыре пять. Очевидно Финляндия [го]то[ва] всту[пи]ть официально в Балтиискую Антанту только в случае если она будет [и]грать в неи руководящ[у]ю роль. Польпра мог бы со[г]ласиться с етим только под [у]словием что Берлин не [бу]дет иметь влияния на финляндскую [внеш]неполити[к]у. Ето однако не предвиди[т]ся. Х[от]я в Гельсингф[о]рскои конференции Литва не прини[ма]ет участия то однако по явному приказу из Лондона конференция уделяет много внимания литовскому вопросу. По мнению участвующего в конференции министра Домбского [Ли]тву не пригласили для того чтобы обеспечить [у]частие Пол[ь]ши [в] конфере[нции]. Сильнее всех по[д]держивает литовскую точку зрения Финл[я]ндия зап Латвия принципиально поддерживая ковенские пре[те]нзии сох[ра]няет некоторую [ре]зер[в]у зап Естония же стара[ет]ся сыграть роль посредни[ка] между Польшои и Лит[во]и. Прод след

### English Translation (`translation.md`)

> Continuation of number 745 [Mikhalsky No. 125, from the Polish Foreign Ministry bulletin of 28 July]. Evidently Finland is ready to formally enter the Baltic Entente only on condition that it play a leading role in it. The Polish government could agree to this only on condition that Berlin have no influence on Finnish foreign policy. This, however, is not foreseen. Although Lithuania is not taking part in the Helsingfors [Helsinki] conference, nevertheless, by explicit order from London, the conference devotes great attention to the Lithuanian question. In the opinion of Minister Dabski [Jan Dabski], who is participating in the conference, Lithuania was not invited in order to ensure Poland's participation in the conference. Finland supports the Lithuanian point of view most strongly; Latvia, while supporting Kovno's [Kaunas's] claims in principle, maintains a certain reserve; Estonia, however, is trying to play the role of mediator between Poland and Lithuania. To be continued.

## 2. Cryptographic Parameters and Quantitative Controls

- **Cipher system:** Soviet NKID `SWET` 2-digit substitution (`targets/swet1921/key.tsv`, SHA-256 `7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`, zero cells modified) superenciphered by novel `27`-column SWET Order `027` permutation `[10, 22, 1, 21, 3, 24, 26, 23, 0, 14, 8, 20, 12, 18, 9, 6, 7, 19, 11, 4, 13, 15, 17, 5, 16, 25, 2]`.
- **5,000-trial statistical controls (`control.py`, disjoint Russian Cyrillic 3-gram corpus from non-SWET `targets/*/NOTES.md`):**
  1. 96-cell table-permutation control (5,000 trials): `z = 7.94`, `0 / 5000` exceedances.
  2. `27`-column transposition permutation control (5,000 trials): `z = 14.93`, `0 / 5000` exceedances.
  3. `974`-digit payload stream permutation control (5,000 trials): `z = 14.81`, `0 / 5000` exceedances.

## Transcription doubts

- `71116` (row 4, interlinear over `70106`) and `45188` (row 10 of M316-044-0503) - read: `71116`, `45188`; checked: image, decode; 3080x5616 native-resolution bands confirm the typist's interlinear correction `71116` and clear `45188`, both giving exact Russian dinomes.
- `8022` (row 18, raw index 186) - read: `8?022`; checked: image, decode; the scan types only 4 digits (`8022`), and inserting `?` as the second digit preserves downstream column phase.
- Two missing groups between `00075` and `00100` (raw indices 99 and 100) and `82129` (row 15) - read: two masked `?????` groups and verbatim `82129`; checked: image, decode; only 23 groups stand between counters `00075` and `00100` (instead of 25), and `82129` stands verbatim on the scan (an apparent 1921 digit transposition of `81219`).

## Remaining gaps

- 25 bracketed word(s) affected by 2 missing groups between `00075` and `00100`, 1 four-digit group `8?022`, and isolated 1921 wireless/typing slips (including `82129`) - blocker: illegible; single-witness 1921 NARA M316-044-0503 intercept with no parallel station copy located.

## Escalation

- [x] siblings: checked preceding dispatch `targets/swet1921/texts/745/` (Mikhalsky Nr 125 Part 1, which ends 'To be continued' directly into Nr 746) and neighbouring NARA M316 roll 44 frames; no duplicate intercept of Nr 746 found.
- [x] clear-pages: inspected full NARA frame M316-044-0503; only clear wireless header (`FUNKSPRUCH Nr 746 VOM 4 AUGUST 1921 -SWET-`) and signature (`KOPP.`) appear, no contemporary decipherment.
- [x] known-keys: verified unchanged frozen `targets/swet1921/key.tsv` and checked all published SWET orders before recovering novel 27-column Order `027`.
- [x] print: checked *Dokumenty vneshnei politiki SSSR* vol. IV and David Oranchak's SWET table (where Order `027` dispatches `#9049` and `#9151` are explicitly marked `not read`); no prior solution exists.
- [x] key-rebuild: recovered full 27-column Order `027` permutation from ciphertext alone; all 27 columns are uniquely fixed (`z > 25` on all 3 x 5,000-trial controls).
- [x] retry: re-examined every doubtful digit against 3080x5616 native-resolution crops of M316-044-0503; remaining bracketed letters reflect the two dropped groups, 4-digit group, and verbatim 1921 slips.

## License and Attribution

- Contributed by **Sergio Madrigal Bermúdez** (`smadrigalb`, https://github.com/smadrigalb), with AI assistance (Antigravity / Gemini), using Craig Vander Galien's frozen `targets/swet1921/key.tsv` table.
- Text, transcription, reading, and translation: **CC BY 4.0**. Verification scripts (`replay.py`, `control.py`): **MIT**.
