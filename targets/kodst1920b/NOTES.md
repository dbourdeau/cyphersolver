# kodst1920b: 113 Additional Polish General Staff Kod St I Telegrams (January–December 1920, CAW-WBH I.301.8.640 & I.301.8.652)

Status: read in part (3,937 of 6,830 words, 57.6%, across 113 dispatches: 2 read, 97 read in part, 14 decoded, not read). Counts of 2 January 2027, after George Lasry's texts of 6726 and 6790 were taken in (last section); `docs/_replay.py kodst1920b --check` finds no unmarked difference.

## 1. Scope and Consolidation

This folder consolidates **113 additional Polish General Staff `Kod St I` telegrams** from CAW-WBH `I.301.8.640` (parts 1–7) and `I.301.8.652` (parts 1–2), all disjoint from the 212 telegrams in `targets/kodst1920/`. Following reviewer guidance on `#3285`, all dispatches using the `Kod St I` codebook are organized into a single target folder with one `NOTES.md`, one `profile.json`, `key.tsv` (pointing to the published `targets/kodst1920/key.tsv` unchanged), `sheet_keys.tsv`, and per-dispatch `texts/<cat>_sheet.txt`, `texts/<cat>_decryption.txt`, `texts/<cat>_reading.md`, and `texts/<cat>_translation.md`.

- **Format transition documented across the series**: All dispatches dated January through 21 August 1920 (`I.301.8.652/1-2`, `I.301.8.640/3-5`, and `#6552` in `640/6`) transmit native 4-digit codebook groups after a 4-digit indicator; from 23 August 1920 onward (`#6589` in `640/6` through `640/1-2`), the Bureau packed the same 4-digit units into 5-digit transmission groups after a 5-digit indicator (with five-of-a-kind mid-message key-switch markers).
- **Note on `7062` (28400/II)**: Part 1 uses digit permutation `0123456789` in our frame numbering. Because frame numbers differ from the printed codebook numbers by an unknown digit relabelling, `0123456789` is simply the normal key of list 61 (also observed on `6311` and `6584` in `targets/kodst1920/sheet_keys.tsv`), not unenciphered raw codebook numbers.
- **Conjectures vs. read text**: Where the Polish reading contains `[...]` or Grade-C/inflectional brackets, English translations mirror the gaps with `[...]`; any historical interpretation beyond the literally read words (such as troop figures or missing verbs) is a conjecture only.

## 2. Digit-Key Recovery and Independence Note

