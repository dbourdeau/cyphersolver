# UPA Unit "Zhubry" Strength and Ammunition Returns, April–May 1945 (Catalogue #13075)

**Status:** read (purely numeric tables, `not prose`; disguise rule `strip_prefix_3` recovered and verified across 19/19 multi-row accounting columns = 100.0% exact balance, 103/103 transcribed disguised cells decoded).

## Document & Source
- **Archive & shelfmark:** Centre for Research of the Liberation Movement (ЦДВР), Lviv, `acdvr-31-12-021` and `acdvr-31-12-022`.
- **Online scans:** Electronic Archive of the Ukrainian Liberation Movement (`avr.org.ua`), records [28227](https://avr.org.ua/viewDoc/28227) and [28228](https://avr.org.ua/viewDoc/28228) (two manuscript copies of the same strength and ammunition return).
- **Date & unit:** Covering 15 April to 1 May 1945 (`за час від 15/IV до 1/V 1945 р.`), billet 3 May 1945 (`Постій, 3/V 1945 р.`), UPA unit **"Zhubry"**, 2nd company, 2nd squad (`Відділ "Жубри", 2 сотня, 2 чота`), signed by Commander and Sergeant-Major (*Bunchuzhnyi*).

## Cipher System & Key
- **System:** Numeric prefix-null disguise: every figure in all seven tables (`ч. III-а`, `ч. III-б`, `ч. III-в`, `ч. III-г`, `ч. III-д`, `ч. IV-а`, `ч. V`) has **three arbitrary dummy digits prepended** (`true_value = raw_figure[3:]`).
- **Verification by accounting identities:** Every table uses four rows: `а` (opening balance), `б` (received), `в` (expended), and `г` (closing balance), satisfying `а + б - в = г`. Stripping the first three dummy digits causes **19 out of 19** multi-row columns to balance to the exact integer or decimal (e.g., `ч. III-д` col. 1: `626[6] - 789[4] = 462[2]`; col. 2: `274[4] - 637[2.5] = 371[1.50]`; col. 3: `327[500] - 400[300] = 467[200]`; `ч. III-а` col. 10: `506[4] + 992[20] - 691[18] = 410[6]`).

## Transcription doubts
- All 103 transcribed disguised cells were checked directly against high-resolution crops of `doc_28227_p01.png` and cross-checked against the duplicate copy `doc_28228_p01.png`. Because the document consists strictly of numbered columns without verbal column headings (keyed to a separate UPA quartermaster form), `texts[0].state` is marked `"not prose"`.

## Verification
- **Replay:** `docs/_replay.py zhubry1945 --check` confirms 103/103 cells exact (100.0%), 0.0% unmarked.
- **Statistical control:** `control.py` verifies 19/19 accounting balance under `strip_prefix_3` vs 0/19 under alternative strip widths and 5,000 random same-width numeric tables (`z >> 10`, `0/5000` exceedances).
