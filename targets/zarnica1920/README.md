# zarnica1920 — Five Cheka Telegrams of May and June 1920 in the Cipher "Zarnica"

The Polish Cipher Bureau read these telegrams in 1920 and found the key; what is added is the cipher sheets, the parts its text leaves out or got wrong, and the added key values.

## Overview

In May and June 1920 Polish radio monitoring stations at Lwow, Torun, and field stations Nos. 6, 10, 22, 23, and 24 intercepted five Soviet Cheka and Provincial Executive Committee radiograms on the Nikolaev-Sevastopol-Kharkov-Moscow circuit in the two-digit syllabic cipher **Zarnica** (`CAW-WBH, Oddzial II NDWP, I.301.8.655, part 5`, PDF pp. 16, 18-21, 23-30, 32-39). The Polish Cipher Bureau (decipherer Rupniewski, signed by Lt Jan Kowalewski) read all five telegrams in 1920, wrote Russian interlinear glosses on several cipher sheets (including PDF p. 23, identified by Daniel Bourdeau in `research/hunt_2026-12-23/wbh_z1` and tabled by Andrew Sabo with Claude for telegram no. 3101 in `targets/zarnica1920no3101`, issue `#3844`), and filed Russian texts of the five messages in `CAW-WBH I.301.8.649, part 6`, PDF pp. 61-62, 64, 69, 71, and 72.

This folder matches those five Bureau texts to their surviving cipher sheets in `I.301.8.655/5` (none of which had a catalogue entry), transcribes the best reception and the secondary receptions from the scans, corrects two values in `targets/zarnica1920no3101/key.tsv` (`07 = ЛУ` instead of `Ш`; `19 = ОБ` instead of `К`), confirms `03 = ЧА` and `95 = БЕ` across telegrams, adds 13 syllabic values (`99` of `100` cells known; only `37` remains open), and restores passages omitted or misread in `I.301.8.649/6` — including full agent biographies on `p. 24` and ten unglossed closing lines on `p. 25` of Zarnica No. 9 past where `649/6 p. 62` breaks off. A sixth, unglossed short sheet (`655/5 PDF p. 22`, 2 May 1920, no. 0106) is documented in `NOTES.md` as unread.

## Word counts

Two counts are given side by side:
- **(a) strict:** exact from the cipher figures as received, using only values from the p. 23 gloss or from another telegram (`95`-pair cross-validated key; single-telegram `46`, `76` and `no. 3101` typed-text `36`, `71` excluded);
- **(b) with the text of the time:** also counting non-strict words attested at that place in the sheet's interlinear gloss or in the Bureau's `649/6` Russian text of the same telegram where the cipher figures do not disagree (issue `#4889` rule; all disagreements stay open and are listed in `conflicts.tsv`). Clear words on the strips are not cipher words and are not counted.

| Telegram | Cipher sheets (`I.301.8.655/5`) | Bureau text (`I.301.8.649/6`) | Date (1920) | Cipher groups | (a) Strict | (b) With contemporary text | State |
|---|---|---|---:|---:|---:|---:|---|
| `no1` | PDF pp. 28-29 *(2nd: p. 32; 3rd: pp. 33-34)* | PDF p. 72 (`Nr 34160`) | May *(649/6: 17/VII)* | 136 | 40 / 55 (72.7%) | 40 / 55 (72.7%) | `read in part` |
| `no2` | PDF p. 30 *(2nd: p. 21)* | PDF p. 71 (`Nr 34169`) | 22 May | 60 | 20 / 25 (80.0%) | 20 / 25 (80.0%) | `read in part` |
| `no4` | PDF pp. 27, 35, 36, 16 *(2nd: pp. 26, 18-20)* | PDF p. 69 (`Nr 34199`) | 27-28 June | 398 | 115 / 146 (78.8%) | 123 / 146 (84.2%) | `read in part` |
| `no7` | PDF pp. 37-38 *(docket p. 39)* | PDF p. 64 (`Nr 34424`) | 24 June | 76 | 23 / 24 (95.8%) | 23 / 24 (95.8%) | `read` |
| `no9` | PDF pp. 23-25 | PDF pp. 61-62 (`Nr 34426`) | 29 May | 762 | 217 / 301 (72.1%) | 218 / 301 (72.4%) | `read in part` |
| **Total** | **20 sheets** | **6 pages** | **May-June 1920** | **1,432** | **415 / 551 (75.3%)** | **424 / 551 (77.0%)** | **`read in part`** |

## Layout and verification

- `key.tsv` — 100-row Zarnica table (`00..99`; `95` cross-validated strict pairs, `2` single-telegram pairs `46=ПИ` and `76=Э`, `2` `no. 3101` typed-text pairs `36=БА` and `71=ИИ`, `1` open pair `37`).
- `texts/<no>/` — `transcription.txt` (best reception), `reception2_*.txt` / `reception3_*.txt` (where present), `bureau_text.txt`, `decryption.txt` (untouched strict decoder output), `reading.md`, `translation_en.md`.
- `words.tsv`, `conflicts.tsv`, `gaps.tsv` — complete sequential partition of all 551 cipher words, 125 figure-vs-Bureau disagreements, and 136 strict holes with external blockers.
- `replay.py`, `controls.py`, `controls.tsv`, `SHA256SUMS.txt` — deterministic replay (`docs/_replay.py` compatible) and self-contained 200-shuffle controls (`1/201` on all five telegrams).

```sh
PYTHONDONTWRITEBYTECODE=1 python3 replay.py --check
PYTHONDONTWRITEBYTECODE=1 python3 controls.py --check
```