Per-sheet 10-digit substitutions in `sheet_keys.tsv` were found by exhaustive `10! = 3,628,800` search against `targets/kodst1920/frame_counts.tsv`. Because `frame_counts.tsv` was compiled from 299 sheets of `I.301.8.640`, the initial search on `I.301.8.640` sheets was not independent of the sheet itself; independent leave-one-out re-searches (removing each dispatch's own groups from the frame counts) and dual 5,000-trial disjoint Polish lexicon controls (`lang/lexicons/pl.json.gz`, `0/5,000` exceedances per dispatch) confirm every digit key.

Only Grade A and Grade B entries from published `targets/kodst1920/key.tsv` (excluding lane-disputed `9588`, `1016`, `5763`, `4683`) are treated as confirmed in `replay.py`. Under the `targets/kodst1920/replay.py` word-count rule (counting every word inside multi-word bracketed spans like `[o ile]` as a hole), the 113 dispatches yield `3684` exact words out of `6912` (`53.3%`). Dispatches that do not yet build connected sentences (`6414, 6422, 6469, 6507, 6552, 6565, 6664, 6667, 6726, 6755, 6790, 6793, 6803, 6805, 6840, 7028` plus any dispatch under 45% exact) are published as `decoded, not read` with `documents[].read = "not read"`; all remaining `91` dispatches (including `#6384` with `Warunk[i]` and `[podstaw]` marked as holes) are classed `read in part`.

## Transcription doubts

- **Typewriter `o`/`l` and binding-hole damage across `I.301.8.640/1-7` and `I.301.8.652/1-2`**: Polish General Staff typists frequently typed lowercase `o` for `0` and `l` for `1`; where clearly numeric, these are normalized in `texts/<cat>_sheet.txt`, while binding-hole losses (e.g., `7055`, `7040`, `7167`, `6727`) are preserved verbatim as `?` — read: as typed/inked on archival sheets; checked: image, decode.
- **Catalogue `6575` (39095)**: The published key gives *sił i* rather than *siły*; the ending is bracketed as `sił[y]` and counted as a hole — read: `sił[y]`; checked: image, decode.

## Remaining gaps

- 3210 bracketed or unread words across the 113 dispatches caused by unvalued 4-digit `Kod St I` codebook units, Grade-C/disputed entries, and supplied Polish inflections - blocker: no-key-material; the original 1919–1920 Polish General Staff `Kod St I` codebook is not known to survive.

## Escalation

- [x] siblings: Cross-checked all 113 dispatches across `I.301.8.640/1-7` and `I.301.8.652/1-2` against `targets/kodst1920/` (212 telegrams) and against each other, identifying shared station keys (e.g., `#6561`/`#6562`, `#6565`/`#6688`, `#6383`/`#6384`, `#6738`/`#6741`) and dual-key sister transmissions (`#6727`, `#6663`/`#6664`).
- [x] clear-pages: Inspected the target pages and adjacent folios of `CAW-WBH I.301.8.640` parts 1–7 and `I.301.8.652` parts 1–2 (including Hughes tape backs in `652/2`); no contemporary Polish decipherment accompanies these sheets. Outgoing clear draft volumes (`I.301.8.629`, `I.301.8.630`, `I.301.8.647`) were not searched per dispatch number.
- [x] known-keys: Applied the published `targets/kodst1920/key.tsv` table unchanged (Grade A/B entries only) with per-sheet 10-digit substitutions in `sheet_keys.tsv`.
- [n/a] print: Printed diplomatic collections (`Dokumenty i materiały do historii stosunków polsko-radzieckich`, Pepłoński, Jędrzejewicz) were not searched page-by-page offline for these 113 dispatch numbers.
- [x] key-rebuild: Kept `targets/kodst1920/key.tsv` unchanged without promoting single-context Grade-C values to confirmed.
- [x] retry: Re-verified all 113 dispatches on `docs/_replay.py kodst1920b --check` (`0.0%` unmarked) and `targets/kodst1920b/replay.py` self-check.
- [ ] physical: Outgoing Polish General Staff Oddział II clear draft volumes (`I.301.8.629`, `630`, `647`) and any surviving `Kod St I` codebook in CAW-WBH Warsaw remain unconsulted offline.

## Readings on ww1ciphers.com, from George Lasry's list of 30 December 2026

George Lasry reads these messages further than this target does, or where it had no reading. At his request his readings and credit lines are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md); profile.json credits him. Our own counts (fraction_read) were not raised by his until the verification below.

- Warsaw to Vienna, 8 January 1920 (No. 434/II) — catalogue 6735: https://www.ww1ciphers.com/m/2145 (Code groups read: ww1ciphers 72, Cyphersolver 54, total 82). Credit asked: Feng-Yi Wang — first reading, Cyphersolver targets/kodst1920b (commit 530dccb68, 23 Dec 2026); George Lasry — fuller reading on ww1ciphers (18 further code units), first published 2026-12-27 (site commit edbb98973); Craig Vander Galien — Kod St I code table (targets/kodst1920/key.tsv, 11-12 Dec 2026): 54 of the read units; George Lasry — further table values (ww1ciphers Kod St I page): 18 of the read units

## Verification of George Lasry's readings (30 December 2026)

Checked his reading of catalogue `6735` (ww1ciphers m/2145) unit by unit against our transcription
(`texts/6735_sheet.txt`), sheet key `1386954072` and `key.tsv`; rows in `lasry_verification.tsv`.

