# UPA Unit "Zhubry" Strength and Ammunition Returns, April–May 1945 (Catalogue #13075)

**Status:** read (purely numeric tables, `not prose`; disguise rule `strip_prefix_3` recovered and verified across 19/19 multi-row accounting columns = 100.0% exact balance, 104/104 transcribed disguised cells decoded).

## Document & Source
- **Archive & shelfmark:** Centre for Research of the Liberation Movement (ЦДВР), Lviv, `acdvr-31-12-021` and `acdvr-31-12-022`.
- **Online scans:** Electronic Archive of the Ukrainian Liberation Movement (`avr.org.ua`), records [28227](https://avr.org.ua/viewDoc/28227) (copy 1) and [28228](https://avr.org.ua/viewDoc/28228) (copy 2) — two manuscript copies of the same strength and ammunition return.
- **Date & unit:** Covering 15 April to 1 May 1945 (`за час від 15/IV до 1/V 1945 р.`), billet 3 May 1945 (`Постій, 3/V 1945 р.`), UPA unit **"Zhubry"**, 2nd company, 2nd squad (`Відділ "Жубри", 2 сотня, 2 чота`), signed by Commander and Sergeant-Major (*Bunchuzhnyi*).

## Prior Work
- D. Bourdeau noted the 3-dummy-digit prefix rule on 23 December 2026 in `research/hunt_2026-12-23/east_db/held.json` (catalogue #13075). This folder is an independent re-solution and full write-up (`first_break: false`).

## Cipher System & Key
- **System:** Numeric prefix-null disguise: every figure in all seven tables (`ч. III-а`, `ч. III-б`, `ч. III-в`, `ч. III-г`, `ч. III-д`, `ч. IV-а`, `ч. V`) has **three arbitrary dummy digits prepended** (`true_value = raw_figure[3:]`).
- **Verification by accounting identities:** Every table uses four rows: `а` (opening balance), `б` (received), `в` (expended), and `г` (closing balance), satisfying `а + б - в = г`. Stripping the first three dummy digits causes **19 out of 19** multi-row columns to balance to the exact integer or decimal (e.g., `ч. III-д` col. 1: `626[6] - 789[4] = 462[2]`; col. 2: `274[4] - 637[2.5] = 371[1.50]`; col. 3: `327[500] - 400[300] = 467[200]`; `ч. III-а` col. 10: `506[4] + 992[20] - 691[18] = 410[6]`).

## Transcription Verification & Copy Comparison (28227 vs 28228)
All 52 uncontrolled single-row cells (tables `III-в`, `III-б` cols. 7–29, `IV-а`, `III-г`, and `V`) were re-inspected on zoomed crops of both `doc_28227_p01.png` (copy 1) and `doc_28228_p01.png` (copy 2):
- **Table `III-в`:** All entries stand in row `а` (including cols. 32–42). Col. 33 (`3303`, true value `3`) is clipped by the vertical fold on copy 1 (`330[...]`) and fully legible as `3303` on copy 2. Col. 38 shows `9091` over `630` (`9091630` -> `1630`) on both copies. Col. 40 reads `765100` (`100`) on copy 1 (first digit slightly curved on copy 2, same `100`). Col. 63 (not 62) reads `3331` on copy 1 and `3531` on copy 2 (dummy prefix differs in the 2nd digit; same true value `1`).
- **Table `III-б` (cols. 7–29, row `а`):** Col. 7 reads `93722` (`22`) clearly on copy 2 (penultimate digit slightly looped on copy 1). Col. 10 is `2793` (`3`), col. 15 is `73925` (`25`), col. 17 is `29818` (`18`), and col. 29 is `4307` (`7`) on both copies. Col. 28 reads `8972` (`2`) clearly on copy 2 (curled final digit on copy 1 can resemble `3`).
- **Table `IV-а` (row `а`):** Col. 3 reads `6371` on copy 1 vs `6571` on copy 2 (same true value `1`); col. 4 reads `96710` on copy 1 vs `26710` on copy 2 (same true value `10`).
- **Table `III-г`:** Row 3 (`5976` -> `6`) stands in column `б` on both copies; row 6 (`7887` -> `7`) stands in column `а`.
- **Table `V`:** Row 2 col. `а` reads `5788` (`8`) on copy 1, whereas on copy 2 the final digit is open on the left and resembles `3` (`5783`); `5788` from copy 1 is kept here and the copy-2 variant is noted.
- Because the document consists strictly of numbered columns without verbal column headings (keyed to a separate UPA quartermaster form), `texts[0].state` is marked `"not prose"`.

## Verification
- **Replay:** `docs/_replay.py zhubry1945 --check` confirms 104/104 cells exact (100.0%), 0.0% unmarked.
- **Statistical control:** `control.py` verifies 19/19 accounting balance under `strip_prefix_3` vs 0/19 under alternative strip widths and 5,000 random same-width numeric tables (`z >> 10`, `0/5000` exceedances).
