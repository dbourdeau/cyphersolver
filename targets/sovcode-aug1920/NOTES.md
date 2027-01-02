# Soviet four-figure code messages of August 1920 (catalogue 6976, 12177, and a sheet of 651/2 p. 58)

Status: read in part (the sheet of 651/2 p. 58); 6976 and 12177 are decoded, not read. Key partial; the labels of early August 1920 are recovered from the
ciphertext. The strict count is used in `profile.json`; repaired groups and conjectures are holes in both counts.

| Entry | Date | Groups | Straight from the book | Strict: also without words settled from running text | State |
|---|---|---|---|---|---|
| 651/2 p. 58 | 5 August | 39 | 34 (87%) | 32 (82%) | read in part |
| 6976 | 2 August | 32 | 22 (69%) | 21 (66%) | decoded, not read |
| 12177 | 7 August | 48 | 31 (65%) | 30 (62%) | decoded, not read |

- Documents: CAW-WBH I.301.8.670 part 2 PDF p. 55 (6976); I.301.8.651 part 2 PDF p. 58, lower message; I.301.8.650 part 2 PDF p. 23 (12177).
- Images: https://web.archive.org/web/2020id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_670_2.pdf, `..._651_2.pdf`, `..._650_2.pdf`.
  Not committed.

## System and key

Same code book as `../station10ath1920` (`book.tsv`), new labels: `aug-1920` in `../station10ath1920/key.txt`. The three sheets use the same ten
middle pairs. No plaintext, crib or gloss of this period was used: **ciphertext-only fit** of the labels with `../station10ath1920/search/ann.cpp`.

| Text | Best score | Next different key |
|---|---|---|
| all three sheets, 119 groups (24 restarts) | 86.5 | 51.7 |
| 12177 and the 651/2 sheet | 67.6, the same key | 51.0 |
| 6976 and the 651/2 sheet | 67.3, the same key but for two page labels | 52.2 |
| the three sheets with the order of the groups shuffled, 3 times | 47.9, 63.1, 57.0 | |
| control: first 118 groups of F47, left out of the training | 130.3, true key | not among the six listed |

- A shuffle of the order keeps the frequencies of the groups, so it can come near the true key; the second one did (63.1).
- 12177 alone, and 12177 with 6976, were too short: they gave wrong keys.
- The first run, with an older book, gave the same key at 76.1 (next 55.9).

## Doubts

- 12177: "Острог" is sent as 4144 (5144) 8489 8489 6145 (6945), with "ро" twice both times. Острог is a town in Volhynia; the reading as a name is mine.
- 434 "крат" and 115 "вас" are conjectures from these sheets, marked in the book.
- "место ст." is taken as "место стоянки", as in catalogue 6987.
- 651/2 sheet: "24 аб": entries 000 and 001 are "а" and "аб" with the bureau's glosses in conflict, so this may be "24 а".
- The groups "105 105" at the end of the 651/2 sheet are three figures, not code groups.

## Transcription doubts

The checks are the contributor's (chikchikchak), on the scans of the Wayback Machine. The maintainers did not open the scans.

- 12177, the name - read: 4144 (5144) 8489 8489 6145 (6945); checked: image, decode; "ро" stands twice both times, and the reading "Острог" stays marked as the contributor's
- 651/2, end of the sheet - read: 105 105; checked: image, decode; three figures, not code groups

## Remaining gaps

- Book entries not known: 002, 074, 182, 215, 247, 346, 621, 656, 682, 738, 787, 847, 852, 922, 964, 981, 992 - blocker: open-codes; a glossed sheet of any date in 1920 that has them would give them.
- Conjectures marked `[?]`, among them 115 "вас" and 434 "крат" - blocker: open-codes; no gloss supports them.
- Damaged groups, `[1234]` in `decryption.txt`: 5 in 12177, 1 in 6976 - blocker: illegible; no second copy.

## Escalation

- [x] siblings: the three sheets of 650/2, 651/2 and 670/2 were found and used together.
- [x] clear-pages: in part, done only for the pages transcribed here. The volumes were not searched page by page for a clear copy of these messages.
- [x] known-keys: no known label key has the ten middle pairs of these sheets.
- [x] print: in part. The project checked DECODE, Cryptiana and the Lasry list on 13 December 2026; two web searches on the groups on 28 December. The
  Two more web searches on 31 December 2026 (Polish) found the general studies (Nowik; Ostanek; HistoCrypt 2020, Documents of the Polish-Soviet War) and nothing on this system. The books themselves were not opened.
- [x] key-rebuild: labels fitted again after the correction of the book; same key, higher score.
- [x] retry: all three sheets decoded again with the corrected book.

Not tried: a search of other volumes for more traffic of early August 1920.

## Files

`transcription.txt` and `repairs.tsv` (input), `decode.py` (writes `decryption.txt` and the transcription and decryption of each message in `texts/`),
`texts/<entry>_reading.md`, `texts/<entry>_translation.md` (6976 and the 651/2 sheet), `profile.json`, `WORKLOG.md`.

Work done by an AI agent (Claude Code, Claude Opus 5.6) on behalf of chikchikchak, 28 and 31 December 2026. No person has checked the readings.

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Station NG to Station KP, 2 August 1920](https://www.ww1ciphers.com/m/3012). 86% of the words of his text stand without brackets. Our own key on our own transcription gives 64% letter for letter. State kept: his record covers another part of the document, or cuts it differently.