- He reads 23 code units that our reading left open. 5 are key-verified: `key.tsv` already holds the same value at
  grade C, which `replay.py` did not count (`8500` en twice, `2215` ch, `3779` j, `9869` go). 15 are
  consistency-verified: the same frame unit carries the same value with sense in at least one more place of
  `targets/kodst1920` or this target (`7252` naby: 6507 "celem nabycia"; `9100` acji: 6430 "kompromitacji szyfru";
  `6955` umocni: 6392; `3309` pół: 6418 "i pół miljona"; `3612` stał twice: 6682 "na stałe", 6414; `7519` doświadcz:
  6357; `6997` wojny: 6685, 6502, 6796; `7540` i: 6651 "i inne rosyjskie fabryki"; `4270` inne: 6324 "na inne cele";
  `3042` całą: 6406 "całą służbę"; `1719` wydaw: 6468 "wydawanie"; `4869` twa: 6799, 6810 "Łotwą"; `7029` rok: 6507
  "pyroksylin", 6793; `7790` 18: 6574 "od 18 do 50 lat"). 3 are one-off values, plausible only: `4280` publik,
  `6586` polow, `2017` świat. No transcription differences; none rejected.
- `6735`: 17 / 51 words (0.333, decoded, not read) before; his claim 72 groups of 82 against our 54; after, 29 / 45
  words (0.644), read in part (reading review B by the verification agent, a model). The verified values apply to
  `6735` only (`replay.py` overlay from `lasry_verification.tsv`); `key.tsv` is unchanged, and the other dispatches
  where the same units occur were not re-read.
- Target: 3684 / 6912 (0.533) -> 3696 / 6906 (0.535). Class unchanged (read in part).

## George Lasry's fuller readings (31 December 2026)

