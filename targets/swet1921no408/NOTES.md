# Berlin mission dispatch nr 408 for Chicherin, 20 May 1921 (SWET, Catalogue #11203)

Status: no write-up (one of the SWET radiograms; see targets/swet1921). Before 25 Dec 2026: decoded, not read. The early SWET indicator (`8006122160`) predicts frozen **Order `011`** (`width = 26`, `targets/swet1921/pool.tsv`) and declared payload length **`480` digits** (matching `w 115` in the clear German header). Only sheet 1 survives on `CAW-WBH I.301.8.660/1` PDF p. 82 (`280/480` payload digits = first 14.5 of 26 columns); projecting those 280 digits into the 480-digit Order `011` grid pairs `76` complete Russian Cyrillic dinomes across four adjacent column pairs `(0,1)`, `(14,15)`, `(18,19)`, `(24,25)` and confirms Order `011` independently (`z = +4.964`, `0/5,000`, `p = 0.0002`, ranking #1 of all 44 orders in `pool.tsv`).

## What it is

- `CAW-WBH, NDWP Division II, I.301.8.660`, part 1, PDF p. 82 (sheet numbered `81` / `87`): handwritten Polish intercept of `nr 273 berlin w 115 - tschitscherin moskau - funkspruch nr 408 vom 20 mai 1921 - swet`.
- Opener `80622` + 58 five-digit body groups (with standard SWET 25-group counter markers `00025` and `00050` excluded from payload) = 280 surviving payload digits after stripping the 10 early-indicator digits (`d=3` in body groups 1–10).
- PDF p. 83 is a folder divider (`Свет / 5 c. d`); the continuation sheet holding the remaining 200 payload digits (groups 59–115) is not adjacent in the volume.

## The system and the key

Standard Soviet NKID 1921 **SWET** system (`targets/swet1921/`): Russian Cyrillic text encoded into 2-digit dinomes (`key.tsv`), transposed by a 26-column ragged columnar transposition (`Order 011`: `4 12 19 23 25 10 0 14 21 1 15 7 18 24 3 11 8 9 22 6 17 16 2 5 13 20`), with the 3-digit order code (`011`) and 3-digit payload length (`480`) embedded in the 3rd digit of body groups 1–10 (`8006122160` -> `80=0, 06=1, 1 -> 011`; `22=4, 16=8, 0 -> 480` via `decimal.txt`).

Non-circular 5,000-trial shuffled-order control (`control.py`, `seed=19210520`, scored solely with frozen `train_N` log-likelihood weights from `targets/swet1921/key.tsv`): real Order `011` = `-4.31483` (`n = 76` complete dinomes), null = `-4.97781` +/- `0.13356`, **`z = +4.964`**, `0/5,000` exceedances (`p = 0.0002`). Across all 44 orders in `swet1921/pool.tsv`, Order `011` ranks **#1**.

## Transcription doubts

- Body group 26 (line 4, right after `00025 43810`): written as 4 digits `8910`, padded here as `8910?` (1 missing digit).
- Body group 56 (line 8, fourth group): written with an explicit clerk dot `47.70`, transcribed as `47?70` (1 missing digit).
- Body group 52 (line 7, last group): `89378` shows a clerk over-stroke on the 4th digit (`7` over `1`).

- Follow-up scan check (29 Dec 2026): confirmed on a 250 DPI crop of p. 82 that the group after `87929` is `51995` (the second digit is an uncrossed `1` beneath the detached top flag of `5`, whereas every `7` on the sheet is crossed). Corrected `57995` -> `51995` in `transcription.txt` (changing row 13 dinome `07=л` to `01=и`) and re-ran `replay.py` and `control.py` (`z` rises from `+4.868` to `+4.964`).

## Remaining gaps

- The continuation sheet (200 of 480 payload digits, columns 15–26 in readout order) is missing from PDF p. 83; without it, only 4 isolated dinome column pairs `(0,1)`, `(14,15)`, `(18,19)`, `(24,25)` survive and no continuous multi-dinome Russian words can be read.

## Escalation

- [x] sibling key: exact indicator match and statistical confirmation (`z = +4.964`, `0/5,000`) against frozen `targets/swet1921/pool.tsv` Order `011` and `key.tsv`.
- [ ] continuation sheet search: locate the missing second half of dispatch 408 (groups 59–115) in CAW-WBH `I.301.8.660` to enable a full Russian reading.
