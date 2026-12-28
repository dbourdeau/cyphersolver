# Soviet four-figure code messages of August 1920 (catalogue 6976, 12177, and a sheet of 651/2 p. 58)

Status: **partial**. The key of early August 1920 is recovered from the ciphertext. Read, repairs included: the sheet of 651/2 p. 58 87% of 39
groups, 6976 72% of 32, 12177 69% of 48.

- Documents: CAW-WBH I.301.8.670 part 2 PDF p. 55 (6976); I.301.8.651 part 2 PDF p. 58, lower message; I.301.8.650 part 2 PDF p. 23 (12177).
- Images: https://web.archive.org/web/2020id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_670_2.pdf, `..._651_2.pdf`, `..._650_2.pdf`.
  Not committed.

## System and key

Same code book as `../station10ath1920` (`book.tsv`), new labels: `aug-1920` in `../station10ath1920/key.txt`. The three sheets use the same ten
middle pairs. No plaintext, crib or gloss of this period was used: **ciphertext-only fit** of the labels with `../station10ath1920/search/ann.cpp`.

| Text | Best score | Next different key |
|---|---|---|
| all three sheets, 118 groups (24 restarts) | 86.5 | 51.7 |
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

## Remaining gaps

Entries 002, 074, 182, 215, 247, 346, 621, 656, 682, 738, 787, 847, 852, 922, 964, 981, 992 and the damaged groups in `decryption.txt`.

Work done by an AI agent (Claude Code, Claude Opus 5.6) on behalf of chikchikchak, 28 December 2026.