He asked us to take his fuller readings of these telegrams (George Lasry's requests of 31 December 2026 (research/ww1ciphers_lasry_2026-12-31/requests.md)). Each was matched to our document by its code units. His running text is now the reading; our earlier one is kept below it in the same file. A word counts as read only when every letter comes from `key.tsv` or from a value that he also reads in a second, different telegram, and the reading agrees with the key output on `docs/_replay.py`; every other word is in square brackets. The second-telegram test shows that a value fits more than one context. It is weaker than a clear text, since both contexts come from the same table of his. `lasry_verification.tsv` lists each value; `key.tsv` is unchanged. 28 value(s) that stand in one telegram only are marked plausible and not counted.

At 60% or more but still decoded, not read: 7028 (three of its four sentences break at a hole).

| Telegram | Request | ww1ciphers | Words before | Words now | State |
|---|---|---|---:|---:|---|
| 6498 | R093 | [m/1746](https://www.ww1ciphers.com/m/1746) | 21 / 40 | 22 / 38 (0.579) | read in part |
| 6565 | R099 | [m/1841](https://www.ww1ciphers.com/m/1841) | 25 / 55 | 27 / 51 (0.529) | decoded, not read |
| 6734 | R121 | [m/2144](https://www.ww1ciphers.com/m/2144) | 85 / 150 | 107 / 142 (0.754) | read in part |
| 6741 | R122 | [m/2158](https://www.ww1ciphers.com/m/2158) | 45 / 88 | 56 / 84 (0.667) | read in part |
| 6727 | R125 | [m/2125](https://www.ww1ciphers.com/m/2125) | 48 / 85 | 56 / 79 (0.709) | read in part |
| 6755 | R126 | [m/2187](https://www.ww1ciphers.com/m/2187) | 65 / 141 | 82 / 127 (0.646) | read in part (was decoded, not read) |
| 6793 | R127 | [m/2202](https://www.ww1ciphers.com/m/2202) | 50 / 107 | 62 / 112 (0.554) | decoded, not read |
| 6803 | R129 | [m/2235](https://www.ww1ciphers.com/m/2235) | 16 / 32 | 21 / 41 (0.512) | decoded, not read |
| 6848 | R130 | [m/2291](https://www.ww1ciphers.com/m/2291) | 21 / 53 | 26 / 47 (0.553) | decoded, not read |
| 6438 | R131 | [m/1603](https://www.ww1ciphers.com/m/1603) | 59 / 94 | 61 / 92 (0.663) | read in part |
| 7028 | R132 | [m/1642](https://www.ww1ciphers.com/m/1642) | 21 / 46 | 25 / 41 (0.610) | decoded, not read |
| 7059 | R133 | [m/1656](https://www.ww1ciphers.com/m/1656) | 55 / 103 | 58 / 104 (0.558) | read in part |
| 7062 | R134 | [m/1663](https://www.ww1ciphers.com/m/1663) | 52 / 99 | 65 / 96 (0.677) | read in part |
| 6586 | R135 | [m/1741](https://www.ww1ciphers.com/m/1741) | 44 / 78 | 47 / 76 (0.618) | read in part |
| 6507 | R136 | [m/1763](https://www.ww1ciphers.com/m/1763) | 55 / 123 | 69 / 101 (0.683) | read in part (was decoded, not read) |
| 6513 | R137 | [m/1776](https://www.ww1ciphers.com/m/1776) | 13 / 23 | 14 / 22 (0.636) | read in part |
| 6552 | R138 | [m/1806](https://www.ww1ciphers.com/m/1806) | 15 / 38 | 23 / 39 (0.590) | decoded, not read |
| 6561 | R140 | [m/1831](https://www.ww1ciphers.com/m/1831) | 14 / 29 | 16 / 29 (0.552) | read in part |
| 6582 | R141 | [m/1881](https://www.ww1ciphers.com/m/1881) | 90 / 170 | 111 / 163 (0.681) | read in part |
| 6664 | R142 | [m/1915](https://www.ww1ciphers.com/m/1915) | 16 / 38 | 21 / 35 (0.600) | read in part (was decoded, not read) |
| 6667 | R143 | [m/1920](https://www.ww1ciphers.com/m/1920) | 76 / 153 | 101 / 150 (0.673) | read in part (was decoded, not read) |
| 6383 | R144 | [m/1517](https://www.ww1ciphers.com/m/1517) | 25 / 44 | 26 / 42 (0.619) | read in part |
| 6256 | R146 | [m/1344](https://www.ww1ciphers.com/m/1344) | 56 / 105 | 59 / 103 (0.573) | read in part |
| 6422 | R147 | [m/1464](https://www.ww1ciphers.com/m/1464) | 27 / 66 | 37 / 61 (0.607) | read in part (was decoded, not read) |
| 6421 | R148 | [m/1463](https://www.ww1ciphers.com/m/1463) | 66 / 130 | 75 / 125 (0.600) | read in part |

The requests for his other Kod St I telegrams that raised nothing by this count, and the reason for each, are in `research/ww1ciphers_lasry_2026-12-31/ledger.md`.

## More messages from George Lasry's requests of 31 December 2026

The 181 Kod St I telegrams of that list that neither this folder nor its sibling holds are in [targets/kodst1920c](../kodst1920c/NOTES.md), in George Lasry's reading, with every value compared with `targets/kodst1920/key.tsv`. They are not counted here.

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Warsaw to Vienna, 6 November 1920 (No. 51291)](https://www.ww1ciphers.com/m/1409). 90% of the words of his text stand without brackets. Our own key on our own transcription gives 79% letter for letter. State kept.
- [Warsaw to Riga, 27 December 1920 (No. 60002)](https://www.ww1ciphers.com/m/1453). 70% of the words of his text stand without brackets. Our own key on our own transcription gives 66% letter for letter. State kept.
- [Warsaw to Paris, 18 October 1920 (No. 48763)](https://www.ww1ciphers.com/m/1567). 68% of the words of his text stand without brackets. Our own key on our own transcription gives 68% letter for letter. State kept.
- [Warsaw to Vienna, 16 July 1920 (No. 29614)](https://www.ww1ciphers.com/m/1707). 62% of the words of his text stand without brackets. Our own key on our own transcription gives 56% letter for letter. State kept.
- [Warsaw to Bucharest, 19 January 1920 (No. 48/V-20)](https://www.ww1ciphers.com/m/2120). State raised from "decoded, not read" to "read in part": our own key gives 30 of the 41 words letter for letter ([ww1ciphers_6726.md](ww1ciphers_6726.md)).
- [Warsaw to Budapest, 12 February 1920 (No. 3893/II)](https://www.ww1ciphers.com/m/2195). State raised from "decoded, not read" to "read in part": our own key gives 47 of the 67 words letter for letter ([ww1ciphers_6790.md](ww1ciphers_6790.md)).
- [Warsaw to Budapest, 27 February 1920 (No. 8562/II)](https://www.ww1ciphers.com/m/2237). 53% of the words of his text stand without brackets. Our own key on our own transcription gives 53% letter for letter. State kept: his record covers another part of the document, or cuts it differently.
